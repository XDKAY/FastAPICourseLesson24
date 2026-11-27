from datetime import datetime, timedelta, timezone
from typing import Any, Literal

import jwt

from application.src.core.config.settings import settings

__all__ = ("TokenHelper", )


class TokenHelper:

    @staticmethod
    def get_token(
        payload: dict[str, Any],
        token_type: Literal["access", "refresh"] = "access"
    ) -> str:

        match token_type:
            case "access":
                exp = datetime.now(timezone.utc) + timedelta(minutes=settings.token.access_ttl)
            case "refresh":
                exp = datetime.now(timezone.utc) + timedelta(days=settings.token.refresh_ttl)

        payload_copy = payload.copy()

        payload_copy["exp"] = exp
        payload_copy["type"] = token_type

        return jwt.encode(
            payload_copy,
            settings.token.secret.get_secret_value(),
            algorithm=settings.token.algorithm
        )

    @staticmethod
    def get_payload(token: str) -> dict[str, Any]:
        try:
            payload = jwt.decode(
                token,
                settings.token.secret.get_secret_value(),
                algorithms=[settings.token.algorithm],
            )

            return payload

        except jwt.exceptions.ExpiredSignatureError:
            raise

        except jwt.exceptions.InvalidTokenError:
            raise
