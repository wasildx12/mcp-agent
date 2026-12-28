const form = document.querySelector("#chat-form");
const questionInput = document.querySelector("#question");
const sendButton = document.querySelector("#send-button");
const charCount = document.querySelector("#char-count");
const welcome = document.querySelector("#welcome");
const conversation = document.querySelector("#conversation-messages");
const chatScroll = document.querySelector("#chat-scroll");
const connectionPill = document.querySelector("#connection-pill");
const connectionLabel = document.querySelector("#connection-label");
const history = [];

function resizeInput() {
  questionInput.style.height = "auto";
  questionInput.style.height = `${Math.min(questionInput.scrollHeight, 120)}px`;
  charCount.textContent = `${questionInput.value.length} / 2000`;
}

function appendMessage(role, text, tools = [], isError = false) {
  const message = document.createElement("article");
  message.className = `message ${role}${isError ? " error" : ""}`;

  if (role === "assistant") {
    const avatar = document.createElement("span");
    avatar.className = "message-avatar";
    avatar.setAttribute("aria-hidden", "true");
    avatar.textContent = "✳";
    message.append(avatar);
  }

  const body = document.createElement("div");
  body.className = "message-body";
  const label = document.createElement("div");
  label.className = "message-label";
  label.textContent = role === "user" ? "You" : isError ? "Setup needed" : "Fieldnotes agent";
  const bubble = document.createElement("div");
  bubble.className = "message-bubble";
  bubble.textContent = text;
  body.append(label, bubble);

  if (tools.length) {
    const chips = document.createElement("div");
    chips.className = "tool-chips";
    for (const tool of tools) {
      const chip = document.createElement("span");
      chip.className = "tool-chip";
      chip.textContent = `↗ ${tool}`;
      chips.append(chip);
    }
    body.append(chips);
  }

  message.append(body);
  conversation.append(message);
  chatScroll.scrollTop = chatScroll.scrollHeight;
  return message;
}

function appendTyping() {
  const message = document.createElement("article");
  message.className = "message assistant";
  message.setAttribute("aria-label", "Agent is thinking");
  message.innerHTML = '<span class="message-avatar" aria-hidden="true">✳</span><div class="message-body"><div class="message-label">Fieldnotes agent</div><div class="message-bubble"><span class="typing-dots" aria-hidden="true"><i></i><i></i><i></i></span></div></div>';
  conversation.append(message);
  chatScroll.scrollTop = chatScroll.scrollHeight;
  return message;
}

async function checkSetup() {
  try {
    const response = await fetch("/api/health");
    if (!response.ok) throw new Error("Could not check the local agent.");
    const state = await response.json();
    connectionPill.classList.add(state.api_key_configured ? "ready" : "needs-key");
    connectionLabel.textContent = state.api_key_configured ? "Agent ready" : "API key needed";
  } catch {
    connectionPill.classList.add("needs-key");
    connectionLabel.textContent = "Agent unavailable";
  }
}

async function sendQuestion(text) {
  const question = text.trim();
  if (!question || sendButton.disabled) return;

  welcome.hidden = true;
  appendMessage("user", question);
  const typing = appendTyping();
  sendButton.disabled = true;
  questionInput.disabled = true;
  questionInput.value = "";
  resizeInput();

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, history: history.slice(-12) }),
    });
    const result = await response.json();
    typing.remove();
    if (!response.ok) {
      appendMessage("assistant", result.detail || "The request could not be completed.", [], true);
      return;
    }

    const answer = result.answer || "I couldn't produce a response. Try asking in another way.";
    appendMessage("assistant", answer, result.tools_used || []);
    history.push({ role: "user", content: question }, { role: "assistant", content: answer });
    if (history.length > 12) history.splice(0, history.length - 12);
  } catch {
    typing.remove();
    appendMessage("assistant", "I couldn't reach the local agent. Check that the web app is still running, then try again.", [], true);
  } finally {
    sendButton.disabled = false;
    questionInput.disabled = false;
    questionInput.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  sendQuestion(questionInput.value);
});

questionInput.addEventListener("input", resizeInput);
questionInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

document.querySelectorAll("[data-prompt]").forEach((button) => {
  button.addEventListener("click", () => sendQuestion(button.dataset.prompt || ""));
});

resizeInput();
checkSetup();
