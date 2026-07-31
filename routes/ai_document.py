from fastapi import APIRouter

router = APIRouter(prefix="/ai-document", tags=["AI Document"])


@router.get("/")
def list_ai_document():
    """
    Placeholder endpoint for the AI Document module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "AI Document", "status": "route registered"}
