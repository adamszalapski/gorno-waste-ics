"""Parser for data/<year>.txt (format described in the file header)."""
import datetime as dt, pathlib, re

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
FRACTIONS = {  # key -> SUMMARY used in the ICS (Polish on purpose: it is the waste type users see)
    "plastics_metals": "Tworzywa sztuczne i metale",
    "paper": "Papier",
    "glass": "Szkło",
    "mixed": "Odpady zmieszane",
    "bio": "Bioodpady",
    "bulky": "Odpady wielkogabarytowe",
}

def _dates(year, text):
    out = []
    for tok in text.split():
        d, m = tok.split(".")
        out.append(dt.date(year, int(m), int(d)))
    return sorted(out)

def _weekly(year, spec):
    out = {}
    for item in spec.split():
        key, wd = item.split("=")
        d = dt.date(year, 1, 1)
        d += dt.timedelta(days=(int(wd) - d.weekday()) % 7)
        out[key] = []
        while d.year == year:
            out[key].append(d)
            d += dt.timedelta(days=7)
    return out

def load():
    """Yield (year, {slug: {"title": str, fraction: [date, ...]}}) for every data file."""
    for f in sorted(DATA.glob("*.txt")):
        year = int(f.stem)
        groups, cur = {}, None
        for line in f.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if m := re.fullmatch(r"\[(.+)\]", line):
                cur = groups[m[1]] = {}
                continue
            key, _, val = line.partition(":")
            val = val.strip()
            if key == "title":
                cur["title"] = val
            elif key == "weekly":
                cur.update(_weekly(year, val))
            elif key in FRACTIONS:
                cur[key] = _dates(year, val)
            else:
                raise SystemExit(f"{f.name}: unknown key {key!r}")
        yield year, groups
