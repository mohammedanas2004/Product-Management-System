from fastapi import APIRouter, HTTPException, Request, Response, Form
from fastapi.responses import JSONResponse
from datetime import datetime, timedelta, UTC
import jwt

from logger import logger
from database import users_collection
from enums import Role
from config import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    REFRESH_TOKEN_EXPIRE_DAYS
)

from security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_access_token,
    decode_refresh_token
)

from rate_limiter import rate_limit

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    username: str = Form(...),
    password: str = Form(...),
    role: Role = Form(...)
):
    existing_user = users_collection.find_one({"username": username})

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    hashed_password = hash_password(password)

    users_collection.insert_one({
        "username": username,
        "password": hashed_password,
        "role": role.value
    })

    logger.info(f"New user registered: {username}")

    return {
        "message": "User Registered Successfully"
    }


@router.post("/login")
def login(
    username: str = Form(...),
    password: str = Form(...)
):
    user = users_collection.find_one({"username": username})

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid Username"
        )

    if not verify_password(password, user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )

    access_expire = datetime.now(UTC) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    refresh_expire = datetime.now(UTC) + timedelta(
        days=REFRESH_TOKEN_EXPIRE_DAYS
    )

    access_payload = {
        "sub": user["username"],
        "role": user["role"],
        "exp": access_expire
    }

    refresh_payload = {
        "sub": user["username"],
        "exp": refresh_expire
    }

    access_token = create_access_token(access_payload)

    refresh_token = create_refresh_token(refresh_payload)

    response = JSONResponse(
        content={
            "message": "Login Successful"
        }
    )

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True
    )

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True
    )

    logger.info(f"{username} logged in successfully")

    return response


@router.post("/refresh")
def refresh_token(request: Request):

    token = request.cookies.get("refresh_token")

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Refresh Token Missing"
        )

    try:
        payload = decode_refresh_token(token)

        username = payload["sub"]

        user = users_collection.find_one({"username": username})

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        access_expire = datetime.now(UTC) + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

        access_payload = {
            "sub": user["username"],
            "role": user["role"],
            "exp": access_expire
        }

        access_token = create_access_token(access_payload)

        response = JSONResponse(
            content={
                "message": "Access Token Refreshed"
            }
        )

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True
        )

        logger.info(f"Access token refreshed for {username}")

        return response

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Refresh Token Expired"
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid Refresh Token"
        )


@router.get("/profile")
def profile(request: Request):

    user = verify_user(request)

    return {
        "message": "Welcome",
        "username": user["username"],
        "role": user["role"]
    }


@router.post("/logout")
def logout(response: Response):

    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")

    logger.info("User logged out")

    return {
        "message": "Logout Successful"
    }


def verify_user(request: Request):

    token = request.cookies.get("access_token")

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Please Login First"
        )

    try:
        payload = decode_access_token(token)

        username = payload["sub"]

        user = users_collection.find_one(
            {"username": username},
            {"_id": 0}
        )

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        request.state.user = user

        rate_limit(request)

        return user

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token Expired"
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )