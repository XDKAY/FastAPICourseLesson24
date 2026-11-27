from passlib.context import CryptContext

from application.src.core.config.settings import settings

__all__ = ("PasswordHelper", )

context = CryptContext(
    schemes=settings.hash.algorithms
)


class PasswordHelper:

    @staticmethod
    def get_hash(value: str) -> str:
        return context.hash(value)

    @staticmethod
    def verify(value: str, hashed_value: str) -> bool:
        return context.verify(value, hashed_value)
