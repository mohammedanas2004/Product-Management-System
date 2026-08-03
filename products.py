from fastapi import APIRouter, HTTPException, Request, Query

from model import Product
from database import products_collection
from dependencies import verify_user, require_role
from logger import logger

from cache_service import (
    get_cache,
    set_cache,
    delete_cache,
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("/")
def get_all_products(
    request: Request,
    page: int = Query(1, ge=1),
    limit: int = Query(5, ge=1, le=100),
    search: str | None = None,
    sort: str = "id",
    order: str = "asc"
):
    verify_user(request)

    cache_key = (
        f"products:"
        f"page={page}:"
        f"limit={limit}:"
        f"search={search}:"
        f"sort={sort}:"
        f"order={order}"
    )

    cached_products = get_cache(cache_key)

    if cached_products:
        logger.info("Products fetched from Redis Cache")
        return cached_products

    query = {}

    if search:
        query["name"] = {
            "$regex": search,
            "$options": "i"
        }

    sort_order = 1 if order.lower() == "asc" else -1

    total_products = products_collection.count_documents(query)

    skip = (page - 1) * limit

    products = list(
        products_collection.find(
            query,
            {"_id": 0}
        )
        .sort(sort, sort_order)
        .skip(skip)
        .limit(limit)
    )

    response = {
        "page": page,
        "limit": limit,
        "total_products": total_products,
        "total_pages": (total_products + limit - 1) // limit,
        "products": products
    }

    set_cache(cache_key, response)

    logger.info("Products fetched from MongoDB and cached")

    return response


@router.get("/{id}")
def product_by_id(id: int, request: Request):

    verify_user(request)

    cache_key = f"product:{id}"

    cached_product = get_cache(cache_key)

    if cached_product:
        logger.info(f"Product {id} fetched from Redis")
        return cached_product

    product = products_collection.find_one(
        {"id": id},
        {"_id": 0}
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    set_cache(cache_key, product)

    logger.info(f"Product {id} fetched from MongoDB")

    return product


@router.post("/")
def add_product(new_product: Product, request: Request):

    user = require_role(request, ["admin", "employee"])

    existing = products_collection.find_one(
        {"id": new_product.id}
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Product ID already exists"
        )

    products_collection.insert_one(
        new_product.model_dump()
    )

    delete_cache(
        "products:*",
        f"product:{new_product.id}"
    )

    logger.info(
        f"{user['username']} added product {new_product.id}"
    )

    return {
        "message": "Product added successfully"
    }


@router.put("/{id}")
def update_product(
    id: int,
    updated_product: Product,
    request: Request
):

    user = require_role(request, ["admin", "employee"])

    result = products_collection.update_one(
        {"id": id},
        {
            "$set": updated_product.model_dump()
        }
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    delete_cache(
        "products:*",
        f"product:{id}"
    )

    logger.info(
        f"{user['username']} updated product {id}"
    )

    return {
        "message": "Product updated successfully"
    }


@router.delete("/{id}")
def delete_product(id: int, request: Request):

    user = require_role(request, ["admin"])

    result = products_collection.delete_one(
        {"id": id}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    delete_cache(
        "products:*",
        f"product:{id}"
    )

    logger.info(
        f"{user['username']} deleted product {id}"
    )

    return {
        "message": "Product deleted successfully"
    }