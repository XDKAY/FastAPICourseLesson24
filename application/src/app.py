from fastapi import FastAPI

from application.src.core.rate_limit.limiter import (
    RateLimitExceeded,
    _rate_limit_exceeded_handler,
    limiter,
)
from application.src.handlers.exceptions.user import register_user_exceptions_handlers
from application.src.middleware.rbac import RBACMiddleware

from .api import router as api_routers

app = FastAPI(
    docs_url=None,
    openapi_url=None,
    redoc_url=None,
)

app.state.routes = app.routes
app.state.limiter = limiter

app.add_middleware(RBACMiddleware)
app.include_router(api_routers)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

register_user_exceptions_handlers(app)
