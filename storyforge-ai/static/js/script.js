const form = document.querySelector("#story-form");
const modelSelect = document.querySelector("#model");
const generateButton = document.querySelector("#generate-button");
const emptyState = document.querySelector("#empty-state");
const loadingState = document.querySelector("#loading-state");
const storyResult = document.querySelector("#story-result");
const systemMessage = document.querySelector("#system-message");
const generationStatusMessages = [
  "Gathering a little magic for your world.",
  "Following your character into the unknown.",
  "Finding just the right words.",
];

let isGenerating = false;
let lastStory = null;
let loadingMessageTimer = null;

function setStatusDot(dot, state) {
  dot.classList.remove("is-checking", "is-connected", "is-disconnected");
  dot.classList.add(state);
}

function setSystemMessage(message, isError = false) {
  systemMessage.textContent = message || "";
  systemMessage.hidden = !message;
  systemMessage.classList.toggle("is-error", isError);
}

function setSelectedModelStatus() {
  const selectedModel = modelSelect.value;
  document.querySelector("#selected-model").textContent = selectedModel || "No model selected";
  generateButton.disabled = isGenerating || !selectedModel;
}

function populateModels(models, preferredModel) {
  modelSelect.replaceChildren();

  if (!models.length) {
    const option = new Option("No models installed", "");
    modelSelect.add(option);
    modelSelect.disabled = true;
    setSelectedModelStatus();
    return;
  }

  models.forEach((modelName) => {
    modelSelect.add(new Option(modelName, modelName));
  });
  modelSelect.disabled = false;

  if (models.includes(preferredModel)) {
    modelSelect.value = preferredModel;
  } else {
    modelSelect.selectedIndex = 0;
  }
  setSelectedModelStatus();
}

async function loadStatus() {
  const navDot = document.querySelector("#nav-status-dot");
  const serverDot = document.querySelector("#server-dot");
  const navText = document.querySelector("#nav-status-text");

  try {
    const response = await fetch("/api/status", { headers: { Accept: "application/json" } });
    const status = await response.json();
    if (!response.ok) {
      throw new Error(status.error || "Could not check the local Ollama status.");
    }

    const isConnected = Boolean(status.available);
    setStatusDot(navDot, isConnected ? "is-connected" : "is-disconnected");
    setStatusDot(serverDot, isConnected ? "is-connected" : "is-disconnected");
    navText.textContent = isConnected ? "Ollama connected" : "Ollama unavailable";
    document.querySelector("#server-status").textContent = isConnected ? "Connected" : "Unavailable";
    document.querySelector("#model-count").textContent =
      `${status.model_count} ${status.model_count === 1 ? "model" : "models"}`;
    populateModels(status.models || [], status.default_model || "llama3.2");
    setSystemMessage(status.error, !isConnected);
  } catch (error) {
    setStatusDot(navDot, "is-disconnected");
    setStatusDot(serverDot, "is-disconnected");
    navText.textContent = "Status unavailable";
    document.querySelector("#server-status").textContent = "Status unavailable";
    document.querySelector("#model-count").textContent = "Unavailable";
    populateModels([], "");
    setSystemMessage(error.message || "Could not reach the StoryForge server.", true);
  }
}

function showPanel(panel) {
  emptyState.hidden = panel !== "empty";
  loadingState.hidden = panel !== "loading";
  storyResult.hidden = panel !== "story";
}

function renderStory(result) {
  document.querySelector("#story-title").textContent = result.title || "Your Story";
  document.querySelector("#story-model").textContent = result.model || modelSelect.value;

  const body = document.querySelector("#story-body");
  body.replaceChildren();
  result.story.split(/\n\s*\n/).forEach((paragraph) => {
    const text = paragraph.trim();
    if (text) {
      const element = document.createElement("p");
      element.textContent = text;
      body.append(element);
    }
  });

  if (!body.childElementCount) {
    const element = document.createElement("p");
    element.textContent = result.story;
    body.append(element);
  }

  lastStory = result;
  document.querySelector("#copy-feedback").textContent = "";
  showPanel("story");
}

function startLoadingMessages() {
  let messageIndex = 0;
  const loadingMessage = document.querySelector("#loading-message");
  loadingMessage.textContent = generationStatusMessages[messageIndex];
  loadingMessageTimer = window.setInterval(() => {
    messageIndex = (messageIndex + 1) % generationStatusMessages.length;
    loadingMessage.textContent = generationStatusMessages[messageIndex];
  }, 3500);
}

function stopLoadingMessages() {
  if (loadingMessageTimer !== null) {
    window.clearInterval(loadingMessageTimer);
    loadingMessageTimer = null;
  }
}

async function generateStory(event) {
  event.preventDefault();
  if (isGenerating) return;

  if (!form.reportValidity()) return;

  const payload = {
    character: form.elements.character.value.trim(),
    location: form.elements.location.value.trim(),
    theme: form.elements.theme.value.trim(),
    model: modelSelect.value,
  };
  if (Object.values(payload).some((value) => !value)) {
    setSystemMessage("Complete all story details and choose an installed model.", true);
    return;
  }

  isGenerating = true;
  generateButton.disabled = true;
  generateButton.querySelector(".button-label").textContent = "Forging your story…";
  setSystemMessage("");
  showPanel("loading");
  startLoadingMessages();

  try {
    const response = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(payload),
    });
    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "Your story could not be generated. Please try again.");
    }
    renderStory(result);
  } catch (error) {
    showPanel(lastStory ? "story" : "empty");
    setSystemMessage(error.message || "A connection error occurred. Please try again.", true);
  } finally {
    stopLoadingMessages();
    isGenerating = false;
    generateButton.querySelector(".button-label").textContent = "Generate my story";
    generateButton.disabled = !modelSelect.value || modelSelect.disabled;
  }
}

async function copyStory() {
  if (!lastStory) return;
  const text = `${lastStory.title || "Your Story"}\n\n${lastStory.story}`;
  const feedback = document.querySelector("#copy-feedback");
  try {
    await navigator.clipboard.writeText(text);
    feedback.textContent = "Story copied to your clipboard.";
  } catch {
    feedback.textContent = "Copy is unavailable in this browser. You can download your story instead.";
  }
}

function downloadStory() {
  if (!lastStory) return;
  const text = `${lastStory.title || "Your Story"}\n\n${lastStory.story}\n`;
  const blob = new Blob([text], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = `${(lastStory.title || "story").replace(/[<>:"/\\|?*\x00-\x1f]/g, "").trim() || "story"}.txt`;
  document.body.append(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

form.addEventListener("submit", generateStory);
modelSelect.addEventListener("change", setSelectedModelStatus);
document.querySelector("#copy-button").addEventListener("click", copyStory);
document.querySelector("#download-button").addEventListener("click", downloadStory);
document.querySelector("#regenerate-button").addEventListener("click", () => form.requestSubmit());
loadStatus();
