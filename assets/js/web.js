const WA = "https://wa.me/qr/6GUMD3YS7WLMJ1";
const pages = [
["index.html", "Home"], ["about.html", "About"], ["skills.html", "Skills"],
["journey.html", "Journey"], ["experience.html", "Experience"], ["contact.html", "Contact"]
];
const current = location.pathname.split("/").pop() || "index.html";
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
const finePointer = matchMedia("(pointer: fine)").matches;

/* ---------- Tema (gelap / terang) ---------- */
const root = document.documentElement;
let theme = localStorage.getItem("theme") ||
(matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
root.dataset.theme = theme;

/* ---------- Navbar & Footer ---------- */
const header = `
<header class="navbar" id="navbar">
<div class="container nav-content">
    <a href="index.html" class="logo">PRA<span>SATYA.</span></a>
    <nav id="navMenu" aria-label="Menu utama">
    ${pages.map(([h, t]) => `<a href="${h}" class="${h === current ? "active" : ""}">${t}</a>`).join("")}
    </nav>
    <div class="nav-actions">
    <button class="theme-toggle" id="themeToggle" aria-label="Ganti tema"></button>
    <a href="${WA}" class="nav-button" target="_blank" rel="noopener">Let's Talk <i class="fas fa-arrow-right"></i></a>
    <button class="menu-toggle" id="menuToggle" aria-label="Buka menu" aria-expanded="false">
        <i class="fas fa-bars"></i>
    </button>
    </div>
</div>
</header>`;

const footer = `
<footer>
<div class="container footer-content">
    <a href="index.html" class="logo">PRA<span>SATYA.</span></a>
    <p>© ${new Date().getFullYear()} Alfin Prasatya Ramadani. All Rights Reserved.</p>
    <div class="footer-social">
    <a href="https://www.linkedin.com/in/alfin-prasatya-99b771431/" target="_blank" rel="noopener" aria-label="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
    <a href="https://github.com/FynTech07" target="_blank" rel="noopener" aria-label="GitHub"><i class="fab fa-github"></i></a>
    <a href="https://www.instagram.com/a.prsatya/" target="_blank" rel="noopener" aria-label="Instagram"><i class="fab fa-instagram"></i></a>
    </div>
</div>
</footer>`;

document.getElementById("site-header").innerHTML = header;
document.getElementById("site-footer").innerHTML = footer;

/* ---------- Elemen tambahan (progress, glow, tombol atas) ---------- */
document.body.insertAdjacentHTML("beforeend", `
<div class="progress" id="progress"></div>
<div class="cursor-glow" id="cursorGlow"></div>
<button class="to-top" id="toTop" aria-label="Kembali ke atas"><i class="fas fa-arrow-up"></i></button>
`);

/* ---------- Toggle tema ---------- */
const themeBtn = document.getElementById("themeToggle");
const paintThemeIcon = () => {
themeBtn.innerHTML = `<i class="fas ${root.dataset.theme === "dark" ? "fa-sun" : "fa-moon"}"></i>`;
};
paintThemeIcon();
themeBtn.addEventListener("click", () => {
root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
localStorage.setItem("theme", root.dataset.theme);
paintThemeIcon();
});

/* ---------- Menu mobile ---------- */
const toggle = document.getElementById("menuToggle");
const menu = document.getElementById("navMenu");
const setMenu = open => {
menu.classList.toggle("open", open);
toggle.setAttribute("aria-expanded", open);
toggle.innerHTML = `<i class="fas ${open ? "fa-xmark" : "fa-bars"}"></i>`;
};
toggle.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
menu.querySelectorAll("a").forEach(a => a.addEventListener("click", () => setMenu(false)));

/* ---------- Scroll: navbar, progress bar, tombol atas ---------- */
const navbar = document.getElementById("navbar");
const progress = document.getElementById("progress");
const toTop = document.getElementById("toTop");
const onScroll = () => {
const y = window.scrollY;
const max = document.documentElement.scrollHeight - innerHeight;
navbar.classList.toggle("scrolled", y > 10);
  progress.style.width = (max > 0 ? (y / max) * 100 : 0) + "%";
toTop.classList.toggle("show", y > 400);
};
addEventListener("scroll", onScroll, { passive: true });
onScroll();
toTop.addEventListener("click", () => scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" }));

/* ---------- Glow mengikuti kursor ---------- */
if (finePointer && !reduceMotion) {
const glow = document.getElementById("cursorGlow");
addEventListener("mousemove", e => {
    glow.style.opacity = 1;
    glow.style.left = e.clientX + "px";
    glow.style.top = e.clientY + "px";
}, { passive: true });
document.addEventListener("mouseleave", () => (glow.style.opacity = 0));
}

/* ---------- Efek mengetik di hero ---------- */
const roleEl = document.querySelector(".hero h2");
if (roleEl && !reduceMotion) {
const roles = roleEl.textContent.split("|").map(s => s.trim()).filter(Boolean);
roleEl.innerHTML = '<span class="typed"></span>';
const out = roleEl.firstChild;
let r = 0, c = 0, del = false;
const tick = () => {
    const word = roles[r];
    c += del ? -1 : 1;
    out.textContent = word.slice(0, c);
    let wait = del ? 45 : 95;
    if (!del && c === word.length) { del = true; wait = 1400; }
    else if (del && c === 0) { del = false; r = (r + 1) % roles.length; wait = 350; }
    setTimeout(tick, wait);
};
tick();
}

/* ---------- Foto profil fallback ---------- */
const photo = document.querySelector(".hero-image img");
if (photo) {
const fail = () => photo.parentElement.classList.add("no-photo");
photo.addEventListener("error", fail);
if (photo.complete && photo.naturalWidth === 0) fail();
}

/* ---------- Animasi muncul bertahap ---------- */
const revealEls = document.querySelectorAll(".reveal");
revealEls.forEach(el => {
const siblings = [...el.parentElement.children].filter(n => n.classList.contains("reveal"));
  el.style.transitionDelay = siblings.indexOf(el) * 90 + "ms";
});
const io = new IntersectionObserver(entries => {
entries.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target;
    el.classList.add("show");
    io.unobserve(el);
    // lepas class reveal agar efek tilt/hover tidak bentrok dengan transition
    setTimeout(() => {
    el.classList.remove("reveal", "show");
    el.style.transitionDelay = "";
    }, 1000);
});
}, { threshold: 0.12 });
revealEls.forEach(el => io.observe(el));

/* ---------- Kartu interaktif: sorotan cahaya + tilt 3D ---------- */
if (finePointer) {
document.querySelectorAll(".skill-card, .research-card, .detail-item, .timeline-item").forEach(card => {
    const tilt = !card.classList.contains("timeline-item") && !reduceMotion;
    card.addEventListener("mousemove", e => {
    const b = card.getBoundingClientRect();
    const x = e.clientX - b.left, y = e.clientY - b.top;
    card.style.setProperty("--mx", x + "px");
    card.style.setProperty("--my", y + "px");
    if (tilt) {
        const rx = ((y / b.height) - 0.5) * -8;
        const ry = ((x / b.width) - 0.5) * 8;
        card.style.transform = `perspective(700px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-6px)`;
    }
    });
    card.addEventListener("mouseleave", () => (card.style.transform = ""));
});
}