from typing import Annotated

from fastapi import Depends

from application.src.auth.current_user import get_current_user
from application.src.core.schemes.user import UserResponseScheme

__all__ = ("CurrentUserDep", "get_current_user", )

CurrentUserDep = Annotated[UserResponseScheme, Depends(get_current_user)]
