from fastapi import APIRouter, Request, Depends
from application.src.dependencies.dynamic_rate_limit import dynamic_rate_limit
from application.src.core.rate_limit.limiter import limiter
from application.src.dependencies.dynamic_rate_limit import dynamic_rate_limit

__all__ = ("router", )

# Представим, что это какие-то другие конечные точки

router = APIRouter(
    prefix="/some",
    tags=["Some"],
)

@router.get("/data", response_model=dict)
@limiter.limit(dynamic_rate_limit)
def other_data_endpoint(request: Request):
    return {
        "message": "Some data"
    }
