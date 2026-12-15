"""Generate ics/<group>.ics (all years from data/*.txt) and wcs/gorno_pl.yaml."""
import collections, pathlib
from parse import FRACTIONS, load

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/{owner}/gorno-waste-ics/main/ics/{slug}.ics"

def esc(s):
    return s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")

def main():
    groups = collections.defaultdict(lambda: {"title": "", "events": []})
    for year, data in load():
        for slug, d in data.items():
            g = groups[slug]
            g["title"] = d["title"]
            for key, dates in d.items():
                if key == "title":
                    continue
                g["events"] += [(x, key, year) for x in dates]
    (ROOT / "ics").mkdir(exist_ok=True)
    for slug, g in groups.items():
        lines = [
            "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//gorno-waste-ics//PL",
            "CALSCALE:GREGORIAN", f"X-WR-CALNAME:{esc('Gmina Górno waste collection - ' + g['title'])}",
            "X-WR-TIMEZONE:Europe/Warsaw",
        ]
        for day, key, year in sorted(g["events"], key=lambda e: (e[0], e[1])):
            lines += [
                "BEGIN:VEVENT",
                f"UID:{day:%Y%m%d}-{key}-{slug}@gorno-waste-ics",
                f"DTSTAMP:{year}0101T000000Z",
                f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
                f"SUMMARY:{esc(FRACTIONS[key])}",
                "TRANSP:TRANSPARENT",
                "END:VEVENT",
            ]
        lines.append("END:VCALENDAR")
        (ROOT / "ics" / f"{slug}.ics").write_bytes(("\r\n".join(lines) + "\r\n").encode())
    table = "\n".join(f"      | {g['title']} | `{s}` |" for s, g in groups.items())
    print(f"{len(groups)} calendars written")
    print(table)

main()
