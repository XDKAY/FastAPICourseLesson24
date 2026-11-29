from fastapi import APIRouter, Depends, Request
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi.responses import HTMLResponse

from application.src.auth.docs import auth_docs
from application.src.core.config.settings import settings
from application.src.dependencies.guard import production

__all__ = ("router", )

router = APIRouter(
    include_in_schema=False,
    dependencies=[Depends(production), Depends(auth_docs)],
)


@router.get("/docs", response_class=HTMLResponse)
def docs_endpoint():
    return get_swagger_ui_html(
        openapi_url=f"{settings.api.prefix}/openapi",
        title=settings.app.title
    )


@router.get("/openapi")
def openapi_endpoint(request: Request) -> dict:
    return get_openapi(
        title=settings.app.title,
        version="0.0.1",
        routes=request.app.routes,
    )
