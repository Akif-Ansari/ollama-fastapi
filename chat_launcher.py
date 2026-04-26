#!/usr/bin/env python3
"""
Gemma4 Chat Launcher
Opens the chat interface in your default browser
"""

import webbrowser
import time
import subprocess
import sys
import os

def open_chat_interface():
    """Open the chat interface in the default browser"""
    chat_url = "http://localhost:8000/static/index.html"

    print("🚀 Opening Gemma4 Chat Interface...")
    print(f"📱 URL: {chat_url}")
    print("💡 Make sure your FastAPI server is running with: python main.py")
    # Wait a moment for the server to be ready
    time.sleep(2)

    # Open in default browser
    try:
        webbrowser.open(chat_url)
        print("✅ Chat interface opened in browser!")
    except Exception as e:
        print(f"❌ Could not open browser automatically: {e}")
        print(f"📱 Please manually open: {chat_url}")

def start_server_and_open_chat():
    """Start the FastAPI server and open the chat interface"""
    print("🔧 Starting FastAPI server with Gemma4 integration...")

    try:
        # Start the server
        server = subprocess.Popen(
            [sys.executable, 'main.py'],
            cwd=os.path.dirname(os.path.abspath(__file__))
        )

        print("⏳ Waiting for server to start...")
        time.sleep(3)

        # Check if server is running
        import requests
        try:
            response = requests.get("http://localhost:8000/", timeout=5)
            if response.status_code == 200:
                print("✅ Server started successfully!")
                open_chat_interface()
            else:
                print("❌ Server responded with error:", response.status_code)
        except requests.exceptions.RequestException:
            print("❌ Could not connect to server")

        print("\n📋 Instructions:")
        print("- Chat with Gemma4 in your browser")
        print("- API docs available at: http://localhost:8000/docs")
        print("- Press Ctrl+C to stop the server")

        # Keep the script running
        try:
            server.wait()
        except KeyboardInterrupt:
            print("\n🛑 Stopping server...")
            server.terminate()
            server.wait()
            print("✅ Server stopped")

    except FileNotFoundError:
        print("❌ Error: main.py not found")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--server":
        start_server_and_open_chat()
    else:
        open_chat_interface()