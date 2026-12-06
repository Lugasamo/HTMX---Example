#!/usr/bin/env python3
"""Generates the static HTML fragments in partials/ from cars.json.
Run it after editing cars.json:  python3 build.py
Same markup as the dynamic version (../car-inventory/server.py), minus live search and stock polling."""
import json, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
CARS = json.load(open(os.path.join(ROOT, "cars.json")))
STATUSES = [("all", "All"), ("available", "Available"), ("low", "Low stock"), ("sold-out", "Sold out")]
LABELS = {"available": "Available", "low": "Low stock", "sold-out": "Sold out"}
e = html.escape

def status_of(car):
    return "sold-out" if car["stock"] <= 0 else "low" if car["stock"] <= 3 else "available"

def badge(car):
    s = status_of(car)
    label = LABELS[s]
    return f'<span class="stock-badge text-caption" data-status="{s}">{e(label)}</span>'

def photo(car):
    return f'<img src="{car["photo"]}" alt="{e(car["name"])}, side view" loading="lazy" onerror="this.remove()">'

def card(car):
    return f'''<article class="car-card" hx-get="partials/car-{car["id"]:02d}.html" hx-target="#detail" hx-swap="innerHTML" tabindex="0">
  <div class="car-card__photo">{photo(car)}</div>
  <div class="car-card__content">
    <div class="car-card__title-block">
      <h3 class="car-card__title text-title">{e(car["name"])}</h3>
      <p class="car-card__details text-caption">{car["year"]} · {e(car["fuel"])} · {e(car["economy"])}</p>
    </div>
    <div class="car-card__price-row">
      <span class="text-label-strong">${car["price"]:,}</span>
      {badge(car)}
    </div>
  </div>
</article>'''

def chips(active):
    out = ['<div class="chips" id="chips" hx-swap-oob="true">']
    for key, label in STATUSES:
        out.append(f'<button class="filter-chip text-body" aria-pressed="{str(key == active).lower()}" '
                   f'hx-get="partials/results-{key}.html" hx-target="#results" hx-swap="innerHTML swap:300ms">{label}</button>')
    out.append("</div>")
    return "".join(out)

def detail(car):
    return f'''<section class="detail-panel">
  <div class="detail-panel__photo">{photo(car)}</div>
  <div class="detail-panel__content">
    <div class="detail-panel__header">
      <h2 class="text-section-title">{e(car["name"])}</h2>
      {badge(car)}
    </div>
    <p class="detail-panel__specs text-body">Version: {e(car["version"])}
Color: {e(car["color"])}
{e(car["range"])}</p>
    <button class="button text-label-strong" {"disabled" if car["stock"] <= 0 else ""}>Request test drive</button>
  </div>
</section>'''

def write(name, content):
    open(os.path.join(ROOT, "partials", name), "w").write(content)

for key, _ in STATUSES:
    found = [c for c in CARS if key == "all" or status_of(c) == key]
    write(f"results-{key}.html", "".join(card(c) for c in found) or '<p class="empty text-body">No cars in this filter.</p>')
    # append the chips (hx-swap-oob) so aria-pressed always matches the active filter
    open(os.path.join(ROOT, "partials", f"results-{key}.html"), "a").write(chips(key))
for c in CARS:
    write(f"car-{c['id']:02d}.html", detail(c))
print(f"Wrote {len(STATUSES)} lists and {len(CARS)} detail fragments to partials/")
