from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from application.src.core.schemes.user import UserResponseScheme
from application.src.core.security.token import TokenHelper
from application.src.dependencies.user_service import UserServiceDep

security = HTTPBearer()


def get_current_user(
    cregentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    user_service: UserServiceDep
) -> UserResponseScheme:

    token = cregentials.credentials

    payload = TokenHelper.get_payload(token)


    if payload.get("type") != "access":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid type token",
        )

    user_id = payload.get("sub")


    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = user_service.get_by_id(user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user
