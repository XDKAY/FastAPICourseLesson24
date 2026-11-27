from fastapi import (
    APIRouter,
    Cookie,
    HTTPException,
    Request,
    Response,
    status,
)

from application.src.auth.user import auth_user
from application.src.core.config.settings import settings
from application.src.core.rate_limit.limiter import limiter
from application.src.core.schemes.token import TokenResponseScheme
from application.src.core.schemes.user import (
    UserRequestScheme,
)
from application.src.core.security.token import TokenHelper
from application.src.dependencies.user_service import UserServiceDep

router = APIRouter(tags=["Auth"])


@router.post("/register")
@limiter.limit(settings.rate_limit.endpoints.register)
def register_endpoint(request: Request, user: UserRequestScheme, user_service: UserServiceDep) -> dict:

    existing_user = user_service.get_by_username(user.username)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists",
        )

    user_response = user_service.add(user)

    return {
        "message": "New user created",
        "user": user_response
    }


@router.post("/token", response_model=TokenResponseScheme)
@limiter.limit(settings.rate_limit.endpoints.login)
def login_endpount(request: Request, response: Response, user: UserRequestScheme, user_service: UserServiceDep):
    existing_user = auth_user(user.username, user.password, user_service)

    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User is not exist",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload = {"sub": existing_user.id}

    access_token = TokenHelper.get_token(payload)
    refresh_token = TokenHelper.get_token(payload, token_type="refresh")

    response.set_cookie(
        **settings.token.cookie.model_dump(),
        value=refresh_token,
    )

    return TokenResponseScheme(
        access_token=access_token
    )


@router.post("/refresh", response_model=TokenResponseScheme)
def refresh_endpoint(refresh_token: str | None = Cookie(default=None)):

    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not auth user",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload_refresh_token = TokenHelper.get_payload(refresh_token)
    user_id = payload_refresh_token.get("sub")

    payload = {"sub": user_id}

    access_token = TokenHelper.get_token(payload, token_type="access")

    return TokenResponseScheme(
        access_token=access_token
    )
