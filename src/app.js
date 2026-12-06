import { content } from "./content.js";

const supported = ["kk", "ru", "en"];
const nav = document.getElementById("primary-nav");
const menu = document.querySelector('[data-testid="menu"]');
const status = document.getElementById("form-status");
let language = "en";

function readLanguage() {
  try {
    const saved = window.localStorage.getItem("portfolio-language");
    if (supported.includes(saved)) return saved;
  } catch (_) { /* Storage may be disabled. */ }
  return "en";
}

function setLanguage(next) {
  if (!supported.includes(next)) return;
  language = next;
  const strings = content[next];
  document.documentElement.lang = next;
  document.title = strings.title;
  document.querySelector('meta[name="description"]').content = strings.description;
  for (const element of document.querySelectorAll("[data-i18n]")) {
    const key = element.dataset.i18n;
    if (typeof strings[key] === "string") element.textContent = strings[key];
  }
  for (const element of document.querySelectorAll("[data-i18n-placeholder]")) {
    element.placeholder = strings[element.dataset.i18nPlaceholder];
  }
  for (const element of document.querySelectorAll("[data-i18n-aria-label]")) {
    element.setAttribute("aria-label", strings[element.dataset.i18nAriaLabel]);
  }
  for (const element of document.querySelectorAll("[data-i18n-alt]")) {
    element.alt = strings[element.dataset.i18nAlt];
  }
  for (const button of document.querySelectorAll("[data-lang]")) {
    button.setAttribute("aria-pressed", String(button.dataset.lang === next));
  }
  status.textContent = "";
  try { window.localStorage.setItem("portfolio-language", next); } catch (_) { /* Optional. */ }
}

document.querySelectorAll("[data-lang]").forEach(button => {
  button.addEventListener("click", () => setLanguage(button.dataset.lang));
});

menu.addEventListener("click", () => {
  const expanded = menu.getAttribute("aria-expanded") === "true";
  menu.setAttribute("aria-expanded", String(!expanded));
  nav.classList.toggle("is-open", !expanded);
});

nav.querySelectorAll("a").forEach(link => {
  link.addEventListener("click", () => {
    nav.classList.remove("is-open");
    menu.setAttribute("aria-expanded", "false");
  });
});

document.getElementById("contact-form").addEventListener("submit", event => {
  event.preventDefault();
  const name = document.getElementById("contact-name").value.trim();
  const email = document.getElementById("contact-email").value.trim();
  const message = document.getElementById("contact-message").value.trim();
  const strings = content[language];
  status.classList.remove("success");
  if (!name || !email || !message) {
    status.textContent = strings.formEmpty;
    return;
  }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    status.textContent = strings.formEmail;
    return;
  }
  if (message.length > 2000) {
    status.textContent = strings.formLong;
    return;
  }
  const subject = encodeURIComponent(`Portfolio message from ${name}`);
  const body = encodeURIComponent(`From: ${name} <${email}>\n\n${message}`);
  status.textContent = strings.formReady;
  status.classList.add("success");
  window.location.href = `mailto:alibekermek254@gmail.com?subject=${subject}&body=${body}`;
});

setLanguage(readLanguage());
