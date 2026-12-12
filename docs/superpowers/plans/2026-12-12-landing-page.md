# Landing Page Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A single static personal landing page with semiconductor/ML vibes.
**Architecture:** One self-contained `docs/index.html` (inline CSS + JS, canvas for circuit traces), served by GitHub Pages from `/docs`.
**Tech Stack:** HTML, CSS, vanilla JS, Google Fonts. Verified with Playwright.
**Spec:** docs/superpowers/specs/2026-12-12-landing-page-design.md

## Global Constraints
- No Intel logo, wordmark, or Intel blue; text mention "Data Scientist @ Intel" only.
- No confidential project details.
- `prefers-reduced-motion: reduce` disables animations.
- No build step, no framework.

## Review Focus
- Mobile width (390px): no horizontal overflow.
- Reduced motion: canvas draws a static frame, wafer map not animated.
- No JS console errors on load.
- All external links open correct URLs (LinkedIn, YouTube, Twitter, Medium, email).
- Page readable with JS disabled (content is static HTML).

---

### Task 1: Build page
**Files:** Create `docs/index.html`
- [ ] Sections: nav, hero (canvas `#traces`), `#work` (wafer map `#wafer`, 12x12 grid), `#cores` (chip block diagram), `#feed` (videos + posts from README), `#about`, footer contact.
- [ ] Commit.

### Task 2: Verify
**Files:** Create scratch `check.js` (not committed)
- [ ] Playwright: load at 1440 and 390 widths; assert no console errors; assert `document.documentElement.scrollWidth <= innerWidth`; screenshot both; screenshot with reducedMotion.
- [ ] Fix any failures; commit; push.
