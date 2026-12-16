/* WOLFREALM — shared interactions */
(function () {
  "use strict";

  const $ = (sel, ctx) => (ctx || document).querySelector(sel);
  const $$ = (sel, ctx) => Array.from((ctx || document).querySelectorAll(sel));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- nav ---------- */
  const nav = $(".nav");
  if (nav) {
    const onScroll = () => nav.classList.toggle("is-scrolled", window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- mobile menu ---------- */
  const menu = $(".mobile-menu");
  const menuToggle = $(".nav-toggle");
  if (menu && menuToggle) {
    const setMenu = (open) => {
      menu.classList.toggle("is-open", open);
      menuToggle.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
    };
    menuToggle.addEventListener("click", () => setMenu(!menu.classList.contains("is-open")));
    $$("a", menu).forEach((a) => a.addEventListener("click", () => setMenu(false)));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") setMenu(false);
    });
  }

  /* ---------- reveal on scroll ---------- */
  const revealEls = $$("[data-reveal]");
  if (revealEls.length) {
    if (reduceMotion || !("IntersectionObserver" in window)) {
      revealEls.forEach((el) => el.classList.add("is-visible"));
    } else {
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              io.unobserve(entry.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
      );
      revealEls.forEach((el, i) => {
        if (el.dataset.delay) el.style.setProperty("--delay", el.dataset.delay + "ms");
        else if (i % 4) el.style.setProperty("--delay", (i % 4) * 60 + "ms");
        io.observe(el);
      });
    }
  }

  /* ---------- custom cursor ---------- */
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (finePointer && !reduceMotion) {
    const dot = document.createElement("div");
    const ring = document.createElement("div");
    dot.className = "cursor-dot";
    ring.className = "cursor-ring";
    dot.setAttribute("aria-hidden", "true");
    ring.setAttribute("aria-hidden", "true");
    document.body.append(dot, ring);
    document.body.classList.add("has-cursor");

    let mx = -100, my = -100, rx = -100, ry = -100;
    let raf = null;

    const render = () => {
      rx += (mx - rx) * 0.16;
      ry += (my - ry) * 0.16;
      dot.style.translate = `${mx}px ${my}px`;
      ring.style.translate = `${rx}px ${ry}px`;
      raf = requestAnimationFrame(render);
    };
    window.addEventListener(
      "mousemove",
      (e) => {
        mx = e.clientX;
        my = e.clientY;
        if (!raf) raf = requestAnimationFrame(render);
      },
      { passive: true }
    );

    const hoverSel = "a, button, .shard, .chapter-row, .king, .char-card, [data-cursor]";
    document.addEventListener("mouseover", (e) => {
      if (e.target.closest(hoverSel)) document.body.classList.add("cursor-hover");
    });
    document.addEventListener("mouseout", (e) => {
      if (e.target.closest(hoverSel)) document.body.classList.remove("cursor-hover");
    });
    document.addEventListener("mouseleave", () => {
      dot.style.opacity = "0";
      ring.style.opacity = "0";
    });
    document.addEventListener("mouseenter", () => {
      dot.style.opacity = "";
      ring.style.opacity = "";
    });
  }

  /* ---------- hidden thirteenth realm ---------- */
  const realmBtn = $("[data-reveal-realm]");
  if (realmBtn) {
    realmBtn.addEventListener("click", () => {
      const realm = $("#aetherion");
      if (!realm) return;
      realm.classList.add("is-open");
      realmBtn.closest(".king--hidden")?.remove();
      realm.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
    });
  }

  /* ---------- enigma board ---------- */
  const board = $("[data-enigma]");
  if (board) {
    const shards = $$(".shard", board);
    const wordEl = $(".enigma-word", board);
    const msgEl = $(".enigma-message", board);
    const statusEl = $("[data-enigma-status]", board) || $(".enigma-hint", board);
    const revealBtn = $("[data-enigma-reveal]", board);
    const resetBtn = $("[data-enigma-reset]", board);
    const TARGET = "CONSCIÊNCIA";
    let timers = [];

    const sync = () => {
      const open = shards.filter((s) => s.classList.contains("is-open"));
      const word = open.map((s) => s.dataset.letter || "").join("");
      if (wordEl) {
        wordEl.textContent = word || "• • • • • • • • •";
        wordEl.classList.toggle("is-solved", word === TARGET);
      }
      if (statusEl) {
        statusEl.textContent =
          word === TARGET
            ? "A palavra está completa. Mas a palavra nunca foi o fim."
            : `Letras despertas: ${open.length} de ${shards.length}.`;
      }
      if (msgEl && word === TARGET) msgEl.classList.add("is-open");
    };

    const clearTimers = () => {
      timers.forEach(clearTimeout);
      timers = [];
    };

    shards.forEach((shard, i) => {
      shard.setAttribute("aria-pressed", "false");
      shard.addEventListener("click", () => {
        const open = shard.classList.toggle("is-open");
        shard.setAttribute("aria-pressed", String(open));
        sync();
      });
      shard.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          shard.click();
        }
      });
    });

    if (revealBtn) {
      revealBtn.addEventListener("click", () => {
        clearTimers();
        const closed = shards.filter((s) => !s.classList.contains("is-open"));
        if (!closed.length) {
          sync();
          return;
        }
        closed.forEach((s, i) => {
          const t = setTimeout(() => {
            s.classList.add("is-open");
            s.setAttribute("aria-pressed", "true");
            sync();
          }, i * 110);
          timers.push(t);
        });
      });
    }

    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        clearTimers();
        shards.forEach((s) => {
          s.classList.remove("is-open");
          s.setAttribute("aria-pressed", "false");
        });
        if (msgEl) msgEl.classList.remove("is-open");
        sync();
      });
    }

    sync();
  }

  /* ---------- reader ---------- */
  const reader = $(".reader-layout");
  if (reader) {
    const progress = $(".reader-progress");
    const chapters = $$(".chapter", reader);
    const tocLinks = $$(".toc a");
    const backTop = $(".back-top");
    const sidebar = $(".reader-sidebar");
    const sidebarToggle = $(".reader-toggle");

    const onScroll = () => {
      const doc = document.documentElement;
      const max = doc.scrollHeight - window.innerHeight;
      const pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
      if (progress) progress.style.width = pct.toFixed(2) + "%";
      if (backTop) backTop.classList.toggle("is-visible", window.scrollY > 900);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);

    if (backTop) {
      backTop.addEventListener("click", () =>
        window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" })
      );
    }

    if (sidebar && sidebarToggle) {
      const setSidebar = (open) => {
        sidebar.classList.toggle("is-open", open);
        sidebarToggle.setAttribute("aria-expanded", String(open));
        document.body.style.overflow = open ? "hidden" : "";
      };
      sidebarToggle.addEventListener("click", () => setSidebar(!sidebar.classList.contains("is-open")));
      tocLinks.forEach((a) => a.addEventListener("click", () => setSidebar(false)));
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") setSidebar(false);
      });

      const resumeLink = $(".resume-link");
      let savedChapter = "";
      try {
        savedChapter = localStorage.getItem("wolfrealm:last-chapter") || "";
      } catch (_) {}
      if (resumeLink && savedChapter && document.getElementById(savedChapter)) {
        resumeLink.href = "#" + savedChapter;
        resumeLink.hidden = false;
        resumeLink.addEventListener("click", () => setSidebar(false));
      }
    }

    /* active TOC + saved position */
    if ("IntersectionObserver" in window && chapters.length) {
      const byId = new Map(tocLinks.map((a) => [a.getAttribute("href").slice(1), a]));
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            tocLinks.forEach((a) => a.classList.remove("is-active"));
            const link = byId.get(entry.target.id);
            if (link) {
              link.classList.add("is-active");
              link.setAttribute("aria-current", "true");
            }
          });
        },
        { rootMargin: "-20% 0px -70% 0px", threshold: 0 }
      );
      chapters.forEach((c) => io.observe(c));

      const save = () => {
        const current = chapters.reduce((acc, c) => {
          const top = c.getBoundingClientRect().top;
          return top < 140 ? c.id : acc;
        }, chapters[0].id);
        try {
          localStorage.setItem("wolfrealm:last-chapter", current);
        } catch (_) {}
      };
      let saveTimer = null;
      window.addEventListener(
        "scroll",
        () => {
          clearTimeout(saveTimer);
          saveTimer = setTimeout(save, 500);
        },
        { passive: true }
      );
    }

    /* font size */
    const sizeKey = "wolfrealm:reader-size";
    const sizes = ["", "lg", "xl"];
    const stored = (() => {
      try {
        return localStorage.getItem(sizeKey) || "";
      } catch (_) {
        return "";
      }
    })();
    if (sizes.includes(stored)) reader.dataset.font = stored;
    const fontBtns = $$("[data-font-size]");
    fontBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const dir = btn.dataset.fontSize === "up" ? 1 : -1;
        const current = reader.dataset.font || "";
        let idx = sizes.indexOf(current);
        idx = Math.min(sizes.length - 1, Math.max(0, idx + dir));
        reader.dataset.font = sizes[idx];
        try {
          localStorage.setItem(sizeKey, sizes[idx]);
        } catch (_) {}
        fontBtns.forEach((b) => b.setAttribute("aria-pressed", "false"));
        btn.setAttribute("aria-pressed", "true");
      });
    });
  }

  /* ---------- prefetch de links internos ---------- */
  const prefetched = {};
  const prefetch = (href) => {
    if (!href || prefetched[href]) return;
    if (!/^(\.{0,2}\/|\/)/.test(href) || href.indexOf("#") === 0) return;
    prefetched[href] = true;
    const link = document.createElement("link");
    link.rel = "prefetch";
    link.href = href;
    document.head.appendChild(link);
  };
  document.addEventListener(
    "mouseover",
    (e) => {
      const a = e.target.closest ? e.target.closest("a[href]") : null;
      if (a) prefetch(a.getAttribute("href"));
    },
    { passive: true }
  );

  /* ---------- current year ---------- */
  $$("[data-year]").forEach((el) => (el.textContent = String(new Date().getFullYear())));
})();
