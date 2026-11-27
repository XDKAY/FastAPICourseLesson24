from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasicCredentials, HTTPBasic

from application.src.core.utils.compare_value import compare_value
from application.src.core.config.settings import settings


security = HTTPBasic()


def auth_docs(credentials: Annotated[HTTPBasicCredentials, Depends(security)]) -> None:
    if compare_value(credentials.username, settings.docs.username.get_secret_value()) and \
        compare_value(credentials.password, settings.docs.password.get_secret_value()):
        return

    raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
