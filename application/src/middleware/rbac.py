import jwt
from fastapi import Request, Response, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import (
    BaseHTTPMiddleware,
    RequestResponseEndpoint,
)

from application.src.core.security.permissions import get_permission_store
from application.src.core.security.token import TokenHelper
from application.src.core.utils.compare_value import compare_value
from application.src.core.utils.context import current_user_ctx
from application.src.db.database import Database

__all__ = ("RBACMiddleware", )

class RBACMiddleware(BaseHTTPMiddleware):
    _PERMISSION_STORE = get_permission_store()
    _IGNORING_ENDPOINTS = ("/api/v1/docs", "/api/v1/openapi")

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        if request.url.path in RBACMiddleware._IGNORING_ENDPOINTS:
            return await call_next(request)

        payload = user = None
        user_role = "guest"
        auth_header = request.headers.get("Authorization")

        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.removeprefix("Bearer ").strip()

            try:
                payload = TokenHelper.get_payload(token)

                if payload.get("type") != "access":
                    return JSONResponse(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        content={"message": "Not authenticated"},
                        headers={"WWW-Authenticate": "Bearer"},
                    )

            except jwt.exceptions.InvalidTokenError:
                payload = None

            user = [
                user
                for user in Database().vault
                if compare_value(user.id, payload["sub"])
            ][-1] if payload else None

            if user:
                user_role = user.role

        method = request.method.lower()
        resource = request.url.path
        action = self._PERMISSION_STORE.translate_method_to_action(method)

        if not self._PERMISSION_STORE.has_permission(user_role, resource, action):
            if user_role == "guest":
                return await call_next(request)

            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content={"message": "Not enough rights"},
            )

        token_ctx = current_user_ctx.set(user_role)
        try:
            return await call_next(request)
        finally:
            current_user_ctx.reset(token_ctx)
