from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/")
def list_admin():
    """
    Placeholder endpoint for the Admin module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "Admin", "status": "route registered"}
