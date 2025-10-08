document.addEventListener("DOMContentLoaded", () => {
  const showRegisterBtn = document.getElementById("show-register");
  const welcomeSection = document.getElementById("welcome-section");
  const registerSection = document.getElementById("register-section");

  // Read Django URLs from HTML data attributes
  const registerURL = registerSection?.dataset.registerUrl;
  const loginURL = registerSection?.dataset.loginUrl;

  // Show register form with animation
  if (showRegisterBtn) {
    showRegisterBtn.addEventListener("click", () => {
      welcomeSection.classList.add("fade-out");
      setTimeout(() => {
        welcomeSection.style.display = "none";
        registerSection.classList.remove("hidden");
      }, 600);
    });
  }

  // Handle register form submit
  const registerForm = document.getElementById("register-form");
  if (registerForm) {
    registerForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const formData = new FormData(registerForm);

      fetch(registerURL, {
        method: "POST",
        body: formData,
      })
      .then(response => {
        if (response.ok) {
          window.location.href = loginURL;
        } else {
          alert("Registration failed. Please check your inputs.");
        }
      })
      .catch(err => {
        console.error(err);
        alert("Something went wrong. Please try again.");
      });
    });
  }

  // ==========================
  // 💬 CHATBOT LOGIC
  // ==========================
  const userInput = document.getElementById("user-input");
  const sendButton = document.getElementById("send-button");
  const chatMessages = document.getElementById("chat-messages");

  function appendMessage(sender, message) {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender === "user" ? "user-message" : "bot-message");

    const contentDiv = document.createElement("div");
    contentDiv.classList.add("message-content");
    contentDiv.innerHTML = message;

    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }

  function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    appendMessage("user", text);
    userInput.value = "";

    fetch(chat_ajax_url, {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
        "X-CSRFToken": csrf_token
      },
      body: new URLSearchParams({ query: text })
    })
      .then(res => res.json())
      .then(data => {
        appendMessage("bot", data.bot_response);
      })
      .catch(err => {
        console.error(err);
        appendMessage("bot", "⚠️ An error occurred. Please try again.");
      });
  }

  if (sendButton && userInput) {
    sendButton.addEventListener("click", sendMessage);
    userInput.addEventListener("keypress", (e) => {
      if (e.key === "Enter") sendMessage();
    });
  }
});
