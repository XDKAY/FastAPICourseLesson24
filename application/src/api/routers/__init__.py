from fastapi import APIRouter

from .admin import router as admin_router
from .auth import router as auth_router
from .docs import router as docs_router
from .some_endpoints import router as some_router
from .user import router as user_router

__all__ = ("routers", )

routers = APIRouter()

routers.include_router(auth_router)
routers.include_router(user_router)
routers.include_router(docs_router)
routers.include_router(admin_router)
routers.include_router(some_router)
