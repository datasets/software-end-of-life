"""Print the figures quoted in README.md, the charts and the promotion pack.
    python3 scripts/facts.py
"""
import collections, csv, pathlib, statistics

D = pathlib.Path(__file__).resolve().parent.parent / "data"
V, P = (list(csv.DictReader(open(D / f))) for f in ("versions.csv", "products.csv"))
ends = collections.Counter(v["support_ends"][:4] for v in V if v["support_ends"])
print(len(V), "versions |", len(P), "products | still supported", sum(v["support_ended"] == "no" for v in V), "| no end date", sum(not v["support_ends"] for v in V))
print("support ends in", {y: ends[str(y)] for y in range(2023, 2029)}, "| products with one in 2027", len({v["product_id"] for v in V if v["support_ends"][:4] == "2027"}))
y27 = collections.Counter(v["category"] for v in V if v["support_ends"][:4] == "2027")
print("2027 by kind", dict(y27.most_common()), "| Samsung phones", sum(v["product_id"] == "samsung-mobile" and v["support_ends"][:4] == "2027" for v in V))
years = [float(v["years_of_support"]) for v in V if v["years_of_support"]]
import datetime
span = lambda v: (datetime.date.fromisoformat(v["support_ends"]) - datetime.date.fromisoformat(v["released"])).days
print("under 365 days", sum(0 < span(v) < 365 for v in V if v["support_ends"]), "| no end date and already ended", sum(not v["support_ends"] and v["support_ended"] == "yes" for v in V))
print("phones already out of support, median years", {k: round(statistics.median(span(v) / 365.25 for v in V if v["product_id"] == k and v["support_ended"] == "yes" and v["support_ends"]), 1) for k in ("iphone", "samsung-mobile", "pixel")})
print("versions with both dates", len(years), "| median", statistics.median(years), "| under one year", round(sum(y < 1 for y in years) / len(years), 3))
kind = collections.defaultdict(list)
for v in V:
    if v["years_of_support"]:
        kind[v["category"]].append(float(v["years_of_support"]))
print("median by kind", {k: (statistics.median(x), len(x)) for k, x in kind.items()})
for k in "rhel msexchange iphone postgresql python pixel samsung-mobile ruby php nodejs django kubernetes fedora chrome".split():
    p = next(p for p in P if p["product_id"] == k)
    print(k, p["typical_years_of_support"], "of", p["versions_with_both_dates"], "|", p["what_support_means"])
for k, i in (("windows-server", "2016"), ("samsung-mobile", "galaxy-s22"), ("ruby", "3.3"), ("tomcat", "9.0"), ("nodejs", "22"), ("ubuntu", "22.04"), ("pixel", "6a"), ("pixel", "7"), ("mssqlserver", "14.0"), ("windows", "11-25h2-w"), ("python", "3.11"), ("postgresql", "15"), ("php", "8.3")):
    v = next(v for v in V if (v["product_id"], v["version_id"]) == (k, i))
    print(k, v["version"], "released", v["released"], "ends", v["support_ends"], "extended", v["extended_support_ends"])
