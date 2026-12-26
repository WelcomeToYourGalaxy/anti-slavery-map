#!/usr/bin/env python3
"""build_story.py -- write engine/story_data.json, the story played on the map.

    python3 story-src/build_story.py        (then: python3 engine/inline.py && python3 bundle.py)

The text is in story_text.py. This script adds the three country maps the slides use, checks
every reference, and writes one JSON file. engine/inline.py folds that file, engine/story.js
and engine/story.css into index.html.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import story_text as T

ISO = {  # names as the sources write them
    "Albania": "ALB", "Bahrain": "BHR", "Belarus": "BLR", "Benin": "BEN", "Bosnia and Herzegovina": "BIH", "Bulgaria": "BGR",
    "Burkina Faso": "BFA", "Burundi": "BDI", "Cambodia": "KHM", "Central African Republic": "CAF", "Chad": "TCD", "Croatia": "HRV",
    "Cuba": "CUB", "Cyprus": "CYP", "Côte d'Ivoire": "CIV", "Democratic Republic of the Congo": "COD", "Djibouti": "DJI",
    "El Salvador": "SLV", "Equatorial Guinea": "GNQ", "Eritrea": "ERI", "Estonia": "EST", "Eswatini": "SWZ", "Gabon": "GAB",
    "Gambia": "GMB", "Guinea": "GIN", "Guinea-Bissau": "GNB", "Guyana": "GUY", "Haiti": "HTI", "Hong Kong": "HKG", "Jamaica": "JAM",
    "Kosovo": "XKX", "Kuwait": "KWT", "Kyrgyzstan": "KGZ", "Lao PDR": "LAO", "Latvia": "LVA", "Lesotho": "LSO", "Liberia": "LBR",
    "Lithuania": "LTU", "Malawi": "MWI", "Mauritania": "MRT", "Mauritius": "MUS", "Moldova": "MDA", "Niger": "NER",
    "North Korea": "PRK", "North Macedonia": "MKD", "Oman": "OMN", "Paraguay": "PRY", "Qatar": "QAT", "Republic of the Congo": "COG",
    "Sierra Leone": "SLE", "Singapore": "SGP", "Slovakia": "SVK", "Slovenia": "SVN", "Somalia": "SOM", "South Sudan": "SSD",
    "Tajikistan": "TJK", "Timor-Leste": "TLS", "Togo": "TGO", "Trinidad and Tobago": "TTO", "Turkmenistan": "TKM",
    "United Arab Emirates": "ARE", "Uruguay": "URY",
}

# Walk Free, Global Slavery Index 2023, Importing Risk, Table 1 (billions of US dollars)
IMPORTS = {"ARG": 1.6, "AUS": 17.4, "BRA": 5.6, "CAN": 20.0, "CHN": 17.2, "FRA": 11.8, "DEU": 44.0, "IND": 23.6, "IDN": 5.2,
           "ITA": 10.9, "JPN": 53.1, "MEX": 9.2, "RUS": 15.2, "SAU": 7.4, "ZAF": 4.8, "KOR": 20.2, "TUR": 5.3, "GBR": 26.1, "USA": 169.6}

# Parties to the Protocol of 2014 to the Forced Labour Convention: the 64 in the Netherlands Treaty Database,
# plus Italy (ILO, 9 June 2026) and Nepal (ILO, 7 August 2026).
P029 = ("ATG ARG AUS AUT BGD BEL BIH BRA CAN CHL COM CRI CIV CYP CZE DNK DJI EST FIN FRA DEU GRC ISL IRL ISR JAM KGZ LVA LSO LTU "
        "LUX MDG MWI MYS MLI MLT MRT MEX MOZ NAM NLD NZL NER NOR PAK PAN PER POL PRT RUS SAU SLE ESP LKA SDN SUR SWE CHE TJK THA "
        "ARE GBR UZB ZWE ITA NPL").split()


def prevalence():
    rows = json.load(open(os.path.join(ROOT, "prevalence.json"), encoding="utf-8"))["projects"]
    v, tip = {}, {}
    for x in rows:
        iso = x.get("iso") or ISO.get(x["country_name"])
        assert iso, "no ISO code for " + x["country_name"]
        m = re.search(r"([\d.]+) people per 1,000", x["desc"]); n = re.match(r"([\d,]+)", x["name"])
        assert m and n, x["name"]
        v[iso] = [float(m.group(1)), 2021]
        tip[iso] = "About " + n.group(1) + " people (estimate)"
    return v, tip


def build():
    pv, ptip = prevalence()
    series = {
        "prev": {"label": "People in modern slavery in every 1,000 (Walk Free estimate for 2021)", "fmt": "d1", "breaks": [3, 6, 12],
                 "srcname": "Walk Free, Global Slavery Index 2023", "src": "https://www.walkfree.org/global-slavery-index/",
                 "v": pv, "tip": ptip, "none": "No estimate published"},
        "imp": {"label": "At-risk goods imported each year, in billions of US dollars (G20 countries)", "fmt": "d1", "breaks": [10, 25, 100],
                "srcname": "Walk Free, Global Slavery Index 2023, Importing Risk", "src": "https://www.walkfree.org/global-slavery-index/findings/importing-risk/",
                "v": {k: [x, 2021] for k, x in IMPORTS.items()}, "none": "Not in the G20 table"},
        "p029": {"label": "Has ratified the ILO's Protocol of 2014 on forced labour", "cat": True, "cats": ["", "Has ratified"],
                 "srcname": "Netherlands Treaty Database and ILO announcements to August 2026", "src": "https://treatydatabase.overheid.nl/en/Treaty/Details/013145_p",
                 "v": {k: [1, 2026] for k in P029}, "none": "Has not ratified"},
    }
    assert len(set(P029)) == 66, len(set(P029))

    keys = {p["k"] for p in T.PLAYERS}
    assert len(keys) == len(T.PLAYERS), "duplicate organisation key"
    types = {t[0] for t in T.TYPES}
    for p in T.PLAYERS:
        assert p["t"] in types, p["k"]
        p["flows"] = []
    pby = {p["k"]: p for p in T.PLAYERS}
    top = [p["k"] for p in T.PLAYERS if p["top"]]

    ids = set(); slides = 0
    for f in T.FLOWS:
        assert f["id"] not in ids, f["id"]; ids.add(f["id"])
        assert 0 <= f["part"] < len(T.PARTS)
        for s in f["steps"]:
            slides += 1
            for k in ("add", "pins", "arcs", "pl"): s.setdefault(k, [])
            s.setdefault("data", None); s.setdefault("lay", None)
            if s.pop("top", False): s["pl"] = list(top)
            if s["add"] == "CBP":   # countries with a producer under a US customs order, from this map's own records
                s["add"] = sorted({x["iso"] for x in json.load(open(os.path.join(ROOT, "projects.json"), encoding="utf-8"))["projects"] if x.get("source") == "cbp" and x.get("iso")})
                assert s["add"], "no customs records"; print("customs orders:", len(s["add"]), "countries", " ".join(s["add"]))
            assert s["data"] is None or s["data"] in series, s["cap"]
            for k in s["pl"]:
                assert k in keys, (s["cap"], k)
                if f["id"] not in pby[k]["flows"]: pby[k]["flows"].append(f["id"])
            for iso in s["add"]: assert re.fullmatch(r"[A-Z]{3}", iso), (s["cap"], iso)
            for a in s["arcs"]:  # no line may cross the Pacific and split the map in two
                assert abs(a[0][0] - a[1][0]) < 180, (s["cap"], a)
            assert s["src"] and s["m"] and s["t"] and s["cap"], s.get("cap")
            assert len(s["ll"]) == 2 and -180 <= s["ll"][0] <= 180
        f["nsteps"] = len(f["steps"])

    # Figures counted from this map's own records. In the text they are written [[key]]; the build turns each into
    # [[key|value today]], and the player counts them again from the records the page has loaded (window.__pjSrc.stats()).
    pts = json.load(open(os.path.join(ROOT, "points.json"), encoding="utf-8"))["projects"]
    ipis = [x for x in pts if x.get("source") == "ipis"]
    n_exact = (len(pts) + len(json.load(open(os.path.join(ROOT, "bulk.json"), encoding="utf-8"))["projects"])
               + len(json.load(open(os.path.join(ROOT, "sites.json"), encoding="utf-8"))["projects"]))
    n_child = sum(1 for x in ipis if x.get("status") == "Child labour observed")
    live = {"ipis": len(ipis), "ipis_child": n_child, "ipis_child_pct": round(100 * n_child / len(ipis)),
            "ipis_forced": sum(1 for x in ipis if x.get("status") == "Forced labour observed"), "exact_round": int(round(n_exact, -2))}
    print("live counts:", live)
    def fill(t):
        def one(m):
            assert m.group(1) in live, m.group(1)
            return "[[%s|%s]]" % (m.group(1), format(live[m.group(1)], ","))
        return re.sub(r"\[\[(\w+)\]\]", one, t)
    for f in T.FLOWS:
        for k in ("sum", "kick", "rec"): f[k] = fill(f[k])
        for st in f["steps"]:
            for k in ("t", "m", "cap"): st[k] = fill(st[k])

    gloss = dict(T.GLOSS)
    for k in list(gloss):  # so a term at the start of a sentence is found too
        cap = k[0].upper() + k[1:]
        if cap != k and cap not in gloss: gloss[cap] = gloss[k]

    counts = {"parts": len(T.PARTS), "chapters": len(T.FLOWS), "slides": slides, "players": len(T.PLAYERS), "top": len(top),
              "maps": len(series)}
    n_b = sum(1 for p in T.PLAYERS if p["lev"] == "b")
    n_c = sum(1 for p in T.PLAYERS if p["lev"] == "c" and p["k"].startswith("gov"))
    n_pu = sum(1 for p in T.PLAYERS if p["lev"] in ("p", "u"))
    assert n_b + n_c + 1 + n_pu == len(T.PLAYERS), "placement levels do not add up"
    assert n_pu == 0, "an organisation is back at a city centre point: say so in ABOUT"
    about = T.ABOUT.format(n_prev=len(pv), n_imp=len(IMPORTS), n_p029=len(P029), n_b=n_b, n_c=n_c, **counts)
    out = {"title": T.TITLE, "lede": T.LEDE, "parts": T.PARTS, "flows": T.FLOWS, "types": T.TYPES, "players": T.PLAYERS,
           "gloss": gloss, "series": series, "about": about, "counts": counts}
    dst = os.path.join(ROOT, "engine", "story_data.json")
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    words = sum(len(re.sub(r"<[^>]+>", " ", s["t"]).split()) for f in T.FLOWS for s in f["steps"]) + sum(len(re.sub(r"<[^>]+>", " ", f["sum"]).split()) for f in T.FLOWS)
    print("story_data.json", round(os.path.getsize(dst) / 1024), "KB", counts, "words", words)


if __name__ == "__main__":
    build()
