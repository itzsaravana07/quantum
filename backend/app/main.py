"""
FastAPI application initialization and setup.
Main entry point for Q SYNC backend.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.openapi.utils import get_openapi
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.logger import get_logger
from app.core.startup import setup_events
from app.exceptions.global_exception_handler import register_exception_handlers

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown."""
    logger.info("Application starting...")
    yield
    logger.info("Application shutting down...")


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    
    app = FastAPI(
        title=settings.APP_NAME,
        description="A Hybrid Quantum-Powered, Post-Quantum Secure Emergency Response Platform",
        version=settings.APP_VERSION,
        debug=settings.DEBUG,
        lifespan=lifespan
    )
    
    # Setup CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Setup trusted hosts
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=settings.ALLOWED_HOSTS
    )
    
    # Setup GZIP compression
    app.add_middleware(GZipMiddleware, minimum_size=1000)
    
    # Setup exception handlers
    register_exception_handlers(app)
    
    # Setup lifecycle events
    setup_events(app)
    
    # Include routers (to be added)
    logger.info("FastAPI application configured successfully")
    
    return app


def custom_openapi():
    """Custom OpenAPI schema."""
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="Q SYNC - Hybrid Quantum-Powered Emergency Response Platform",
        routes=app.routes,
    )
    
    openapi_schema["info"]["x-logo"] = {
        "url": "https://qsync.emergency/logo.png"
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema


# Create the FastAPI app instance
app = create_app()

# Set custom OpenAPI
app.openapi = custom_openapi


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION,
        "environment": settings.ENV
    }


# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    """Root endpoint."""
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "message": "Welcome to Q SYNC Emergency Response Platform"
    }


# Documentation endpoint
@app.get("/docs-redirect", tags=["Documentation"])
async def docs_redirect():
    """Redirect to API documentation."""
    return {
        "swagger": "/docs",
        "redoc": "/redoc",
        "openapi": "/openapi.json"
    }
