from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

__all__ = (
    "RateLimitExceeded",
    "limiter",
    "_rate_limit_exceeded_handler",
)


limiter = Limiter(key_func=get_remote_address)
