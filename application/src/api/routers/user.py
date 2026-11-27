from fastapi import APIRouter

from application.src.core.schemes.user import UserResponseScheme
from application.src.dependencies.current_user import CurrentUserDep

router = APIRouter(tags=["User"])


@router.get("/me", response_model=UserResponseScheme)
def me_endpint(current_user: CurrentUserDep):
    return current_user
