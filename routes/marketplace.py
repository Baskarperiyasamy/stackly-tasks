from fastapi import APIRouter

router = APIRouter(prefix="/marketplace", tags=["Marketplace"])


@router.get("/")
def list_marketplace():
    """
    Placeholder endpoint for the Marketplace module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "Marketplace", "status": "route registered"}
