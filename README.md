# FastAPI with Ollama Gemma4 Integration

A FastAPI application that integrates with Ollama's Gemma4 model running locally.

## Prerequisites

1. **Python 3.9+**
2. **Ollama** installed and running
3. **Gemma4 model** pulled in Ollama

## Setup

1. **Install Ollama** (if not already installed):

   ```bash
   # On macOS
   brew install ollama
   ```

2. **Start Ollama and pull Gemma4**:

   ```bash
   ollama run gemma4
   ```

   This will download the Gemma4 model if not already available.

3. **Install Python dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the FastAPI application**:
   ```bash
   python main.py
   ```

The API will be available at `http://localhost:8000`

## 🚀 Quick Start with Chat UI

The easiest way to test your Gemma4 integration is through the built-in chat interface:

```bash
# Option 1: Start server and open chat automatically
python chat_launcher.py --server

# Option 2: Start server manually, then open chat
python main.py
# Then visit: http://localhost:8000/static/index.html
```

## API Endpoints

### Health Check

- **GET** `/api/llm/health` - Check if Ollama is running

### Chat with Gemma4

- **POST** `/api/llm/chat`
  ```json
  {
    "message": "Hello, how are you?",
    "temperature": 0.7,
    "max_tokens": 100
  }
  ```

### Generate Text

- **POST** `/api/llm/generate?prompt=Your prompt here&temperature=0.7`

### List Models

- **GET** `/api/llm/models` - List all available Ollama models

## 💬 Chat Interface

A modern, responsive web-based chat interface is included for easy testing:

### Features
- **Real-time chat** with Gemma4 model
- **Modern UI** inspired by Gemini/Claude/ChatGPT
- **Typing indicators** and smooth animations
- **Connection status** monitoring
- **Responsive design** for mobile and desktop
- **Message history** with timestamps
- **Error handling** with user-friendly messages

### Accessing the Chat UI

1. **Via Launcher (Recommended):**
   ```bash
   python chat_launcher.py --server
   ```

2. **Manual Access:**
   - Start server: `python main.py`
   - Open browser: `http://localhost:8000/static/index.html`

3. **Direct API Testing:**
   ```bash
   curl -X POST "http://localhost:8000/api/llm/chat" \
        -H "Content-Type: application/json" \
        -d '{"message": "Hello Gemma4!"}'
   ```

## Project Structure

```
fast-api/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── routers/
│   └── llm.py             # LLM API endpoints
├── schema/
│   └── ollama.py          # Pydantic models for requests/responses
├── services/
│   └── ollama_service.py  # Ollama integration service
└── models/                # (For future data models)
```

## Testing the API

You can test the API using curl:

```bash
# Health check
curl http://localhost:8000/api/llm/health

# Chat with Gemma4
curl -X POST "http://localhost:8000/api/llm/chat" \
     -H "Content-Type: application/json" \
     -d '{"message": "Explain quantum computing in simple terms"}'
```

Or visit `http://localhost:8000/docs` for the interactive Swagger UI.

## Troubleshooting

1. **"Failed to connect to Ollama"**: Make sure Ollama is running with `ollama run gemma4`
2. **Model not found**: Ensure Gemma4 is pulled with `ollama pull gemma4`
3. **Port issues**: Ollama runs on port 11434 by default. If you changed it, update the service.

## Development

To modify the application:

1. Edit the schemas in `schema/ollama.py` for request/response models
2. Update the service in `services/ollama_service.py` for Ollama integration
3. Add new endpoints in `routers/llm.py`
4. Update `main.py` to include new routers
