# Responsive Design Tokens & Mobile-First CSS Architecture

This repository implements a mobile-first responsive dashboard styled with CSS custom properties (`:root` design tokens), CSS Grid, Flexbox, glassmorphism surfaces, and light/dark theme variables.

## Repository Contents

```text
responsive-design-tokens-dashboard/
├── README.md
├── index.html                                     # Interactive responsive demo with Light/Dark theme toggle
├── style.css                                      # Design tokens (:root), breakpoints (320/768/1024/1440px), glassmorphism
├── docs/
│   └── screenshots/
│       ├── 01-mobile-320px-demo.png               # Mobile viewport proof (1-column, zero horizontal overflow)
│       ├── 02-tablet-768px-demo.png               # Tablet viewport proof (2-column grid)
│       └── 03-desktop-1440px-dark-theme.png       # Desktop 1440px + Dark Theme proof
└── test/
    └── test_responsive_css.py                     # Automated check for tokens, breakpoints, and overflow rules
```

## Key Features Implemented

- **Design Token System (`style.css`):** Centralized `:root` variables for brand/semantic colors, fluid typography (`clamp()`), spacing scale (`--space-1` to `--space-8`), border radii (`--radius-sm` to `--radius-full`), soft shadows, and `backdrop-filter: blur(12px)` glassmorphism.
- **Mobile-First Breakpoints:**
  - `320px` (Default): Single-column stacked layout with wrapped horizontal nav pills and `overflow-x: hidden` / `minmax(0, 1fr)` safeguards so zero horizontal scrollbars appear.
  - `768px`: Transitions to a 2-column CSS Grid and horizontal hero banner.
  - `1024px`: Introduces a persistent vertical sidebar navigation rail alongside a 3-column metric grid.
  - `1440px`: Expands to a 4-column desktop grid inside a balanced `1360px` container.
- **Light & Dark Themes:** Uses `[data-theme="dark"]` token overrides for instant theme switching without duplicating layout rules.

## Run Locally

```bash
python -m http.server 3000
# Open http://127.0.0.1:3000 and test 320px, 768px, 1024px, and 1440px in DevTools Device Toolbar
```
