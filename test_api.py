#!/usr/bin/env python3
import requests
import json
import time

def test_api():
    base_url = "http://localhost:8000"

    print("🧪 Testing FastAPI Ollama Gemma4 Integration")
    print("=" * 50)

    # Test 1: Root endpoint
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Root endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")

    # Test 2: Health check
    try:
        response = requests.get(f"{base_url}/api/llm/health")
        if response.status_code == 200:
            data = response.json()
            if data.get("ollama_running"):
                print("✅ Ollama health check passed")
            else:
                print("⚠️  Ollama health check: not running")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {e}")

    # Test 3: Chat endpoint
    try:
        payload = {
            "message": "What is the capital of France?",
            "temperature": 0.1
        }
        response = requests.post(
            f"{base_url}/api/llm/chat",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 200:
            data = response.json()
            print("✅ Chat endpoint working")
            print(f"   Model: {data.get('model')}")
            print(f"   Response: {data.get('response')[:100]}...")
        else:
            print(f"❌ Chat endpoint failed: {response.status_code}")
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"❌ Chat endpoint error: {e}")

    # Test 4: List models
    try:
        response = requests.get(f"{base_url}/api/llm/models")
        if response.status_code == 200:
            data = response.json()
            models = data.get("models", [])
            print("✅ Models endpoint working")
            print(f"   Available models: {len(models)}")
            gemma4_found = any("gemma4" in model.get("name", "") for model in models)
            if gemma4_found:
                print("   ✅ Gemma4 model found")
            else:
                print("   ⚠️  Gemma4 model not found in list")
        else:
            print(f"❌ Models endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Models endpoint error: {e}")

    print("\n🎉 API testing complete!")

if __name__ == "__main__":
    test_api()