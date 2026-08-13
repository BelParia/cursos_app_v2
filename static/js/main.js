document.addEventListener("DOMContentLoaded", () => {
    const textarea = document.querySelector("#comentario");
    if (!textarea) return;

    const helper = textarea.parentElement.querySelector(".field-help");
    const updateCounter = () => {
        if (helper && !helper.classList.contains("field-error")) {
            helper.textContent = `${textarea.value.length}/500 caracteres`;
        }
    };

    textarea.addEventListener("input", updateCounter);
    updateCounter();
});
