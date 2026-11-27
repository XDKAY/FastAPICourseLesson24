from typing import Optional

from fastapi import HTTPException, status

from application.src.core.schemes.user import UserResponseScheme
from application.src.core.security.password import PasswordHelper
from application.src.core.services.user import UserService

__all__ = ("auth_user", )


def auth_user(username: str, password: str, user_service: UserService) -> Optional[UserResponseScheme]:
    user = user_service.get_by_username(username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    if not PasswordHelper.verify(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization failed",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user
