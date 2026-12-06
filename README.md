# Car inventory — static HTMX version

Design tokens and components from Figma, with **no backend**: every HTMX response is a plain HTML file in `partials/`. Works on GitHub Pages.

## Run it

```bash
cd car-inventory-static
python3 -m http.server 8000    # any static server works; opening index.html directly will not (browsers block fetch on file://)
```

## How it works

| Interaction            | Request                              | File                        |
| ---------------------- | ------------------------------------ | --------------------------- |
| Page load / "All" chip | `hx-get="partials/results-all.html"` | `partials/results-all.html` |
| Filter chip            | `hx-get="partials/results-low.html"` | one file per status         |
| Click a card           | `hx-get="partials/car-03.html"`      | one file per car            |

Each `results-*.html` also carries the filter chips (`hx-swap-oob`) so the pressed state stays in sync.

## Editing the data

The fragments in `partials/` are plain HTML files. To change a car, edit its `car-NN.html` and the cards in `results-*.html`.

## Limits of the static version

- Live text search and stock that changes by itself: both need a server that filters and returns HTML.

## Design source

Figma file: https://www.figma.com/design/FT2uFv4d5gCKPlHq12BafX — collection **Tokens**, pages **Components** and **Screens**.

One naming rule connects the layers:

| What | Figma | CSS | HTML |
|---|---|---|---|
| Variable | `color/accent` | `--color-accent` in `css/tokens.css` | used only as `var(--color-accent)` in `css/components.css` |
| Text style | `text/title` | `.text-title` | `class="text-title"` |
| Component | `car-card` | `.car-card` | `<article class="car-card">` |
| Variant property | `status = low` | `.stock-badge[data-status="low"]` | `data-status="low"` |

`components.css` has no raw colors, spacing, radii, shadows or timings, only `var(--…)`. `--motion-base` (300ms) matches `swap:300ms` in the `hx-swap` attributes so the fade-out finishes before the swap.
