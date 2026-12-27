# Lemche.NET Ansible — Branding Kit

Complete visual identity, logo and favicon assets, design tokens, and integration snippets for the **[LemcheNET-Ansible](https://github.com/LemcheNET-Ansible)** GitHub organization and **[ansible.lemche.net](https://ansible.lemche.net)** documentation site.

---

## 1. Directory Structure

```text
branding-kit/
├── README.md                                    # Package overview & quick-start guide
├── BRAND-GUIDELINES.pdf                         # Typeset 2-page visual brand manual
├── logos/
│   ├── png/
│   │   ├── github-org-avatar-512.png            # 512x512 GitHub Organization profile avatar
│   │   ├── icon-terminal-chevron-1024.png       # 1024x1024 trimmed standalone icon (transparent)
│   │   ├── icon-terminal-chevron-2048-padded.png# 2048x2048 padded master icon (transparent)
│   │   ├── logo-stacked-light.png               # Primary stacked lockup for light canvases (transparent)
│   │   ├── logo-stacked-dark-transparent.png    # Reversed stacked lockup (#FCFCFC text, transparent)
│   │   ├── logo-stacked-dark-surface.jpg        # Reversed stacked lockup on solid #343131 surface
│   │   ├── logo-horizontal-light.png            # Horizontal header lockup for light canvases (transparent)
│   │   └── logo-horizontal-dark-transparent.png # Reversed horizontal lockup for dark headers/READMEs (transparent)
│   └── svg/
│       ├── icon-terminal-chevron.svg            # Scalable vector standalone badge
│       ├── logo-stacked-light.svg               # Scalable vector stacked lockup (light mode)
│       ├── logo-stacked-dark.svg                # Scalable vector stacked lockup (dark mode)
│       ├── logo-horizontal-light.svg            # Scalable vector horizontal lockup (light mode)
│       └── logo-horizontal-dark.svg             # Scalable vector horizontal lockup (dark mode)
├── favicons/
│   ├── favicon.svg                              # Primary vector favicon for ansible.lemche.net
│   ├── favicon.ico                              # Multi-size ICO fallback (16x16, 32x32, 48x48)
│   ├── favicon-16x16.png                        # Browser tab icon (16x16)
│   ├── favicon-32x32.png                        # Browser tab icon (32x32)
│   ├── favicon-64x64.png                        # High-DPI shortcut icon (64x64)
│   ├── apple-touch-icon-180x180.png             # iOS/Safari home screen icon
│   ├── icon-192x192.png                         # Web manifest icon (192x192)
│   ├── icon-512x512.png                         # Web manifest icon (512x512)
│   └── site.webmanifest                         # Web app manifest configured with brand colors
├── tokens/
│   ├── design-tokens.json                       # W3C-format JSON color & typography tokens
│   ├── palette.css                              # CSS custom properties (:root + dark mode)
│   └── palette.scss                             # SCSS variables & color map
├── integrations/
│   ├── github/
│   │   └── README-header-snippet.md             # Adaptive <picture> dark/light header for GitHub READMEs
│   └── sphinx-gh-pages/
│       ├── conf-branding-snippet.py             # Sphinx conf.py settings for ansible.lemche.net
│       └── lemchenet-ansible.css                # Stylesheet of ansible.lemche.net
└── tools/
    ├── build.py                                 # Draws the logos and renders the PNG and JPEG files
    ├── build-guidelines                         # Renders BRAND-GUIDELINES.pdf
    └── guidelines.html                          # Source of BRAND-GUIDELINES.pdf
```

---

## 2. Color Palette

| Role | Name | Hex | RGB | Primary Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Primary** | Lemche Royal Blue | `#2546C7` | `37, 70, 199` | Outer terminal badge frame, primary links, left half of split underline |
| **Secondary** | Docs Teal | `#5BBDBF` | `91, 189, 191` | Prompt chevron, Sphinx sidebar dividers/captions, right half of split underline |
| **Accent** | Circuit Amber Gold | `#FFC13B` | `255, 193, 59` | Baseline terminal cursor square (echoing parent Lemche.NET node lineage) |
| **Neutral** | Dark Charcoal | `#343131` | `52, 49, 49` | Inner terminal badge panel, Sphinx sidebar surface, primary text on light canvases |
| **Background** | Off-White Canvas | `#FCFCFC` | `252, 252, 252` | Documentation reading canvas, top-left badge dot, reversed text on dark surfaces |

---

## 3. Typography

- **Heading (`Roboto Slab`, Bold 700):** Used for the `Lemche.NET` wordmark and documentation page/section headings.
- **Body (`Lato`, Regular 400 / Bold 700):** Used for technical documentation prose, UI navigation, and tables.
- **Accent / Code (`Roboto Mono`, Regular 400):** Used for the tracked-out `ANSIBLE` sub-label, repository and collection slugs (such as `ansible-filters-ldif`), semantic version tags, CLI commands, and YAML snippets.

---

## 4. Where it is used

| Place | What to do |
| :--- | :--- |
| Organization picture | Upload `logos/png/github-org-avatar-512.png` under *Organization settings → General* |
| READMEs, and the organization's page | Paste `integrations/github/README-header-snippet.md`. Link to the logo, do not copy it |
| `ansible.lemche.net` | Has copies of `favicons/favicon.svg` and `integrations/sphinx-gh-pages/lemchenet-ansible.css`, because the site loads nothing from other hosts. Change both places |

**Do not rename or move the files in `logos/svg/`.** READMEs and released collections link to them.

---

## 5. Changing the kit

The badge is drawn in `logos/svg/icon-terminal-chevron.svg`. `tools/build.py` draws the four logos with text from it, and renders the PNG and JPEG files. The smaller favicons and `favicon.ico` are not generated.

The letters are outlines, so the logos need no font. `ANSIBLE` is drawn in Noto Sans Mono, the fallback for Roboto Mono; give the script Roboto Mono to use that instead.

`BRAND-GUIDELINES.pdf` is rendered from `tools/guidelines.html` by `tools/build-guidelines`, which says what it needs. When you change a logo, a colour or a rule here, change it there and render it again.
