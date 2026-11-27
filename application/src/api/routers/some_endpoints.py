from fastapi import APIRouter

__all__ = ("router", )

# Представим, что это какие-то другие конечные точки

router = APIRouter(prefix="/some", tags=["Some"])

@router.get("/data", response_model=dict)
def other_data_endpoint():
    return {
        "message": "Some data"
    }
