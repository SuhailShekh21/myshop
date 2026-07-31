alert("confirm to ok click");
const aiButton = document.getElementById("ai-button");
const aiPopup = document.getElementById("ai-popup");
const closeAI = document.getElementById("close-ai");

if (aiButton && aiPopup) {
    aiButton.onclick = function () {
        aiPopup.style.display = "block";
    };
}

if (closeAI && aiPopup) {
    closeAI.onclick = function () {
        aiPopup.style.display = "none";
    };
}


const password = document.getElementById("password");
const togglePassword = document.getElementById("togglePassword");

if (password && togglePassword) {
    togglePassword.addEventListener("click", function () {
        if (password.type === "password") {
            password.type = "text";
            this.textContent = "🙈";
        } else {
            password.type = "password";
            this.textContent = "👁";
        }
    });
}
const slider = document.querySelector('#homeSlider');

if (slider) {
    new bootstrap.Carousel(slider, {
        interval: 3000,
        ride: 'carousel',
        pause: false,
        wrap: true
    });
}
function sendChatMessage() {
    const input = document.getElementById("chat-input");
    const chatBox = document.getElementById("chat-box");
    const message = input.value.trim();
    if (message === "") return;

    const userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.textContent = message;
    chatBox.appendChild(userDiv);

    const reply = getBotReply(message.toLowerCase());

    setTimeout(function () {
        const botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.textContent = reply;
        chatBox.appendChild(botDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }, 400);

    input.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;
}

function getBotReply(msg) {
    if (msg.includes("price") || msg.includes("cost")) {
        return "You can check prices on our Products page. Tap the 🛍 Products button below!";
    }
    if (msg.includes("order") || msg.includes("track")) {
        return "You can check your orders anytime under 📦 My Orders.";
    }
    if (msg.includes("cart")) {
        return "Tap 🛒 Cart to view items you've added.";
    }
    if (msg.includes("delivery") || msg.includes("shipping")) {
        return "We usually deliver within 3-5 business days!";
    }
    if (msg.includes("return") || msg.includes("refund")) {
        return "You can request a return within 7 days of delivery.";
    }
    if (msg.includes("login") || msg.includes("signup") || msg.includes("account")) {
        return "You can login or create an account from the top navigation bar.";
    }
    if (msg.includes("payment")) {
        return "We support Cash on Delivery for now. More options coming soon!";
    }
    if (msg.includes("hi") || msg.includes("hello") || msg.includes("hey")) {
        return "Hey there! 😊 How can I help you today?";
    }
    if (msg.includes("thank")) {
        return "You're welcome! Happy shopping! 🛍";
    }
    return "I'm not sure about that yet, but you can explore Products, Cart, or My Orders below!";
}