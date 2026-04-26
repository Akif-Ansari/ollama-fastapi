from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from routers.llm import router as llm_router
from services.ollama_service import ollama_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting FastAPI application with Ollama Gemma4 integration...")

    # Check Ollama health on startup
    try:
        is_healthy = await ollama_service.check_health()
        if is_healthy:
            print("✅ Ollama is running and accessible")
        else:
            print("⚠️  Ollama is not accessible. Make sure 'ollama run gemma4' is running")
    except Exception as e:
        print(f"⚠️  Could not check Ollama status: {e}")

    yield

    # Shutdown
    print("Shutting down FastAPI application...")
    await ollama_service.close()


app = FastAPI(
    title="FastAPI with Ollama Gemma4",
    description="A FastAPI application that integrates with Ollama's Gemma4 model running locally",
    version="1.0.0",
    lifespan=lifespan
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(llm_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "FastAPI with Ollama Gemma4 Integration",
        "docs": "/docs",
        "chat_ui": "/chat",
        "health": "/api/llm/health"
    }


@app.get("/chat")
async def chat_ui():
    """Serve the chat interface"""
    return {
        "message": "Chat interface available at /static/index.html",
        "direct_link": "/static/index.html"
    }


@app.get("/status")
async def status():
    """Application status"""
    ollama_healthy = await ollama_service.check_health()
    return {
        "application": "running",
        "ollama": "healthy" if ollama_healthy else "unhealthy",
        "model": "gemma4"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
