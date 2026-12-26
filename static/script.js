
const chatBody = document.getElementById("chatBody");
const userInput = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");

function addMessage(message, className) {
    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", className);
    messageDiv.textContent = message;

    chatBody.appendChild(messageDiv);
    chatBody.scrollTop = chatBody.scrollHeight;
}

async function sendMessage() {
    const question = userInput.value.trim();

    if (question === "") {
        return;
    }

    addMessage(question, "user-message");

    userInput.value = "";
    sendButton.disabled = true;

    const loadingMessage = document.createElement("div");
    loadingMessage.classList.add("message", "bot-message");
    loadingMessage.textContent = "Typing...";
    chatBody.appendChild(loadingMessage);

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        loadingMessage.remove();

        if (!response.ok) {
            addMessage(data.answer || "Something went wrong.", "bot-message");
        } else {
            addMessage(data.answer, "bot-message");
        }

    } catch (error) {
        loadingMessage.remove();
        addMessage("Unable to connect to the server. Please try again.", "bot-message");
    }

    sendButton.disabled = false;
    userInput.focus();
}

userInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
