# gorno-waste-ics

ICS calendars with the municipal waste collection schedule of **Gmina Górno** (Świętokrzyskie, Poland).

The municipality publishes the schedule only as a PDF on <https://www.gorno.pl>
(section "Gospodarka odpadami komunalnymi"), with no calendar feed or API. The dates are therefore
transcribed by hand into `data/<year>.txt` and turned into one ICS file per collection area.
The feeds work with the [Waste Collection Schedule](https://github.com/mampfes/hacs_waste_collection_schedule)
Home Assistant integration (`gorno_pl` source, or the generic `ics` source) and with any calendar app that can subscribe to an ICS URL.

## Files

| Area | File |
|---|---|
| Cedzyna | `ics/cedzyna.ics` |
| Radlin | `ics/radlin.ics` |
| Leszczyny, Górno Osiedle | `ics/leszczyny-gorno-osiedle.ics` |
| Górno, Górno Parcele | `ics/gorno-gorno-parcele.ics` |
| Bęczków, Podmąchocice | `ics/beczkow-podmachocice.ics` |
| Krajno I, Krajno II, Krajno Parcele | `ics/krajno.ics` |
| Skorzeszyce, Krajno Zagórze | `ics/skorzeszyce-krajno-zagorze.ics` |
| Wola Jachowa, Górno Zawada | `ics/wola-jachowa-gorno-zawada.ics` |
| Cedzyna 44A, 44B, 44C | `ics/cedzyna-44.ics` |

Waste types (`SUMMARY`, kept in Polish as the municipality names them): Tworzywa sztuczne i metale
(plastics and metals), Papier (paper), Szkło (glass), Odpady zmieszane (mixed), Bioodpady (bio),
Odpady wielkogabarytowe (bulky waste, electronics, ash; two dates a year).
Every file contains all published years, so the URLs stay stable.

**Do not rename the files or the waste types:** the `gorno_pl` source of Waste Collection Schedule
and existing calendar subscriptions depend on them.

## Home Assistant (Waste Collection Schedule)

In the UI: add the *Waste Collection Schedule* integration, choose Poland, then *Gmina Górno*, and pick
your village from the list. In YAML:

```yaml
waste_collection_schedule:
  sources:
    - name: gorno_pl
      args:
        village: Górno Parcele
```

Versions without the `gorno_pl` source (3.0.0 and older) use the generic `ics` source with the URL of
the file for your area. This keeps working in newer versions too:

```yaml
waste_collection_schedule:
  sources:
    - name: ics
      args:
        url: https://raw.githubusercontent.com/adamszalapski/gorno-waste-ics/main/ics/gorno-gorno-parcele.ics
```

## Adding a year

1. Add `data/<year>.txt` (the format is described in the header of `data/2027.txt`).
2. `python3 tools/check.py` prints weekday and spacing per fraction; compare any outliers with the PDF.
3. `python3 tools/build.py` regenerates `ics/*.ics`.

## Disclaimer

This is an unofficial transcription. If it differs from the schedule on gorno.pl, the municipality's
schedule is authoritative. Corrections are welcome as issues or pull requests against `data/`.
