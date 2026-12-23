# Evgenii Panichev — engineering portfolio

Personal portfolio at https://microwavedev.io/.

A dependency-free static site: edit `index.html`, `styles.css`, and `script.js`. No build step, analytics, tracking, cookies, or external runtime dependencies.

The page leads with role and work arrangements, then selected work and a compact career timeline. Each selected-work case has its own card and a result or public-evidence callout. Selected work includes transaction and workflow recovery spanning 29 user-flow scenarios, verification and AI support under the current role, followed by a personal-project carousel with GeeSome and Wave Generator. Previous-engagement metrics and engineering details live in their corresponding career cards. Preserve those distinctions when editing.

Personal projects use manual navigation: named project buttons, previous/next arrows, keyboard arrows while a navigation control is focused, and horizontal touch gestures. There is no autoplay. Without JavaScript, and when printing, both project cards remain visible. Project hashes (`#geesome`, `#wave-generator`) select the corresponding card. Both screenshots open in the existing image dialog.

The stylesheet and script URLs in `index.html` use the first 12 characters of each file's SHA-256 as the `v` query parameter. Update the matching value after changing a linked file.

Scroll reveals use IntersectionObserver as progressive enhancement. Initial visible content stays readable, each later block reveals once, and reduced-motion preferences, keyboard focus and printing preserve access to the content.

## Local preview

Run `python3 -m http.server 8080` from this directory, then visit http://localhost:8080.

## Publishing

GitHub Pages publishes the `main` branch from `/` (repository root). A push to `main` updates the website.

For the GeeSome build, publish the static files and the `assets/` directory with
`index.html` at the bundle root. The `posts` slot is filled on publication.
Send `assets/theme.css` followed by `assets/geesome-blog.css` as the
`options.stylesCss` value so the generated blog and articles share the
portfolio palette and local fonts. The post section stays hidden on the
standalone portfolio until the slot is filled.

## Assets

- `assets/Evgenii_Panichev_Selected_AI_Projects.pdf`: one-page overview with the current employer anonymized. Regenerate with `python3 scripts/build_projects.py` (ReportLab and Arial), then update its cache hash in the Selected work link.
- `assets/logo.svg`: optimized, fully vector MicrowaveDev logo, also used as the favicon. Embedded high-resolution PNG textures were removed; eye shading uses a native SVG gradient. Paths use two-decimal precision.
- `assets/logo-preview.png`: transparent PNG rendering for the generated social cover.
- `assets/social-preview.png`: 1200 × 630 social-sharing cover.
- `assets/Evgenii_Panichev_CV.pdf`: public, anonymized CV without a phone number.
- `assets/wave-generator.webp` and `assets/wave-generator-full.webp`: 1280 × 659 preview and 1920 × 988 full-size Generation Studio screenshot, sourced from the creator's LinkedIn project media.
- `scripts/build_assets.py`: reproducible asset generation; requires Python, Pillow and ReportLab. It uses macOS Arial by default; pass `--font-dir` for an alternative folder containing `Arial.ttf` and `Arial Bold.ttf`.

The graphite and muted lavender theme uses self-hosted JetBrains Mono and Press Start 2P fonts, distributed under the SIL Open Font License (licenses in `assets/`).

The GeeSome Blog & Publishing screenshot was supplied by the project creator. The WebP preview is 1280 × 998; the image opens in a native modal dialog with Escape, close-button and backdrop dismissal. A full-size link remains available, and browsers without JavaScript/dialog support follow the original image link. Highlighted results keep their measurement scope visible: contract-details latency in controlled browser benchmarks, runtime for one Playwright suite, and weekly connection-related downtime for an automation node. The case studies omit confidential company names and interfaces. Keep factual qualifiers when updating metrics: approximate E2E runtime reduction, estimated input-token savings, and weekly *connection-related* downtime.

To refresh only the sharing cover, run `python3 scripts/build_assets.py --cover-only`. This preserves the downloadable CV.

## LinkedIn Featured link

- URL: https://microwavedev.io/
- Title: Evgenii Panichev — Full-Stack & AI Engineering
- Description: Selected engineering work: AI support, coding-agent workflows, and reliable backend systems. Explore the case studies and download my CV.

The page provides Open Graph metadata and a PNG cover for link previews.

The 29-scenario recovery scope comprises 18 purchase/setup, 8 contract-editing, and 3 related scenarios mapped across requirements and unit/browser tests; it is not a claim that 29 independent E2E tests passed. RAG source-text preservation refers to a 46-file corpus, distinct from later 55-document chunking measurements.

## Content revision - 3 December 2026

Selected-work copy now names Claude Code/Codex development workflows and source-grounded LLM-as-a-judge support review. Evaluation details distinguish live models with simulated users from production customer monitoring. Requirements/test metrics describe changes made by coding agents. The separately generated public CV carries the same updates, retains anonymized project names and omits the phone number. Regenerate it with `python3 scripts/build_assets.py`, check both pages and refresh all three PDF cache hashes in `index.html`.
