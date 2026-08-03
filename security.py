from pwdlib import PasswordHash
import jwt

from config import (
    SECRET_KEY,
    REFRESH_SECRET_KEY,
    ALGORITHM
)

password_hash = PasswordHash.recommended()


def hash_password(password: str):
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str):
    return password_hash.verify(password, hashed_password)


# -----------------------------
# Access Token
# -----------------------------

def create_access_token(payload: dict):
    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_access_token(token: str):
    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )


# -----------------------------
# Refresh Token
# -----------------------------

def create_refresh_token(payload: dict):
    return jwt.encode(
        payload,
        REFRESH_SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_refresh_token(token: str):
    return jwt.decode(
        token,
        REFRESH_SECRET_KEY,
        algorithms=[ALGORITHM]
    )