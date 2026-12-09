#!/usr/bin/env python3
"""Regenerate data/incidents.csv from data/incidents.json.

data/incidents.json is the source of truth (a list of row objects).
Usage: python3 scripts/build_csv.py [--check]
  --check  exit 1 if data/incidents.csv is out of date, write nothing.
"""
import csv, io, json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "data" / "incidents.json"
CSV_PATH = ROOT / "data" / "incidents.csv"
COLUMNS = ["id", "date", "outlet", "handle", "category", "phrase", "location",
           "killed", "injured", "quote", "quoteBy", "url", "body"]
REQUIRED = ["id", "outlet", "handle", "date", "category", "phrase", "url", "body"]
CATEGORIES = {"allahu-akbar", "free-palestine", "honor", "islamist", "antisemitic", "plot"}


def validate(rows):
    seen = set()
    for r in rows:
        for k in REQUIRED:
            if k not in r:
                raise SystemExit(f"{r.get('id')}: missing field {k}")
        if r["id"] in seen:
            raise SystemExit(f"duplicate id {r['id']}")
        seen.add(r["id"])
        if r["category"] not in CATEGORIES:
            raise SystemExit(f"{r['id']}: bad category {r['category']}")
        if not str(r["url"]).startswith("http"):
            raise SystemExit(f"{r['id']}: bad url")


def render(rows):
    buf = io.StringIO()
    w = csv.writer(buf, quoting=csv.QUOTE_NONNUMERIC, lineterminator="\n")
    out = [",".join(COLUMNS)]
    for r in rows:
        cells = []
        for c in COLUMNS:
            v = r.get(c)
            if v is None:
                cells.append("")
            else:
                cells.append('"' + str(v).replace('"', '""') + '"')
        out.append(",".join(cells))
    return "\n".join(out)


def main():
    rows = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    validate(rows)
    text = render(rows)
    if "--check" in sys.argv:
        sys.exit(0 if CSV_PATH.read_text(encoding="utf-8") == text else 1)
    CSV_PATH.write_text(text, encoding="utf-8")
    print(f"{len(rows)} rows -> {CSV_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
