document.addEventListener("DOMContentLoaded", () => {
    const dialog = document.querySelector(".gallery-lightbox");
    const dialogImage = dialog?.querySelector("img");
    const closeButton = dialog?.querySelector(".lightbox-close");

    if (!dialog || !dialogImage || !closeButton) return;

    document.querySelectorAll(".memory-photo-button").forEach((button) => {
        button.addEventListener("click", () => {
            dialogImage.src = button.dataset.fullImage;
            dialogImage.alt = button.dataset.imageAlt || "Gallery photograph";
            dialog.showModal();
        });
    });

    closeButton.addEventListener("click", () => dialog.close());

    dialog.addEventListener("click", (event) => {
        if (event.target === dialog) dialog.close();
    });

    dialog.addEventListener("close", () => {
        dialogImage.removeAttribute("src");
        dialogImage.alt = "";
    });
});
