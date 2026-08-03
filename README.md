# 🚀 Product Management System

A production-style backend application built using **FastAPI** that provides secure authentication, product management, document management, AI-powered document question answering, caching, rate limiting, scheduling, and role-based authorization.

This project was built to learn modern backend development concepts and follows a modular architecture similar to real-world applications.

---

# Features

## Authentication
- User Registration
- User Login
- JWT Access Tokens
- Refresh Tokens
- Secure Password Hashing
- HTTPOnly Cookies
- User Profile
- Logout

---

## Role-Based Authorization

Three user roles are supported:

- Admin
- Employee
- Customer

Permissions are enforced using custom dependencies.

---

## Product Management

- Add Product
- View Product
- Update Product
- Delete Product
- Pagination
- Redis Caching

---

## Document Management

- Upload PDF Documents
- Delete Documents
- View Uploaded Documents
- Automatic PDF Chunking
- Store Embeddings in Qdrant

---

## AI Chatbot (RAG)

The chatbot can answer questions only from uploaded documents.

Technologies used:

- LangChain
- Qdrant Vector Database
- HuggingFace Embeddings
- Mistral AI

---

## Redis

Implemented Redis for:

- Product Caching
- Cache Statistics
- Rate Limiting

---

## Dashboard

Admin Dashboard provides:

- Total Users
- Total Products
- Total Documents
- User Role Counts

Dashboard statistics are automatically refreshed using APScheduler.

---

## Background Scheduler

Implemented APScheduler to automatically refresh dashboard statistics every 5 minutes.

---

## Logging

Application logs:

- Login
- Registration
- Product Operations
- Document Uploads
- API Requests

---

## Middleware

Custom middleware records:

- Request Method
- API Endpoint
- Response Status
- Processing Time

---

## Exception Handling

Centralized exception handling for:

- HTTP Exceptions
- Validation Errors
- Unexpected Exceptions

---

# Tech Stack

Backend

- FastAPI
- Python

Database

- MongoDB

Vector Database

- Qdrant

Caching

- Redis

Authentication

- JWT
- HTTPOnly Cookies

AI

- LangChain
- HuggingFace Embeddings
- Mistral AI

Scheduler

- APScheduler

---

# Project Structure

```
Product-Management-System/

│
├── auth.py
├── products.py
├── document.py
├── dashboard.py
├── chat.py
├── rag_chain.py
├── langchain_utils.py
├── dependencies.py
├── security.py
├── middleware.py
├── exception_handler.py
├── scheduler.py
├── cache_service.py
├── rate_limiter.py
├── redis_db.py
├── logger.py
├── database.py
├── config.py
├── history.py
├── model.py
├── enums.py
├── main.py
│
├── uploads/
├── qdrant_data/
│
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/mohammedanas2004/Product-Management-System.git
```

Move into the project

```bash
cd Product-Management-System
```

Create virtual environment

```bash
python -m venv .venv
```

Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
uvicorn main:app --reload
```

---

# Environment Variables

Create a `.env` file and configure:

```env
MONGODB_URI=
DATABASE_NAME=
SECRET_KEY=
REFRESH_SECRET_KEY=
ALGORITHM=
ACCESS_TOKEN_EXPIRE_MINUTES=
REFRESH_TOKEN_EXPIRE_DAYS=
MISTRAL_API_KEY=
```

---

# API Documentation

After starting the server:

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# Future Improvements

- Amazon S3 File Storage
- Docker
- CI/CD Pipeline
- Unit Testing
- Deployment on AWS/Azure
- Prometheus Monitoring
- Grafana Dashboard
- Kubernetes

---

# Author

**Mohammed Anas**

GitHub

https://github.com/mohammedanas2004
