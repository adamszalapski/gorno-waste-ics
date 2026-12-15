"""Sanity check of data/*.txt: weekday per fraction, spacing, duplicates, counts."""
import collections, datetime as dt, sys
from parse import load
DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()
for year, groups in load():
    for slug, d in groups.items():
        print(f"== {year} {d['title']}")
        for k, dates in d.items():
            if k in ("title",) or not dates: continue
            wd = collections.Counter(DAYS[x.weekday()] for x in dates)
            gaps = collections.Counter((b - a).days for a, b in zip(dates, dates[1:]))
            dup = [x for x in dates if dates.count(x) > 1]
            print(f"  {k:10} n={len(dates):2} weekdays={dict(wd)} gaps={sorted(gaps)} {'DUP '+str(dup) if dup else ''}")
