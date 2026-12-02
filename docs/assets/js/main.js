/* 42 Common Core Portfolio — interactions */
(() => {
  "use strict";

  document.documentElement.classList.remove("no-js");
  document.documentElement.classList.add("js");

  const onReady = (fn) => {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn, { once: true });
    } else {
      fn();
    }
  };

  const initNav = () => {
    const toggle = document.querySelector(".nav-toggle");
    const header = document.querySelector(".header-inner");
    const nav = document.querySelector(".nav");
    if (!toggle || !header || !nav) return;

    const setOpen = (open) => {
      header.classList.toggle("is-open", open);
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "메뉴 닫기" : "메뉴 열기");
    };

    toggle.addEventListener("click", () => {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => setOpen(false));
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") setOpen(false);
    });

    window.addEventListener("resize", () => {
      if (window.innerWidth > 760) setOpen(false);
    });
  };

  const initReveal = () => {
    const items = [...document.querySelectorAll("[data-reveal]")];
    if (!items.length) return;

    const pendingClass = "is-reveal-pending";
    const reveal = (item) => {
      item.classList.remove(pendingClass);
      item.classList.add("is-visible");
    };
    const revealAll = () => items.forEach(reveal);

    // Anchor navigation can jump past the observer's first callback. Reveal
    // the target section immediately so #about / #contact never stay blank.
    if (window.location.hash) revealAll();
    window.addEventListener("hashchange", revealAll);
    window.setTimeout(revealAll, 1500);

    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced || !("IntersectionObserver" in window)) {
      revealAll();
      return;
    }

    const viewport = window.innerHeight || document.documentElement.clientHeight;
    items.forEach((item) => {
      // Only hide elements that start below the fold. If main.js fails before
      // this point, nothing is hidden and the page remains fully readable.
      if (item.getBoundingClientRect().top >= viewport * 0.92) {
        item.classList.add(pendingClass);
      }
    });

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          reveal(entry.target);
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );

    items.forEach((item) => {
      if (item.classList.contains(pendingClass)) observer.observe(item);
    });
  };

  const initYear = () => {
    const year = String(new Date().getFullYear());
    document.querySelectorAll("[data-year]").forEach((el) => {
      el.textContent = year;
    });
  };

  const initHashScroll = () => {
    if (!window.location.hash) return;
    const target = document.querySelector(window.location.hash);
    if (!target) return;

    const align = () => target.scrollIntoView({ block: "start" });
    window.addEventListener("load", () => window.setTimeout(align, 80), { once: true });
    window.setTimeout(align, 600);
  };

  const initToc = () => {
    const links = [...document.querySelectorAll(".toc a[href^='#']")];
    if (!links.length) return;

    const targets = links
      .map((link) => document.querySelector(link.getAttribute("href")))
      .filter(Boolean);

    if (!("IntersectionObserver" in window)) return;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          links.forEach((link) => {
            const active = link.getAttribute("href") === `#${entry.target.id}`;
            link.toggleAttribute("aria-current", active);
            if (active) link.setAttribute("aria-current", "true");
            else link.removeAttribute("aria-current");
          });
        });
      },
      { rootMargin: "-20% 0px -70% 0px" }
    );

    targets.forEach((target) => observer.observe(target));
  };

  onReady(() => {
    initNav();
    initReveal();
    initHashScroll();
    initYear();
    initToc();
  });
})();
