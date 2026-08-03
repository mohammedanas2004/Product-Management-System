from fastapi import Request, HTTPException
from auth import verify_user
def require_role(request: Request, allowed_roles: list):
    user = verify_user(request)
    if user["role"] not in allowed_roles:
        raise HTTPException(status_code=403,detail="Access Denied")
    return user