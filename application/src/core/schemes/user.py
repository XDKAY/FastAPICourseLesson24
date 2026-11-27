import string
from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, field_validator

from application.src.core.exceptions.user import (
    IncorrectPasswordError,
    IncorrectUsernameError,
)

__all__ = ("UserRequestScheme", "UserResponseScheme", )


class UserBaseScheme(BaseModel):
    username: Annotated[
        str,
        Field(
            examples=["John"],
            min_length=3,
            max_length=20,
        )
    ]

    @field_validator("username")
    @classmethod
    def _validator_username(cls, value: str) -> str:
        if not value.isalpha():
            raise IncorrectUsernameError(
                message="The username must consist only of Latin characters."
            )

        return value


class UserRequestScheme(UserBaseScheme):
    password: Annotated[
        str,
        Field(
            examples=["qwerty123!ABC"],
            min_length=8,
            max_length=20,
        )
    ]

    @field_validator("password")
    @classmethod
    def _validator_password(cls, value: str) -> str:

        if not any(char in value for char in string.ascii_lowercase):
            raise IncorrectPasswordError("The password must contain at least one lowercase character.")

        if not any(char in value for char in string.ascii_uppercase):
            raise IncorrectPasswordError("The password must contain at least one uppercase character.")

        if not any(char in value for char in string.digits):
            raise IncorrectPasswordError("The password must contain at least one digit.")

        if not any(char in value for char in string.punctuation):
            raise IncorrectPasswordError("The password must contain at least one punctuation mark.")

        return value


class UserResponseScheme(BaseModel):

    model_config = ConfigDict(
        from_attributes=True,
        extra="ignore",
    )

    id: str
    username: str
    role: Annotated[str, Field(exclude=True)]
    hashed_password: Annotated[str, Field(exclude=True)]
    created_at: datetime
