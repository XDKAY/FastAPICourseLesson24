from typing import Optional

from application.src.core.repositories.user import AbstractUserRepository
from application.src.core.schemes.user import (
    UserRequestScheme,
    UserResponseScheme,
)

__all__ = ("UserService", )


class UserService:
    def __init__(self, repository: AbstractUserRepository) -> None:
        self._repository = repository

    def get_user(self) -> list[UserResponseScheme]:
        return self._repository.get_users()

    def add(self, user: UserRequestScheme) -> UserResponseScheme:
        return self._repository.add(user)

    def delete(self, id: str) -> None:
        return self._repository.delete(id)

    def get_by_id(self, id: str) -> Optional[UserResponseScheme]:
        return self._repository.get_by_id(id)

    def get_by_username(self, username: str) -> Optional[UserResponseScheme]:
        return self._repository.get_by_username(username)
