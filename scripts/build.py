"""Build data/ from archive/: one row per version, and one row per product.
    python3 scripts/build.py        (standard library only)
"""
import csv, datetime, pathlib, statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATEGORY = {"server-app": "server software", "framework": "framework", "os": "operating system", "app": "application", "lang": "programming language",
            "database": "database", "service": "online service", "device": "device", "standard": "standard"}
day = datetime.date.fromisoformat
read = lambda f: list(csv.DictReader(open(ROOT / "archive" / f)))


def stop(msg):
    raise SystemExit("build: " + msg)


products = {p["product"]: p for p in read("products.csv")}
new = {p["category"] for p in products.values()} - set(CATEGORY)
if new:
    stop(f"new categories: {new}")
yes = {"true": "yes", "false": "no"}
rows, spans, odd = [], {}, 0
for r in read("releases.csv"):
    p, years = products[r["product"]], ""
    if r["eolFrom"]:
        n = (day(r["eolFrom"]) - day(r["releaseDate"])).days
        if n > 0:   # a handful end on or before their release date; the dates stay but the length is blank
            years = f"{n / 365.25:.1f}"
            spans.setdefault(r["product"], []).append(n / 365.25)
        else:
            odd += 1
    rows.append([p["label"], r["product"], CATEGORY[p["category"]], r["label"], r["name"], r["releaseDate"], r["eolFrom"], years, yes[r["isEol"]], yes[r["isLts"]],
                 r["eoasFrom"], r["eoesFrom"], r["discontinuedFrom"], r["latest"], r["latestDate"]])
rows.sort(key=lambda r: (r[1], r[5], r[4]))
if len({(r[1], r[4]) for r in rows}) != len(rows):
    stop("a version appears twice")
if odd > 20:
    stop(f"{odd} versions end before they start")
count = {}
for r in rows:
    c = count.setdefault(r[1], [0, 0])
    c[0] += 1
    c[1] += r[8] == "no"
summary = [[p["label"], k, CATEGORY[p["category"]], *count.get(k, [0, 0]), len(spans.get(k, [])), f"{statistics.median(spans[k]):.1f}" if k in spans else "",
            p["eol_means"], p["page"]] for k, p in sorted(products.items())]


def write(name, head, out):
    path = ROOT / "data" / name
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(out)
    print(f"{name}: {len(out)} rows, {path.stat().st_size:,} bytes")


write("versions.csv", ["product", "product_id", "category", "version", "version_id", "released", "support_ends", "years_of_support", "support_ended", "long_term_support",
                       "active_support_ends", "extended_support_ends", "discontinued", "latest_update", "latest_update_date"], rows)
write("products.csv", ["product", "product_id", "category", "versions", "versions_still_supported", "versions_with_both_dates", "typical_years_of_support", "what_support_means", "page"], summary)
