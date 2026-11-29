from application.src.core.config.settings import settings
from application.src.core.utils.context import current_user_ctx

__all__ = ("dynamic_rate_limit", )


def dynamic_rate_limit():
    user_role = current_user_ctx.get() or "guest"
    return getattr(settings.rate_limit.endpoints.roles, user_role)
