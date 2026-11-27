from fastapi import APIRouter, Depends, HTTPException, status

from application.src.core.schemes.user import (
    UserRequestScheme,
    UserResponseScheme,
)
from application.src.dependencies.current_user import get_current_user
from application.src.dependencies.user_service import UserServiceDep

__all__ = ("router", )


router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(get_current_user)],
)


@router.get("/users", response_model=list[UserResponseScheme])
def get_users_endpount(user_service: UserServiceDep):
    return user_service.get_user()


@router.get("/users/{id}", response_model=UserResponseScheme)
def get_user_by_id_endpoint(id: str, user_service: UserServiceDep):
    user_response = user_service.get_by_id(id)

    if not user_response:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User Not Found",
        )

    return user_response


@router.post("/users", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(user: UserRequestScheme, user_service: UserServiceDep):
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


@router.delete("/users/{id}", response_model=dict)
def delete_user_endpoint(id: str, user_service: UserServiceDep):
    user_service.delete(id)

    return {
        "message": "User deleted",
    }
