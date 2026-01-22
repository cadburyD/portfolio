document.addEventListener("DOMContentLoaded", () => {

  /* MOBILE MENU */
  const menuToggle = document.getElementById("menuToggle");
  const navLinks = document.querySelector(".nav-links");

  if (menuToggle) {
    menuToggle.addEventListener("click", () => {
      navLinks.classList.toggle("show");
    });
  }

  /* DARK MODE */
  const darkToggle = document.getElementById("darkToggle");
  if (darkToggle) {
    darkToggle.addEventListener("click", () => {
      document.body.classList.toggle("dark");
    });
  }

  /* TYPING EFFECT */
  const text = "Building clean and reliable web applications using Flask, JavaScript, and SQLite";

  let i = 0;
  const typingSpan = document.getElementById("typing");

  function typeEffect() {
    if (i < text.length) {
      typingSpan.textContent += text.charAt(i);
      i++;
      setTimeout(typeEffect, 50);
    }
  }

  if (typingSpan) typeEffect();
});
