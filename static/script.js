const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");

// Add a message to the chat
function addMessage(text, className) {
    const div = document.createElement("div");
    div.className = className;
    div.textContent = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Send a message to the Flask backend
async function sendMessage() {

    const message = userInput.value.trim();

    if (message === "") return;

    addMessage(message, "user-message");

    userInput.value = "";

    // Show temporary thinking message
    const thinking = document.createElement("div");
    thinking.className = "bot-message";
    thinking.textContent = "Thinking...";
    chatBox.appendChild(thinking);
    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        thinking.remove();

        addMessage(data.reply, "bot-message");

    } catch (error) {

        thinking.remove();

        addMessage(
            "Error: Unable to connect to the server.",
            "bot-message"
        );

        console.error(error);
    }
}

// Send button
sendBtn.addEventListener("click", sendMessage);

// Press Enter
userInput.addEventListener("keypress", function(event){

    if(event.key === "Enter"){

        sendMessage();

    }

});

// New Chat button
newChatBtn.addEventListener("click", async function(){

    await fetch("/clear",{
        method:"POST"
    });

    chatBox.innerHTML = "";

    addMessage(
        "Hello 👋\n\nNew conversation started.",
        "bot-message"
    );

});

// Load previous chat history
async function loadHistory(){

    try{

        const response = await fetch("/history");

        const history = await response.json();

        console.log("History:", history);

    }catch(error){

        console.log(error);

    }

}

loadHistory();
