alert("JS Loaded!");
document.body.style.background = "red";

document.addEventListener("DOMContentLoaded", () => {

    const chatBox = document.getElementById("chatBox");

    function addMessage(text, sender) {
        const msg = document.createElement("div");
        msg.classList.add("message", sender);
        msg.innerText = text;
        chatBox.appendChild(msg);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function showTyping() {
        const typing = document.createElement("div");
        typing.classList.add("typing");
        typing.id = "typing";
        typing.innerText = "Assistant is typing...";
        chatBox.appendChild(typing);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function removeTyping() {
        const typing = document.getElementById("typing");
        if (typing) typing.remove();
    }

    window.sendMessage = async function () {
        const input = document.getElementById("userInput");
        const text = input.value.trim();

        if (text === "") return;

        addMessage(text, "user");
        input.value = "";

        showTyping();

        try {
            const response = await fetch(`/bot/chat/?message=${encodeURIComponent(text)}`);
            const data = await response.json();

            removeTyping();
            addMessage(data.reply, "bot");

        } catch (error) {
            removeTyping();
            addMessage("Server error. Please try again.", "bot");
        }
    };

  
    window.sendPreset = function (text) {
        document.getElementById("userInput").value = text;
        window.sendMessage();
    };

  
    document.getElementById("userInput").addEventListener("keypress", function (e) {
        if (e.key === "Enter") {
            window.sendMessage();
        }
    });


    addMessage(
        "Hi 👋 I’m your school assistant. Ask me about admission, fees, or courses.",
        "bot"
    );

});