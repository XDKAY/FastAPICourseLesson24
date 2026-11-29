from fastapi import APIRouter, Request

from application.src.core.schemes.user import UserResponseScheme
from application.src.dependencies.current_user import CurrentUserDep
from application.src.dependencies.dynamic_rate_limit import dynamic_rate_limit
from application.src.core.rate_limit.limiter import limiter

__all__ = ("router", )

router = APIRouter(tags=["User"])

@router.get("/me", response_model=UserResponseScheme)
@limiter.limit(dynamic_rate_limit)
def me_endpint(request: Request, current_user: CurrentUserDep):
    return current_user
