// --- Sidebar collapse/expand -----------------------------------------
const layout = document.querySelector(".layout");
const collapseToggle = document.getElementById("collapseToggle");

function applyCollapse(collapsed) {
  layout.classList.toggle("collapsed", collapsed);
  localStorage.setItem("lernen-sidebar-collapsed", collapsed ? "1" : "0");
}

applyCollapse(localStorage.getItem("lernen-sidebar-collapsed") === "1");

collapseToggle.addEventListener("click", () => {
  applyCollapse(!layout.classList.contains("collapsed"));
});

// --- Theme toggle ---------------------------------------------------
const root = document.documentElement;
const themeToggle = document.getElementById("themeToggle");
const themeIcon = document.getElementById("themeIcon");
const themeLabel = document.getElementById("themeLabel");

function applyTheme(theme) {
  root.setAttribute("data-theme", theme);
  themeIcon.textContent = theme === "dark" ? "☀️" : "🌙";
  themeLabel.textContent = theme === "dark" ? "Light mode" : "Dark mode";
  localStorage.setItem("lernen-theme", theme);
}

const savedTheme = localStorage.getItem("lernen-theme")
  || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
applyTheme(savedTheme);

themeToggle.addEventListener("click", () => {
  const current = root.getAttribute("data-theme");
  applyTheme(current === "dark" ? "light" : "dark");
});

// --- Learned words list -----------------------------------------------
// PLACEHOLDER DATA — replace with real words from Django (render server-side
// with {% for word in learned_words %}, or fetch via an API endpoint and
// call renderWords(data) below). Each word needs a unique `id` so delete
// can eventually call something like DELETE /api/words/<id>/.
let words = [
  { id: 1, en: "apple", fa: "سیب" },
  { id: 2, en: "book", fa: "کتاب" },
  { id: 3, en: "window", fa: "پنجره" },
  { id: 4, en: "friend", fa: "دوست" },
  { id: 5, en: "journey", fa: "سفر" },
];

function renderWords() {
  const list = document.getElementById("wordList");
  list.innerHTML = "";

  if (!words || words.length === 0) {
    list.innerHTML = `<li class="empty-state">No words learned yet — start a review to add some.</li>`;
    return;
  }

  words.forEach(word => {
    const li = document.createElement("li");
    li.innerHTML = `
      <span class="word-text">
        <span class="word-en">${word.en}</span>
        <span class="word-fa">${word.fa}</span>
      </span>
      <button class="delete-btn" data-id="${word.id}" title="Delete word">✕</button>
    `;
    list.appendChild(li);
  });

  document.querySelectorAll(".delete-btn").forEach(btn => {
    btn.addEventListener("click", () => deleteWord(Number(btn.dataset.id)));
  });
}

function deleteWord(id) {
  // TODO: call your Django endpoint here, e.g.
  // fetch(`/api/words/${id}/`, { method: "DELETE", headers: {"X-CSRFToken": csrftoken} })
  //   .then(() => { words = words.filter(w => w.id !== id); renderWords(); updateStats(); });
  words = words.filter(w => w.id !== id);
  renderWords();
  updateStats();
}

function updateStats() {
  document.getElementById("statWords").textContent = words.length;
}

renderWords();