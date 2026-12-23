"""Vergleicht belegte Firmenmerkmale in einer lokalen, pseudonymisierten Stichprobe."""
import csv
import json
import re
import sys
from collections import defaultdict


FELDER = ('firma', 'stand', 'vorbild', 'merkmal', 'beleg')
STAENDE = ('gewonnen', 'verloren', 'offen', 'interesse', 'antwort', 'lead', 'unklar')
WERTE = ('ja', 'nein', '?')
GRUPPEN = ('wunschkunden', 'andere_gewonnene', 'wahl_offen', 'verloren', 'offen',
           'interesse', 'antwort', 'lead', 'unklar', 'widerspruch')


def eindeutig(werte):
    bekannt = set(werte) - {'?', 'unklar'}
    if len(bekannt) > 1:
        return None
    return next(iter(bekannt), '?')


def vergleichen(datei):
    # „CSV UTF-8“ aus Excel beginnt mit einem unsichtbaren Zeichen.
    ohne_marke = (z.removeprefix('\ufeff') if n == 0 else z for n, z in enumerate(datei))
    zeilen = csv.reader(ohne_marke, delimiter=';', strict=True)
    if tuple(next(zeilen, ())) != FELDER:
        raise ValueError('Spalten wie im Beispiel verwenden.')
    firmen = {}
    merkmale = set()
    for zeile in zeilen:
        if not zeile:
            continue
        if len(zeile) != len(FELDER):
            raise ValueError('Falsche Spaltenzahl.')
        firma, stand, vorbild, merkmal, beleg = (z.strip() for z in zeile)
        if not (re.fullmatch(r'F[0-9]{1,8}', firma) and re.fullmatch(r'M[0-9]{1,3}', merkmal)
                and stand in STAENDE and vorbild in WERTE and beleg in WERTE):
            raise ValueError('Kürzel, Stand und Werte prüfen.')
        if stand != 'gewonnen' and vorbild == 'ja':
            raise ValueError('Nur bestätigte Gewinne als gewonnene Wunschkunden zählen.')
        if firma not in firmen:
            firmen[firma] = (set(), set(), defaultdict(set))
        staende, auswahl, belege = firmen[firma]
        staende.add(stand)
        if stand == 'gewonnen':
            auswahl.add(vorbild)
        belege[merkmal].add(beleg)
        merkmale.add(merkmal)
        if len(firmen) * len(merkmale) > 500_000:
            raise ValueError('Bitte eine kleinere Vergleichsgruppe oder weniger Merkmale wählen.')
    if not firmen:
        raise ValueError('Keine Vergleichsfälle vorhanden.')
    gruppen = {g: [] for g in GRUPPEN}
    for staende, auswahl, belege in firmen.values():
        stand, wahl = eindeutig(staende), eindeutig(auswahl)
        if stand is None or wahl is None:
            gruppe = 'widerspruch'
        elif stand == 'gewonnen':
            gruppe = {'ja': 'wunschkunden', 'nein': 'andere_gewonnene', '?': 'wahl_offen'}[wahl]
        else:
            gruppe = 'unklar' if stand == '?' else stand
        gruppen[gruppe].append(belege)
    ergebnis = {}
    for gruppe, faelle in gruppen.items():
        if not faelle:
            continue
        auswertung = {'firmen': len(faelle)}
        if gruppe != 'widerspruch':
            for merkmal in sorted(merkmale):
                anzahl = {'ja': 0, 'nein': 0, 'unbekannt': 0, 'widerspruch': 0}
                for fall in faelle:
                    wert = eindeutig(fall.get(merkmal, ()))
                    anzahl[{None: 'widerspruch', '?': 'unbekannt'}.get(wert, wert)] += 1
                auswertung[merkmal] = anzahl
        ergebnis[gruppe] = auswertung
    return {'firmen': len(firmen), 'gruppen': ergebnis}


if __name__ == '__main__':
    try:
        print(json.dumps(vergleichen(sys.stdin), indent=2))
    except (UnicodeError, csv.Error):
        sys.exit('CSV nicht lesbar.')
    except ValueError as fehler:
        sys.exit('Eingabe prüfen: ' + str(fehler))
