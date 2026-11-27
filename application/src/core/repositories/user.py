from abc import ABC, abstractmethod
from typing import Optional

from application.src.core.models.user import UserOrmModel
from application.src.core.schemes.user import (
    UserRequestScheme,
    UserResponseScheme,
)
from application.src.core.security.password import PasswordHelper
from application.src.core.utils.compare_value import compare_value
from application.src.db.database import Database

__all__ = ("AbstractUserRepository", "UserRepository", )


class AbstractUserRepository(ABC):

    __MODEL = None

    @abstractmethod
    def get_users(self) -> list['__MODEL']:
        ...

    @abstractmethod
    def add(self, user: UserRequestScheme) -> UserResponseScheme:
        ...

    @abstractmethod
    def delete(self, id: str) -> None:
        ...

    @abstractmethod
    def get_by_id(self, id: str) -> Optional[UserResponseScheme]:
        ...

    @abstractmethod
    def get_by_username(self, username: str) -> Optional[UserResponseScheme]:
        ...


class UserRepository(AbstractUserRepository):

    __MODEL = UserOrmModel

    def __init__(self, database: Database) -> None:
        self._database = database

    def get_users(self) -> list[UserResponseScheme]:
        return [UserResponseScheme.model_validate(user) for user in self._database.vault]

    def add(self, user: UserRequestScheme) -> UserResponseScheme:
        model = self.__MODEL(
            username=user.username,
            hashed_password=PasswordHelper.get_hash(user.password)
        )

        self._database.vault.append(model)

        return UserResponseScheme.model_validate(model)

    def delete(self, id: str) -> None:
        for i, user in enumerate(self._database.vault):
            if compare_value(user.id, id):
                self._database.vault.remove(user)
                break

        return None

    def get_by_id(self, id: str) -> Optional[UserResponseScheme]:
        for user in self._database.vault:
            if compare_value(user.id, id):
                return UserResponseScheme.model_validate(user)

        return None

    def get_by_username(self, username: str) -> Optional[UserResponseScheme]:
        for user in self._database.vault:
            if compare_value(user.username, username):
                return UserResponseScheme.model_validate(user)

        return None
