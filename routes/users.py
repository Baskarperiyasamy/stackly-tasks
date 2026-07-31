from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/")
def list_users():
    """
    Placeholder endpoint for the Users module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "Users", "status": "route registered"}
