from fastapi import APIRouter

router = APIRouter(prefix="/ai-chatbot", tags=["AI Chatbot"])


@router.get("/")
def list_ai_chatbot():
    """
    Placeholder endpoint for the AI Chatbot module.
    Actual business logic will be implemented in upcoming development tasks.
    """
    return {"module": "AI Chatbot", "status": "route registered"}
