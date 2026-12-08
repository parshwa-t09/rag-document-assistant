
const chatBox = document.getElementById("chat-box");
const questionInput = document.getElementById("question");
const chatForm = document.getElementById("chat-form");
const uploadStatus = document.getElementById("upload-status");

const sendBtn = document.getElementById("send-btn");
const uploadBtn = document.getElementById("upload-btn");
const newChatBtn = document.getElementById("new-chat");

let questionCount = 0;
let documentCount = 0;

function addMessage(text, type) {
    const message = document.createElement("div");

    message.className = `message ${type}`;
    message.textContent = text;

    chatBox.appendChild(message);
    chatBox.scrollTop = chatBox.scrollHeight;

    return message;
}

function setBusy(busy) {
    sendBtn.disabled = busy;
    uploadBtn.disabled = busy;
    newChatBtn.disabled = busy;
}

async function checkBackend() {
    const status = document.getElementById("server-status");

    try {
        const response = await fetch("/");

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        const data = await response.json();

        if (data.status !== "running") {
            throw new Error("Backend unavailable");
        }

        status.textContent = "● Backend Connected";
        status.style.color = "#4ade80";

    } catch {
        status.textContent = "● Backend Offline";
        status.style.color = "#f87171";
    }
}

chatForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const question = questionInput.value.trim();

    if (!question || sendBtn.disabled) return;

    addMessage(question, "user");
    questionInput.value = "";

    questionCount++;
    document.getElementById("question-count")
        .textContent = questionCount;

    setBusy(true);

    const loading = addMessage(
        "Searching documents and generating answer...",
        "assistant"
    );

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail
                    : "Question request failed"
            );
        }

        loading.textContent = data.answer;

    } catch (error) {
        loading.textContent = error.message;
        loading.classList.add("error");

    } finally {
        setBusy(false);
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});

uploadBtn.addEventListener("click", async () => {

    const file = document.getElementById("pdf-file").files[0];

    if (!file) {
        uploadStatus.textContent = "Please select a PDF.";
        return;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        uploadStatus.textContent = "Only PDF files are supported.";
        return;
    }

    if (file.size > 10 * 1024 * 1024) {
        uploadStatus.textContent = "File exceeds 10 MB.";
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    setBusy(true);

    uploadStatus.textContent = "Processing document...";

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail
                    : "Upload failed"
            );
        }

        uploadStatus.textContent =
            `${data.filename} indexed successfully. ` +
            `${data.total_chunks} chunks created.`;

        documentCount++;

        document.getElementById("document-count")
            .textContent = documentCount;

    } catch (error) {
        uploadStatus.textContent = error.message;

    } finally {
        setBusy(false);
    }
});

newChatBtn.addEventListener("click", () => {

    chatBox.replaceChildren();
    questionInput.value = "";
    questionCount = 0;

    document.getElementById("question-count")
        .textContent = questionCount;

    addMessage(
        "New conversation started. Ask about your documents.",
        "assistant"
    );
});

checkBackend();
