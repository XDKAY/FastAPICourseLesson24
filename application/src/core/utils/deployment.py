from application.src.core.config.settings import settings

from .compare_value import compare_value

__all__ = ("is_production", )


def is_production() -> bool:
    return compare_value(settings.app.mode, "PROD")
