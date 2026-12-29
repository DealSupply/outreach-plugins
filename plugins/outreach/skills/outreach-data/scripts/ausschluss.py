#!/usr/bin/env python3
"""Firmen, die nicht auf die Liste sollen: gleicht eine Kundendatei mit einer Leadliste ab. Ohne Netz, ändert nichts.

    python3 -I ausschluss.py --kunden kunden.csv [--kunden weitere.csv] [--zusatz "firma.de,name@gmx.de"] --leads leads.csv

Spalten erkennt das Skript am Namen (E-Mail, Mail, Website, URL, Domain, Homepage). Eine Firmenadresse schließt die ganze
Domain samt Subdomains aus, ein privates Postfach (gmail.com, gmx.de) nur sich selbst.
"""
import argparse
import csv
import io
import json
import re
import sys
from urllib.parse import urlparse

PRIVAT = {'gmail.com', 'googlemail.com', 'gmx.de', 'gmx.net', 'gmx.at', 'gmx.ch', 'web.de', 't-online.de', 'yahoo.de', 'yahoo.com', 'outlook.com',
          'outlook.de', 'hotmail.com', 'hotmail.de', 'live.de', 'icloud.com', 'me.com', 'aol.com', 'freenet.de', 'posteo.de', 'mail.de', 'online.de',
          'arcor.de', 'bluewin.ch'}
# Profile und Links ins CRM sind keine Website einer Firma.
KEINE_FIRMA = {'linkedin.com', 'xing.com', 'instagram.com', 'facebook.com', 'twitter.com', 'x.com', 'youtube.com', 'tiktok.com', 'google.com', 'close.com',
               'hubspot.com', 'pipedrive.com'}
ADRESSE = re.compile(r"[^\s,;<>\"']+@[^\s,;<>\"']+\.[a-z]{2,}", re.I)


def domain(wert):
    wert = (wert or '').strip().lower()
    if not wert or '@' in wert:
        return ''
    try:
        host = (urlparse(wert if '://' in wert else 'http://' + wert).hostname or '').rstrip('.').removeprefix('www.')
        return host.encode('idna').decode('ascii') if '.' in host else ''
    except (ValueError, UnicodeError):
        return ''


def trifft(host, domains):
    teile = host.split('.')
    return any('.'.join(teile[i:]) in domains for i in range(len(teile) - 1))


def merkmale(zeile):
    """Domains und private Adressen einer Zeile."""
    domains, adressen = set(), set()
    for name, wert in zeile.items():
        name = (name or '').strip().lower()
        if not isinstance(wert, str):
            continue
        if 'mail' in name:
            for adresse in (a.lower().rstrip('.') for a in ADRESSE.findall(wert)):
                host = domain(adresse.split('@', 1)[1])
                adressen.add(adresse) if host in PRIVAT else domains.add(host)
        elif any(w in name for w in ('website', 'webseite', 'homepage', 'url', 'domain')):
            host = domain(wert)
            if host and host not in PRIVAT and not trifft(host, KEINE_FIRMA):
                domains.add(host)
    return domains - {''}, adressen


def lies(pfad):
    with open(pfad, 'rb') as datei:
        roh = datei.read()
    try:
        text = roh.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = roh.decode('cp1252', errors='replace')  # Excel unter Windows
    kopf = text.partition('\n')[0]
    return list(csv.DictReader(io.StringIO(text, newline=''), delimiter=max(',;\t', key=kopf.count)))


def main():
    eingabe = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    eingabe.add_argument('--kunden', action='append', default=[])
    eingabe.add_argument('--zusatz', default='')
    eingabe.add_argument('--leads', required=True)
    wahl = eingabe.parse_args()
    domains, adressen, ohne = set(), set(), 0
    for zeile in [z for pfad in wahl.kunden for z in lies(pfad)]:
        d, a = merkmale(zeile)
        domains |= d
        adressen |= a
        ohne += not d and not a
    for eintrag in filter(None, (e.strip() for e in wahl.zusatz.split(','))):
        d, a = merkmale({'mail' if '@' in eintrag else 'domain': eintrag})
        domains |= d
        adressen |= a
    if not domains and not adressen:
        print('Keine Website und keine E-Mail zum Abgleichen gefunden. Spaltennamen prüfen.', file=sys.stderr)
        return 2
    treffer, offen = [], 0
    for nr, zeile in enumerate(lies(wahl.leads), 1):
        d, a = merkmale(zeile)
        if any(trifft(h, domains) for h in d) or a & adressen:
            treffer.append({'zeile': nr, 'lead': next((v for v in zeile.values() if v), ''), 'merkmal': sorted(d | a)})
        offen += not d and not a
    print(json.dumps({'ausschliessen': treffer, 'kunden_ohne_merkmal': ohne, 'leads_ohne_merkmal': offen}, ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
