# Personal landing page — design

## Intent
A personal landing page for Mahmut Gemici (Data Scientist at Intel) that reads as
semiconductor + software + ML. Centrepiece: ML-based defect classification in SEM images.

## Goals
- Dark, fast, single static page with a "die shot" / circuit aesthetic.
- Sections: hero (animated circuit-trace background, tagline), featured project
  (SEM defect detection case study with animated wafer map), skills as a chip block
  diagram ("cores"), latest videos & posts, about (incl. 3D printing), contact footer.
- Respects `prefers-reduced-motion`; responsive; no build step.

## Non-goals / anti-goals
- No Intel logo, wordmark or brand colours (must not read as an official Intel page).
- No confidential project details; describe work generically.
- No framework, no backend.

## Approaches
1. **Single static HTML/CSS/JS file served by GitHub Pages (picked)** — zero build,
   free hosting, easy to edit.
2. Next.js/Astro site — more structure, but a build pipeline is overkill for one page.
3. Template theme (Jekyll) — fast but looks templated, against the "distinctive" goal.
Picked 1 in conversation (user approved the proposed design).

## Decided
- File: `docs/index.html` (GitHub Pages can serve `/docs` from this repo).
- Videos/posts: static list copied from the README for now (builder's call; can be
  automated later).

## Left to the builder
Exact palette (non-Intel), typography, animation details.
