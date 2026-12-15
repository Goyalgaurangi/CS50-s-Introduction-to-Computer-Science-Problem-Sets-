document.addEventListener("DOMContentLoaded", () => {
  // Highlight selected quiz answers.
  document.querySelectorAll(".quiz-option input").forEach((input) => {
    input.addEventListener("change", () => {
      const group = input.closest(".option-grid");
      group.querySelectorAll(".quiz-option").forEach((label) => label.classList.remove("selected"));
      input.closest(".quiz-option").classList.add("selected");
    });
  });
});
