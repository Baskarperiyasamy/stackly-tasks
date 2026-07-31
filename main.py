import logging

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from core.config import settings
from core.logging_config import configure_logging
from routes import (
    admin,
    ai_chatbot,
    ai_document,
    ai_resume,
    auth,
    marketplace,
    notifications,
    subscriptions,
    tenants,
    users,
)

configure_logging(debug=settings.DEBUG)
logger = logging.getLogger("app")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Initial backend project setup",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global exception handlers
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    logger.warning("HTTP error on %s: %s", request.url.path, exc.detail)
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "message": exc.detail},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning("Validation error on %s: %s", request.url.path, exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"success": False, "message": "Validation error", "errors": exc.errors()},
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s", request.url.path)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"success": False, "message": "Internal server error"},
    )


# Route registration
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tenants.router)
app.include_router(marketplace.router)
app.include_router(subscriptions.router)
app.include_router(notifications.router)
app.include_router(admin.router)
app.include_router(ai_chatbot.router)
app.include_router(ai_resume.router)
app.include_router(ai_document.router)


@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok"}


@app.get("/version", tags=["System"])
def version():
    return {"app_name": settings.APP_NAME, "version": settings.APP_VERSION}


@app.on_event("startup")
def on_startup():
    logger.info("%s v%s starting up in %s mode", settings.APP_NAME, settings.APP_VERSION, settings.ENVIRONMENT)
