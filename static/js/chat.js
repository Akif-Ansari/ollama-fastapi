// Modern Chat Interface for Gemma4 API
class Gemma4Chat {
  constructor() {
    this.apiBaseUrl = window.location.origin;
    this.messageInput = document.getElementById("messageInput");
    this.sendButton = document.getElementById("sendButton");
    this.chatMessages = document.getElementById("chatMessages");
    this.typingIndicator = document.getElementById("typingIndicator");
    this.statusIndicator = document.getElementById("statusIndicator");
    this.statusText = document.getElementById("statusText");
    this.charCount = document.getElementById("charCount");

    this.isTyping = false;
    this.messageHistory = [];

    this.init();
  }

  init() {
    this.setupEventListeners();
    this.checkApiHealth();
    this.autoResizeTextarea();
  }

  setupEventListeners() {
    // Send message on button click
    this.sendButton.addEventListener("click", () => this.sendMessage());

    // Send message on Enter (but allow Shift+Enter for new lines)
    this.messageInput.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        this.sendMessage();
      }
    });

    // Update character count
    this.messageInput.addEventListener("input", () => {
      this.updateCharCount();
      this.updateSendButton();
      this.autoResizeTextarea();
    });

    // Auto-focus input
    window.addEventListener("load", () => {
      this.messageInput.focus();
    });
  }

  async checkApiHealth() {
    try {
      const response = await fetch(`${this.apiBaseUrl}/api/llm/health`);
      const data = await response.json();

      if (data.ollama_running) {
        this.setStatus("online", "Gemma4 Ready");
      } else {
        this.setStatus("warning", "Ollama Not Running");
      }
    } catch (error) {
      console.error("Health check failed:", error);
      this.setStatus("error", "Connection Failed");
    }
  }

  setStatus(type, message) {
    const statusDot = this.statusIndicator.querySelector(".status-dot");
    statusDot.className = "status-dot";

    if (type === "online") {
      statusDot.style.backgroundColor = "var(--secondary-color)";
    } else if (type === "warning") {
      statusDot.classList.add("warning");
    } else if (type === "error") {
      statusDot.classList.add("error");
    }

    this.statusText.textContent = message;
  }

  updateCharCount() {
    const count = this.messageInput.value.length;
    this.charCount.textContent = count;
  }

  updateSendButton() {
    const hasText = this.messageInput.value.trim().length > 0;
    const isNotTyping = !this.isTyping;

    this.sendButton.disabled = !hasText || !isNotTyping;

    if (this.isTyping) {
      this.sendButton.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
    } else {
      this.sendButton.innerHTML = '<i class="fas fa-paper-plane"></i>';
    }
  }

  autoResizeTextarea() {
    this.messageInput.style.height = "auto";
    this.messageInput.style.height =
      Math.min(this.messageInput.scrollHeight, 120) + "px";
  }

  async sendMessage() {
    const message = this.messageInput.value.trim();
    if (!message || this.isTyping) return;

    // Add user message to chat
    this.addMessage(message, "user");

    // Clear input
    this.messageInput.value = "";
    this.updateCharCount();
    this.updateSendButton();
    this.autoResizeTextarea();

    // Show typing indicator
    this.showTypingIndicator();

    try {
      const response = await this.callGemma4API(message);
      this.hideTypingIndicator();
      this.addMessage(response, "bot");
    } catch (error) {
      this.hideTypingIndicator();
      this.addMessage(`Error: ${error.message}`, "bot", true);
    }

    // Scroll to bottom
    this.scrollToBottom();
  }

  async callGemma4API(message) {
    const response = await fetch(`${this.apiBaseUrl}/api/llm/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message: message,
        temperature: 0.7,
      }),
    });

    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }

    const data = await response.json();
    return data.response;
  }

  addMessage(text, sender, isError = false) {
    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${sender}`;

    const avatarDiv = document.createElement("div");
    avatarDiv.className = sender === "user" ? "user-avatar" : "bot-avatar";

    const avatarIcon = document.createElement("i");
    avatarIcon.className = sender === "user" ? "fas fa-user" : "fas fa-robot";
    avatarDiv.appendChild(avatarIcon);

    const contentDiv = document.createElement("div");
    contentDiv.className = "message-content";

    const bubbleDiv = document.createElement("div");
    bubbleDiv.className = `message-bubble ${isError ? "error-message" : ""}`;

    const headerDiv = document.createElement("div");
    headerDiv.className = "message-header";

    const nameSpan = document.createElement("span");
    nameSpan.className = "sender-name";
    nameSpan.textContent = sender === "user" ? "You" : "Gemma4";

    const timeSpan = document.createElement("span");
    timeSpan.className = "message-time";
    timeSpan.textContent = this.getCurrentTime();

    headerDiv.appendChild(nameSpan);
    headerDiv.appendChild(timeSpan);

    const textDiv = document.createElement("div");
    textDiv.className = "message-text";
    textDiv.textContent = text;

    bubbleDiv.appendChild(headerDiv);
    bubbleDiv.appendChild(textDiv);
    contentDiv.appendChild(bubbleDiv);

    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);

    this.chatMessages.appendChild(messageDiv);
    this.scrollToBottom();
  }

  showTypingIndicator() {
    this.isTyping = true;
    this.typingIndicator.style.display = "flex";
    this.updateSendButton();
    this.scrollToBottom();
  }

  hideTypingIndicator() {
    this.isTyping = false;
    this.typingIndicator.style.display = "none";
    this.updateSendButton();
  }

  scrollToBottom() {
    setTimeout(() => {
      this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }, 100);
  }

  getCurrentTime() {
    const now = new Date();
    return now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  }
}

// Initialize the chat when DOM is loaded
document.addEventListener("DOMContentLoaded", () => {
  new Gemma4Chat();
});

// Add some utility functions for better UX
document.addEventListener("keydown", (e) => {
  // Focus input when typing anywhere (except in input fields)
  if (
    e.key.length === 1 &&
    !e.ctrlKey &&
    !e.metaKey &&
    e.target.tagName !== "INPUT" &&
    e.target.tagName !== "TEXTAREA"
  ) {
    document.getElementById("messageInput").focus();
  }
});
