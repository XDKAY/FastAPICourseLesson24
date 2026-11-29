from contextvars import ContextVar

__all__ = ("current_user_ctx", )

current_user_ctx: ContextVar = ContextVar("current_user_role", default=None)
