from fastapi import APIRouter
from .routers import routers
from application.src.core.config.settings import settings


router = APIRouter(prefix=settings.api.prefix)
router.include_router(routers)
