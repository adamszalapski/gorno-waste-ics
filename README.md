# gorno-waste-ics

Kalendarze ICS z harmonogramem odbioru odpadów komunalnych w **Gminie Górno** (woj. świętokrzyskie),
przepisane z PDF-a publikowanego na <https://www.gorno.pl> (Gospodarka odpadami komunalnymi).
Gmina nie udostępnia danych w formie kalendarza ani API, więc pliki powstają z ręcznie
przepisanych dat (`data/<rok>.txt`).

Calendar (ICS) feeds for the municipal waste collection schedule of Gmina Górno, Poland,
transcribed from the PDF published by the municipality. Used by the
[Waste Collection Schedule](https://github.com/mampfes/hacs_waste_collection_schedule)
Home Assistant integration (generic `ics` source), but any calendar app can subscribe.

## Pliki / Files

| Rejon | Plik |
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

Frakcje (`SUMMARY`): Tworzywa sztuczne i metale, Papier, Szkło, Odpady zmieszane, Bioodpady,
Odpady wielkogabarytowe (meble, sprzęt elektryczny i elektroniczny, popiół – dwa terminy w roku).
Każdy plik zawiera wszystkie opublikowane lata.

## Home Assistant (Waste Collection Schedule)

```yaml
waste_collection_schedule:
  sources:
    - name: ics
      args:
        url: https://raw.githubusercontent.com/adamszalapski/gorno-waste-ics/main/ics/gorno-gorno-parcele.ics
```

## Aktualizacja na nowy rok / Adding a year

1. Dodaj `data/<rok>.txt` (format opisany w nagłówku `data/2027.txt`).
2. `python3 tools/check.py` – dzień tygodnia i odstępy każdej frakcji; wyjątki porównaj z PDF-em.
3. `python3 tools/build.py` – generuje `ics/*.ics`.

## Uwaga

To nieoficjalna transkrypcja. W razie rozbieżności obowiązuje harmonogram na gorno.pl.
Błędy zgłaszaj jako issue lub PR z poprawką w `data/`.
Odczyt 2027: w PDF-ie Bęczków/zmieszane stoi „3.06 ; 17.01" – uznano za oczywistą literówkę
i wpisano 17.06 (co 14 dni).
