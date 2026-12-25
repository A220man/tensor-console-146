"""
tensor-console-146 LLM inference server.

FastAPI-based server with continuous batching, SSD caching,
and Apple Silicon optimization for the macOS menu bar.
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import uvicorn

from app.config import settings, __all__

app = FastAPI(
    title="tensor-console-146",
    description="LLM inference server with continuous batching & SSD caching for Apple Silicon — managed from the macOS menu bar",
    version="0.1.0",
)


@app.get("/health", tags=["monitoring"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "ok",
        "service": "tensor-console-146",
        "version": "0.1.0",
    }


@app.get("/status", tags=["monitoring"])
async def status_endpoint():
    """Status endpoint returning configuration summary."""
    return {
        "service": "tensor-console-146",
        "host": settings.host,
        "port": settings.port,
        "debug": settings.debug,
        "memory_guard_tier": settings.memory_guard_tier,
        "wired_limit_mb": settings.wired_limit_mb,
        "enable_ssd_cache": settings.enable_ssd_cache,
        "mtp_enabled": settings.mtp_enabled,
    }


@app.post("/v1/models", tags=["models"])
async def list_models():
    """List available models."""
    return {
        "data": [
            {
                "id": settings.default_model or "qwen3-8b-mtp",
                "object": "model",
                "created": 1735000000,
                "owned_by": "tensor-console",
            }
        ]
    }


@app.post("/v1/chat/completions", tags=["chat"])
async def chat_completions():
    """Chat completions endpoint (stub)."""
    raise HTTPException(status_code=501, detail="Not implemented yet")


@app.on_event("startup")
async def startup_event():
    """Log startup information."""
    import logging
    logging.getLogger("tensor-console").info(
        f"tensor-console-146 starting on {settings.host}:{settings.port}"
    )
    import logging
    logger = logging.getLogger("tensor-console")
    logger.info(f"Memory guard tier: {settings.memory_guard_tier}")
    logger.info(f"SSD cache enabled: {settings.enable_ssd_cache}")
    logger.info(f"MTP enabled: {settings.mtp_enabled}")


def main():
    """Run the server."""
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )


if __name__ == "__main__":
    main()
