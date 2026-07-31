from fastapi import APIRouter

router = APIRouter(prefix="/tenants", tags=["Tenants"])


@router.get("/")
def list_tenants():
    """
    Placeholder endpoint for the Tenants module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "Tenants", "status": "route registered"}
