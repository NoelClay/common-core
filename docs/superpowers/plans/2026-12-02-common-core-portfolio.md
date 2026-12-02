# 42 Common Core Portfolio Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a public, recruiter-facing GitHub Pages portfolio for Namyoung Kim's 42 Gyeongsan Common Core projects, with verified scores, accurate project case studies, diagrams, and a concise README hub.

**Architecture:** Static HTML/CSS/JS site in `common-core/docs/`, deployed by GitHub Pages from `main` / `docs`. No build step. Shared visual language defined in one CSS file. Seven project pages plus a main index. Private source repos stay private; pages explain implementation and link only to GitHub.

**Tech Stack:** HTML5, CSS3 (custom properties, grid/flex), vanilla JS (mobile nav, reveal, year), inline SVG diagrams, Python-generated PNG preview, GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-12-02-common-core-portfolio-design.md`

## Global Constraints

- All project source repositories remain private. Never link a private repo URL.
- Scores/dates come from `docs/superpowers/specs/data/intra-2026-12-02.json`.
- FdF is excluded. so_long is included.
- so_long is described as **32×32 XPM + direct per-tile rendering**; do not claim 64×64 or double buffering.
- ft_printf is **specifier-only** (`%c %s %p %d %i %u %x %X %%`); do not claim flags/width/precision.
- No phone number, personal email, or intra profile URL in public HTML.
- Korean-first copy; project names and technical terms stay in English.
- No fabricated test results. Use only measured values: push_swap 100 avg 564.12 (525–635), 500 avg 5,101.65 (4,814–5,363), checker OK; pipex 12/14 automatic matches with 2 harness-race cases.
- All pages must work without JavaScript and be keyboard accessible.
- Page titles/descriptions unique; canonical URLs under `https://noelclay.github.io/common-core/`.

## Review Focus

- A recruiter opens `/` on a phone: hero, proof strip, and first card must be readable without horizontal scroll.
- A technical interviewer opens `so_long.html`: must not see 64×64 or framebuffer claims that contradict HEAD.
- A technical interviewer opens `ft_printf.html`: must not see flag/width/precision claims.
- A visitor clicks every project card and nav link: no 404 except intentional `404.html`.
- A privacy reviewer greps HTML for `@`, `010`, `+82`, `intra.42.fr`: only GitHub/`mailto`-free contact remains.
- A recruiter with no 42 knowledge reads the About 42 section: Moulinette/peer evaluation/score 125 must be explained in plain language.

---

### Task 1: Site scaffold and design system

**Files:**
- Create: `docs/assets/css/style.css`
- Create: `docs/assets/js/main.js`
- Create: `docs/index.html` (skeleton with header/footer)
- Create: `docs/_config.yml`

**Interfaces:**
- Produces: CSS tokens `--ink`, `--muted`, `--paper`, `--surface`, `--line`, `--accent`, `--gold`, `--success`; classes `.site-header`, `.site-footer`, `.container`, `.section`, `.eyebrow`, `.btn`, `.card`, `.tag`, `.score`, `.project-grid`, `.timeline`, `.terminal`.
- Produces: JS `initNav()`, `initReveal()`, `initYear()` invoked on `DOMContentLoaded`.

- [ ] **Step 1:** Create directories and the CSS design system (reset, tokens, typography, header, footer, buttons, cards, grids, responsive breakpoints, reduced motion, print).
- [ ] **Step 2:** Create `main.js` with mobile nav toggle (`aria-expanded`), IntersectionObserver reveal that leaves content visible when JS is off, and footer year.
- [ ] **Step 3:** Create `index.html` skeleton with skip link, header nav, `<main>`, footer, meta/OG tags, and Pretendard/JetBrains Mono CDN links with system fallbacks.
- [ ] **Step 4:** Verify with `python3 -m http.server` and browser screenshot at 1280px and 390px.
- [ ] **Step 5:** Commit scaffold.

### Task 2: Main page content

**Files:**
- Modify: `docs/index.html`
- Modify: `docs/assets/css/style.css`

**Content:**
- Hero: name, Korean positioning, English one-liner, 42 Gyeongsan / Milestone 2 complete, CTAs.
- Proof strip: 7 projects, 3 milestones, 2×125, Exam Rank 02 100.
- Selected work: push_swap (benchmark), so_long (preview), pipex (pipeline).
- Milestone timeline: libft; gnl/ft_printf/born2beroot; Exam Rank 02; push_swap/pipex/so_long; Milestone 3 planned.
- Skills, How I work, About 42, Contact.

- [ ] **Step 1:** Add semantic sections and real copy.
- [ ] **Step 2:** Add JSON-LD `Person` and canonical/OG meta.
- [ ] **Step 3:** Verify all scores/dates against JSON capture.
- [ ] **Step 4:** Commit main page.

### Task 3: Visual assets

