from .base import ApplicationError


class BaseUserError(ApplicationError):
    pass


class IncorrectUsernameError(BaseUserError):
    pass


class IncorrectPasswordError(BaseUserError):
    pass
