from fastapi import APIRouter

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.get("/")
def list_subscriptions():
    """
    Placeholder endpoint for the Subscriptions module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "Subscriptions", "status": "route registered"}
