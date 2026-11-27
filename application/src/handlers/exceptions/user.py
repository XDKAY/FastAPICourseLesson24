from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from application.src.core.exceptions.user import (
    IncorrectPasswordError,
    IncorrectUsernameError,
)

__all__ = ("register_user_exceptions_handlers", )


def register_user_exceptions_handlers(app: FastAPI) -> None:

    @app.exception_handler(IncorrectUsernameError)
    def incorrect_username_error_handler(request: Request, exp: IncorrectUsernameError) -> JSONResponse:
        return JSONResponse(
            content={"detail": exp.message},
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )

    @app.exception_handler(IncorrectPasswordError)
    def incorrect_password_error_handler(request: Request, exp: IncorrectPasswordError) -> JSONResponse:
        return JSONResponse(
            content={"detail": exp.message},
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        )
