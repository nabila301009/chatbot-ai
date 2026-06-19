const chatBox = document.getElementById("chatBox");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const resetBtn = document.getElementById("resetBtn");
 
function addMessage(text, sender) {
  const messageDiv = document.createElement("div");
  messageDiv.className = `message ${sender}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  messageDiv.appendChild(bubble);
  chatBox.appendChild(messageDiv);
  chatBox.scrollTop = chatBox.scrollHeight;
  return messageDiv;
}
 
function addTypingIndicator() {
  const div = document.createElement("div");
  div.className = "typing";
  div.id = "typingIndicator";
  div.textContent = "Sedang mengetik...";
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}
 
function removeTypingIndicator() {
  const el = document.getElementById("typingIndicator");
  if (el) el.remove();
}
 
chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const message = messageInput.value.trim();
  if (!message) return;
 
  addMessage(message, "user");
  messageInput.value = "";
  addTypingIndicator();
 
  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const data = await res.json();
    removeTypingIndicator();
 
    if (data.error) {
      addMessage(data.error, "error");
    } else {
      addMessage(data.reply, "bot");
    }
  } catch (err) {
    removeTypingIndicator();
    addMessage("Gagal terhubung ke server.", "error");
  }
});
 
resetBtn.addEventListener("click", async () => {
  await fetch("/api/reset", { method: "POST" });
  chatBox.innerHTML = "";
  addMessage("Obrolan baru dimulai. Ada yang bisa saya bantu?", "bot");
});