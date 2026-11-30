# Evgenii Panichev — engineering portfolio

Personal portfolio at https://microwavedev.github.io/.

A dependency-free static site: edit `index.html`, `styles.css`, and `script.js`. No build step, analytics, tracking, cookies, or external runtime dependencies.

The page leads with role and work arrangements, then a compact career timeline. Selected work groups two case studies under the current role, followed by GeeSome as a personal open-source project and a previous backend engagement. Preserve those distinctions when editing.

The stylesheet URL in `index.html` uses the first 12 characters of the CSS file's SHA-256 as its `v` query parameter. Update that value after changing `styles.css` so returning visitors receive the matching layout after publication.

## Local preview

Run `python3 -m http.server 8080` from this directory, then visit http://localhost:8080.

## Publishing

GitHub Pages publishes the `main` branch from `/` (repository root). A push to `main` updates the website.

## Assets

- `assets/social-preview.png`: 1200 × 630 social-sharing cover.
- `assets/Evgenii_Panichev_CV.pdf`: public, anonymized CV without a phone number.
- `scripts/build_assets.py`: reproducible asset generation; requires Python, Pillow and ReportLab. It uses macOS Arial by default; pass `--font-dir` for an alternative folder containing `Arial.ttf` and `Arial Bold.ttf`.

The dark blueprint theme uses self-hosted JetBrains Mono and Press Start 2P fonts, distributed under the SIL Open Font License (licenses in `assets/`).

The architecture illustrations are explanatory CSS compositions, not product screenshots. The case studies omit confidential company names and interfaces. Keep factual qualifiers when updating metrics: approximate E2E runtime reduction, estimated input-token savings, and weekly *connection-related* downtime.

## LinkedIn Featured link

- URL: https://microwavedev.github.io/
- Title: Evgenii Panichev — Full-Stack & AI Engineering
- Description: Selected engineering work: AI support, coding-agent workflows, and reliable backend systems. Explore the case studies and download my CV.

The page provides Open Graph metadata and a PNG cover for link previews.
