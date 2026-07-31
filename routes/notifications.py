from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/")
def list_notifications():
    """
    Placeholder endpoint for the Notifications module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "Notifications", "status": "route registered"}
