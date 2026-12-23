"""Download every product and its versions from endoflife.date.
    python3 scripts/fetch.py        (standard library only)

Writes archive/releases.csv and archive/products.csv (the fields we use, as published) and archive/sources.json.
"""
import csv, datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
URL = "https://endoflife.date/api/v1/products/full"
FIELDS = ["name", "label", "releaseDate", "isLts", "isEol", "eolFrom", "eoasFrom", "eoesFrom", "discontinuedFrom", "isMaintained"]


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


raw = get(URL)
d = json.loads(raw)
if not d["schema_version"].startswith("1.") or len(d["result"]) != d["total"] or d["total"] < 450:
    raise SystemExit(f"fetch: version {d['schema_version']}, {len(d['result'])} of {d['total']} products")
cell = lambda v: "" if v is None else str(v).lower() if isinstance(v, bool) else v
ARCHIVE.mkdir(exist_ok=True)
with open(ARCHIVE / "products.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["product", "label", "category", "eol_means", "page"])
    w.writerows([p["name"], p["label"], p["category"], cell((p.get("labels") or {}).get("eol")), p["links"]["html"]] for p in sorted(d["result"], key=lambda p: p["name"]))
with open(ARCHIVE / "releases.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["product", *FIELDS, "latest", "latestDate"])
    for p in sorted(d["result"], key=lambda p: p["name"]):
        for x in p["releases"]:
            latest = x.get("latest") or {}
            w.writerow([p["name"], *(cell(x.get(k)) for k in FIELDS), cell(latest.get("name")), cell(latest.get("date"))])
(ARCHIVE / "sources.json").write_text(json.dumps({
    "url": URL, "generated_at": d["generated_at"], "retrieved": datetime.date.today().isoformat(),
    "sha256_of_download": hashlib.sha256(raw).hexdigest()}, indent=2) + "\n")
print(d["total"], "products,", sum(len(p["releases"]) for p in d["result"]), "versions, generated", d["generated_at"])
