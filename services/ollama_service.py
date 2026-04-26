import httpx
from typing import List, Optional, Dict, Any
import json
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from schema.ollama import OllamaRequest, OllamaGenerateResponse, OllamaChatResponse, ChatMessage


class OllamaService:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.client = httpx.AsyncClient(timeout=300.0)  # 5 minute timeout for LLM responses

    async def generate(self, prompt: str, model: str = "gemma4", options: Optional[Dict[str, Any]] = None) -> str:
        """Generate text using Ollama"""
        request_data = OllamaRequest(
            model=model,
            prompt=prompt,
            stream=False,
            options=options
        )

        try:
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json=request_data.dict(),
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()

            result = response.json()
            return result.get("response", "")

        except httpx.RequestError as e:
            raise Exception(f"Failed to connect to Ollama: {str(e)}")
        except httpx.HTTPStatusError as e:
            raise Exception(f"Ollama API error: {e.response.status_code} - {e.response.text}")

    async def chat(self, messages: List[ChatMessage], model: str = "gemma4", options: Optional[Dict[str, Any]] = None) -> OllamaChatResponse:
        """Chat with Ollama using conversation format"""
        request_data = {
            "model": model,
            "messages": [msg.dict() for msg in messages],
            "stream": False
        }

        if options:
            request_data["options"] = options

        try:
            response = await self.client.post(
                f"{self.base_url}/api/chat",
                json=request_data,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()

            result = response.json()
            return OllamaChatResponse(**result)

        except httpx.RequestError as e:
            raise Exception(f"Failed to connect to Ollama: {str(e)}")
        except httpx.HTTPStatusError as e:
            raise Exception(f"Ollama API error: {e.response.status_code} - {e.response.text}")

    async def list_models(self) -> List[Dict[str, Any]]:
        """List available models in Ollama"""
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            response.raise_for_status()
            return response.json().get("models", [])
        except httpx.RequestError as e:
            raise Exception(f"Failed to connect to Ollama: {str(e)}")
        except httpx.HTTPStatusError as e:
            raise Exception(f"Ollama API error: {e.response.status_code} - {e.response.text}")

    async def check_health(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            return response.status_code == 200
        except:
            return False

    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()


# Global service instance
ollama_service = OllamaService()