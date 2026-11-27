from typing import Annotated

from fastapi import Depends

from application.src.core.repositories.user import UserRepository
from application.src.core.services.user import UserService

from .database import DatabaseDep

__all__ = ("UserServiceDep", )


def get_user_service(database: DatabaseDep) -> UserService:
    return UserService(UserRepository(database))


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
