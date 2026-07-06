const form = document.getElementById("urlForm");
if (form) {
  form.addEventListener("submit", () => {
    const btn = document.getElementById("scanBtn");
    btn.querySelector(".btn-text").style.display = "none";
    btn.querySelector(".spinner").style.display = "inline-block";
    btn.disabled = true;
  });
}