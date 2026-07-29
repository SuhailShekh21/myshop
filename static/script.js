alert("script.js loaded");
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