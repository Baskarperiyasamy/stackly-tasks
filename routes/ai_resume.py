from fastapi import APIRouter

router = APIRouter(prefix="/ai-resume", tags=["AI Resume"])


@router.get("/")
def list_ai_resume():
    """
    Placeholder endpoint for the AI Resume module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "AI Resume", "status": "route registered"}
