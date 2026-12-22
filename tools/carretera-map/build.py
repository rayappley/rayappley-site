"""Carretera Austral route map -> _includes/carretera-route.svg and carretera-route-hu.svg

    python3 tools/carretera-map/build.py

data.py holds the coastline, lakes, border, our route and stops, already projected
to a 300 x 1068 frame (see the header of data.py for the sources).
Solid line: hitchhiking. Dashed: bus or paid ride. Dotted: ferry.
The look comes from the .route-* classes in assets/css/main.css
(.route-map--tall for this narrow, tall map).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import BORDER, BUS, FERRY, HITCH, LAKES, LAND, STOPS, TAXI, VH, VW

SITE = os.path.join(HERE, "..", "..", "_includes")

TEXT = {
    "en": {
        "file": "carretera-route.svg",
        "title": "Map of our route on the Carretera Austral in Chile, south to north: a paid ride from "
                 "Los Antiguos to Chile Chico, the ferry to Puerto Ibáñez, hitchhiking through Villa Cerro "
                 "Castillo, Coyhaique, Villa Mañihuales, Puyuhuapi and Queulat to Chaitén, then a local bus "
                 "to Caleta Gonzalo and a bus with three ferries via Hornopirén to Puerto Montt",
        "lake": "Lago General Carrera",
    },
    "hu": {
        "file": "carretera-route-hu.svg",
        "title": "A Carretera Austral-i útvonalunk térképe Chilében, délről északra: fizetős fuvar Los "
                 "Antiguosból Chile Chicóba, komp Puerto Ibáñezbe, stoppal Villa Cerro Castillón, Coyhaiquén, "
                 "Villa Mañihualesen, Puyuhuapin és Queulaton át Chaiténig, onnan helyi busz Caleta "
                 "Gonzalóig, majd busz három komppal Hornopirénen át Puerto Monttig",
        "lake": "Lago General Carrera",
    },
}

# (stop key, kind, label, x, y, anchor)
LABELS = [
    ("puertomontt", "camp", "Puerto Montt", 80, 30, "end"),
    ("hornopiren", "minor", "Hornopirén", 162, 137, "start"),
    ("gonzalo", "minor", "Caleta Gonzalo", 127, 254, "end"),
    ("chaiten", "camp", "Chaitén", 111, 325, "end"),
    ("puyuhuapi", "camp", "Puyuhuapi", 133, 597, "end"),
    ("queulat", "view", "Queulat", 154, 631, "start"),
    ("manihuales", "minor", "Villa Mañihuales", 192, 773, "end"),
    ("coyhaique", "camp", "Coyhaique", 203, 852, "end"),
    ("castillo", "minor", "Villa Cerro Castillo", 191, 961, "end"),
    ("ibanez", "camp", "Puerto Ibáñez", 222, 996, "end"),
    ("chilechico", "camp", "Chile Chico", 253, 1045, "end"),
    ("losantiguos", "minor", "Los Antiguos", 297, 1062, "end"),
]


def stop(key, kind, label, x, y, anchor):
    cx, cy = STOPS[key]
    r = 3.5 if kind == "minor" else 5
    cls = {"camp": "route-stop", "view": "route-stop route-pass", "minor": "route-stop route-minor"}[kind]
    return (f'<g class="{cls}"><circle cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<text x="{x}" y="{y}" text-anchor="{anchor}">{label}</text></g>')


def build(lang):
    t = TEXT[lang]
    tid = f"carretera-route-title-{lang}"
    cid = f"carretera-clip-{lang}"
    parts = [
        f'<svg class="route-map route-map--tall" viewBox="0 0 {VW} {VH}" role="img" aria-labelledby="{tid}">',
        f'<title id="{tid}">{t["title"]}</title>',
        f'<defs><clipPath id="{cid}"><rect width="{VW}" height="{VH}" rx="2"/></clipPath></defs>',
        f'<g clip-path="url(#{cid})">',
        f'<rect class="route-water" width="{VW}" height="{VH}"/>',
    ]
    parts += [f'<path class="route-land" d="{d}"/>' for d in LAND]
    parts += [f'<path class="route-water" d="{d}"/>' for d in LAKES]
    parts += [f'<path class="route-border" d="{d}"/>' for d in BORDER]
    # off-map stub: the night bus from El Chaltén reached Los Antiguos from the south-east
    sx, sy = STOPS["losantiguos"]
    parts.append(f'<path class="route-line route-bus" d="M{sx} {sy}L{VW + 4} {VH - 18}"/>')
    parts.append("</g>")
    parts += [
        f'<text class="route-water-label" x="150" y="1064" text-anchor="middle">{t["lake"]}</text>',
        '<text class="route-water-label route-country" x="286" y="560" text-anchor="middle" transform="rotate(90 286 560)">ARGENTINA</text>',
        '<text class="route-water-label route-country" x="150" y="905" text-anchor="middle">CHILE</text>',
    ]
    parts.append(f'<path class="route-line" d="{HITCH}"/>')
    parts.append(f'<path class="route-line route-bus" d="{TAXI}"/>')
    parts += [f'<path class="route-line route-bus" d="{d}"/>' for d in BUS]
    parts += [f'<path class="route-line route-boat" d="{d}"/>' for d in FERRY]
    parts += [stop(*lab) for lab in LABELS]
    parts.append("</svg>")
    out = "\n".join(parts) + "\n"
    with open(os.path.join(SITE, t["file"]), "w", encoding="utf-8") as fh:
        fh.write(out)
    return len(out)


if __name__ == "__main__":
    for lang in ("en", "hu"):
        print(lang, build(lang))
