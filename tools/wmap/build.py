"""W Trek route map -> _includes/w-trek-route.svg and w-trek-route-hu.svg

    python3 tools/wmap/build.py

data.py holds the route, stops and lakes, already traced from OpenStreetMap
(shortest path on the trail network between our stops, simplified with
Douglas-Peucker, clipped to the frame) and projected to a 640x480 frame.
Labels, positions and texts are set below; the map's look comes from the
.route-* classes in assets/css/main.css.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import LAKES, ROUTE, STOPS

VW, VH = 640, 480
SITE = os.path.join(HERE, "..", "..", "_includes")

TEXT = {
    "en": {
        "file": "w-trek-route.svg",
        "title": "Map of our W Trek route in Torres del Paine, east to west, about 77 km: Central, "
                 "Base de las Torres, Francés, Italiano, Mirador Británico, Paine Grande, Grey, "
                 "and the catamaran from Paine Grande to Pudeto",
        "boat": "catamaran",
    },
    "hu": {
        "file": "w-trek-route-hu.svg",
        "title": "A W Trek útvonalunk térképe Torres del Painében, keletről nyugatra, kb. 77 km: "
                 "Central, Base de las Torres, Francés, Italiano, Mirador Británico, Paine Grande, "
                 "Grey, és a katamarán Paine Grandéről Pudetóig",
        "boat": "katamarán",
    },
}


def stop(key, kind, label, km, x, y, anchor):
    cx, cy = STOPS[key]
    r = 4 if kind == "minor" else 6
    cls = {"camp": "route-stop", "view": "route-stop route-pass", "minor": "route-stop route-minor"}[kind]
    span = f'<tspan class="route-km" x="{x}" dy="1.15em">{km}</tspan>' if km else ""
    return (f'<g class="{cls}"><circle cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<text x="{x}" y="{y}" text-anchor="{anchor}">{label}{span}</text></g>')


def build(lang):
    t = TEXT[lang]
    tid = f"wtrek-route-title-{lang}"
    parts = [
        f'<svg class="route-map" viewBox="0 0 {VW} {VH}" role="img" aria-labelledby="{tid}">',
        f'<title id="{tid}">{t["title"]}</title>',
        f'<defs><clipPath id="wtrek-clip-{lang}"><rect width="{VW}" height="{VH}" rx="2"/></clipPath></defs>',
        f'<g clip-path="url(#wtrek-clip-{lang})">',
    ]
    for d in LAKES.values():
        parts.append(f'<path class="route-water" d="{d}"/>')
    parts.append("</g>")
    parts += [
        '<text class="route-water-label" x="66" y="300" text-anchor="middle">Lago Grey</text>',
        '<text class="route-water-label" x="458" y="296" text-anchor="middle">Lago Nordenskjöld</text>',
        '<text class="route-water-label" x="318" y="461" text-anchor="middle">Lago Pehoé</text>',
    ]
    for key in ("torres", "main", "brit", "grey"):
        parts.append(f'<path class="route-line" d="{ROUTE[key]}"/>')
    parts.append(f'<path class="route-line route-boat" d="{ROUTE["ferry"]}"/>')
    parts += [
        stop("italiano", "minor", "Italiano", None, 279, 262, "end"),
        stop("pudeto", "minor", "Pudeto", t["boat"], 388, 362, "start"),
        stop("base", "view", "Base de las Torres", None, 433, 48, "end"),
        stop("brit", "view", "Mirador Británico", None, 281, 156, "start"),
        stop("central", "camp", "Central", None, 592, 84, "middle"),
        stop("frances", "camp", "Francés", None, 322, 298, "middle"),
        stop("pg", "camp", "Paine Grande", None, 186, 416, "end"),
        stop("grey", "camp", "Grey", None, 72, 214, "start"),
    ]
    parts.append("</svg>")
    out = "\n".join(parts) + "\n"
    with open(os.path.join(SITE, t["file"]), "w", encoding="utf-8") as fh:
        fh.write(out)
    return len(out)


if __name__ == "__main__":
    for lang in ("en", "hu"):
        print(lang, build(lang))