**Files:**
- Create: `tools/render_so_long_preview.py`
- Create: `docs/assets/img/so-long-preview.png`
- Create: `docs/assets/img/push-swap-benchmark.svg`
- Create: `docs/assets/img/pipex-pipeline.svg`
- Create: `docs/assets/img/gnl-memory.svg`
- Create: `docs/assets/img/ft-printf-flow.svg`
- Create: `docs/assets/img/libft-map.svg`
- Create: `docs/assets/img/born2beroot-architecture.svg`
- Create: `docs/assets/img/og-image.png` (or SVG fallback)

- [ ] **Step 1:** Write a Python XPM parser/renderer for the actual `so_long/maps/simple.ber` + `so_long/textures/*.xpm` (32×32), scale 2× or 3× with nearest neighbor, output PNG. Label as static preview.
- [ ] **Step 2:** Generate push_swap benchmark SVG from measured values (bar chart with 100/500 avg and min/max annotations).
- [ ] **Step 3:** Hand-write the remaining SVG diagrams with accessible `<title>`/`<desc>` and CSS-friendly colors.
- [ ] **Step 4:** Create OG image (1200×630) with name, title, and score line; verify text renders (no missing Korean glyphs).
- [ ] **Step 5:** Verify every image path and alt text.
- [ ] **Step 6:** Commit assets.

### Task 4: Milestone 0–1 project pages

**Files:**
- Create: `docs/projects/libft.html`
- Create: `docs/projects/ft_printf.html`
- Create: `docs/projects/get_next_line.html`
- Create: `docs/projects/born2beroot.html`

**Page template:** breadcrumb, meta chips, 30-second summary, context, built list, 3 engineering decisions, verification, lessons, private-source note, prev/next.

- [ ] **Step 1:** Write libft page (43 functions, memmove overlap, split/list allocation cleanup, Makefile).
- [ ] **Step 2:** Write ft_printf page (specifier dispatch only; width/precision as next improvement).
- [ ] **Step 3:** Write get_next_line page (single-fd mandatory, static remainder, doubling, free+NULL).
- [ ] **Step 4:** Write born2beroot page (Debian 12, LVM, SSH, UFW, sudo, monitoring, bonus LEMP; no secrets).
- [ ] **Step 5:** Verify facts against local READMEs/code.
- [ ] **Step 6:** Commit four pages.

### Task 5: Milestone 2 project pages

**Files:**
- Create: `docs/projects/push_swap.html`
- Create: `docs/projects/pipex.html`
- Create: `docs/projects/so_long.html`

- [ ] **Step 1:** Write push_swap page (deque, Turk, cost, rr/rrr, checker, measured benchmark).
- [ ] **Step 2:** Write pipex page (fork/dup2/execve, FD lifecycle, deadlock, F_OK vs X_OK, exit codes, 12/14 harness note).
- [ ] **Step 3:** Write so_long page (32×32 direct rendering, BFS, XPM validation, hooks, teardown; 64×64 only as earlier experiment).
- [ ] **Step 4:** Verify no false claims via `grep -nE '64×64|double|더블|framebuffer|flag|precision'`.
- [ ] **Step 5:** Commit three pages.

### Task 6: Housekeeping, SEO, and README hub

**Files:**
- Create: `docs/404.html`
- Create: `docs/robots.txt`
- Create: `docs/sitemap.xml`
- Modify: `README.md`
- Delete: outdated milestone table content (replace).

- [ ] **Step 1:** Create 404, robots, sitemap with all 8 URLs.
- [ ] **Step 2:** Rewrite README as a concise hub: intro, site link, verified project table, private-source note, Piscine link.
- [ ] **Step 3:** Ensure README has no private repo links and no FdF completion claim.
- [ ] **Step 4:** Commit housekeeping.

### Task 7: Verification

- [ ] **Step 1:** Start local server and open every page; check console errors and broken images.
- [ ] **Step 2:** Link check: `grep -o 'href="[^"]*"' docs/**/*.html` and confirm local targets exist.
- [ ] **Step 3:** Privacy grep: `grep -RniE '010|\\+82|@student|intra\\.42\\.fr|@42gyeongsan' docs/` returns no personal data.
- [ ] **Step 4:** Responsive screenshots at 390px, 768px, 1280px.
- [ ] **Step 5:** Lighthouse accessibility/SEO/best-practices ≥95 (or record actual scores and fix failures).
- [ ] **Step 6:** Keyboard tab test: skip link, nav, cards, footer.
- [ ] **Step 7:** Verify score/date table against JSON capture.

### Task 8: Deploy and verify GitHub Pages

- [ ] **Step 1:** Enable Pages from `main` / `docs` via `gh api`.
- [ ] **Step 2:** Wait for build, open `https://noelclay.github.io/common-core/`.
- [ ] **Step 3:** Verify 200, CSS/JS/images load, project pages open.
- [ ] **Step 4:** Push final commit.
- [ ] **Step 5:** Report live URL and verification results.
