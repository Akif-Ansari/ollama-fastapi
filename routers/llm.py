from fastapi import APIRouter, HTTPException, Depends # type: ignore
from typing import List, Optional
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from schema.ollama import ChatRequest, ChatResponse, ChatMessage
from services.ollama_service import ollama_service

router = APIRouter(prefix="/api/llm", tags=["LLM"])


@router.post("/chat", response_model=ChatResponse)
async def chat_with_gemma4(request: ChatRequest):
    """Chat with Gemma4 model"""
    try:
        # Create messages for chat
        messages = [
            ChatMessage(role="user", content=request.message)
        ]

        # Set up options
        options = {}
        if request.temperature is not None:
            options["temperature"] = request.temperature
        if request.max_tokens is not None:
            options["num_predict"] = request.max_tokens

        # Call Ollama service
        response = await ollama_service.chat(
            messages=messages,
            model="gemma4",
            options=options if options else None
        )

        return ChatResponse(
            response=response.message.content,
            context=None,  # Chat API doesn't return context in the same way
            model=response.model
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate")
async def generate_text(prompt: str, temperature: Optional[float] = 0.7, max_tokens: Optional[int] = None):
    """Generate text with Gemma4 model"""
    try:
        options = {}
        if temperature is not None:
            options["temperature"] = temperature
        if max_tokens is not None:
            options["num_predict"] = max_tokens

        response = await ollama_service.generate(
            prompt=prompt,
            model="gemma4",
            options=options if options else None
        )

        return {"response": response, "model": "gemma4"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/models")
async def list_models():
    """List available Ollama models"""
    try:
        models = await ollama_service.list_models()
        return {"models": models}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Check if Ollama is running"""
    try:
        is_healthy = await ollama_service.check_health()
        return {"status": "healthy" if is_healthy else "unhealthy", "ollama_running": is_healthy}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))