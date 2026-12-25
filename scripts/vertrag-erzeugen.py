#!/usr/bin/env python3
"""Erzeugt tests/vertrag_mcp.json: Werkzeuge und Felder, die der Skill outreach-data nennt und die der Server kennt.

    python3 scripts/vertrag-erzeugen.py werkzeuge.json --server 4.115.0

werkzeuge.json ist die Antwort des MCP-Servers auf `tools/list`, abgerufen mit einem Konto, bei dem Tabelle und
Datenkatalog eingeschaltet sind. Nennt der Skill etwas, das der Server nicht kennt, endet der Befehl mit einer Liste
und ändert nichts. Felder, die nur in Antworten vorkommen und in keiner Werkzeugbeschreibung stehen, trägt man nach
Prüfung unter `nur_in_antworten` in der Vertragsdatei ein. Der Befehl behält sie.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/outreach/skills'
VERTRAG = ROOT / 'tests/vertrag_mcp.json'
# Kennungen einzelner Datenquellen. Sie ändern sich, der Skill nennt sie nur als Beispiel.
QUELLE = re.compile(r'^(?:ds|[a-z0-9-]+)\.(?:[a-z0-9_-]+\.)*[a-z0-9_-]+$')
WERKZEUG = re.compile(r'^(?:get|list|create|delete|edit|update|add|remove|write|quote|start|control|import|export|search|find|'
                      r'run|apply|open|undo|switch|set|check|bulk|describe|count|mark|ping)(?:_[a-z_]+)?$')
WORT = re.compile(r'\b[a-z]+(?:_[a-z0-9]+)+\b|\b[a-z]+(?:[A-Z][a-z]+)+\b')


def texte():
    ordner = SKILLS / 'outreach-data'
    return {p.name: p.read_text(encoding='utf-8') for p in (ordner / 'SKILL.md', *sorted((ordner / 'references').glob('*.md')))}


def beispiele(text):
    for block in re.findall(r'```json\n(.*?)\n```', text, re.S):
        daten = json.loads(block)
        if 'tool' in daten:
            yield daten


def schluessel(wert):
    if isinstance(wert, dict):
        for name, inhalt in wert.items():
            yield name
            yield from schluessel(inhalt)
    elif isinstance(wert, list):
        for inhalt in wert:
            yield from schluessel(inhalt)


def genannt(text):
    """Alles, was der Text als Werkzeug, Eingabe, Feld oder Meldung nennt."""
    skills = {p.name for p in SKILLS.iterdir()} | {'fulfillment', 'datenbeschaffung'}
    namen = set()
    for stelle in re.findall(r'`([^`\n]+)`', re.sub(r'```.*?```', '', text, flags=re.S)):
        if stelle in skills or stelle.endswith(('.md', '.py')) or (QUELLE.match(stelle) and not stelle.startswith('ergebnis')
                                                                  and stelle.split('.')[0] not in ('account', 'pays', 'test', 'rest', 'search_cost', 'rows')):
            continue
        namen.update(WORT.findall(stelle))
        if re.fullmatch(r'[a-z][a-z0-9]{2,}', stelle):
            namen.add(stelle)
    for aufruf in beispiele(text):
        namen.add(aufruf['tool'])
        namen.update(n for n in schluessel(aufruf['arguments']) if re.fullmatch(r'[a-z][a-z0-9_]+', n))
    return namen


def main():
    eingabe = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    eingabe.add_argument('werkzeuge', type=Path)
    eingabe.add_argument('--server', required=True, help='Version aus ping')
    eingabe.add_argument('--faehigkeiten', help='features aus ping, mit Komma. Ohne Angabe bleiben die bisherigen.')
    wahl = eingabe.parse_args()
    antwort = json.loads(wahl.werkzeuge.read_text(encoding='utf-8'))
    server = {w['name']: w for w in antwort.get('result', antwort)['tools']}
    alles = '\n'.join([*server, *(w.get('description', '') for w in server.values()),
                       *(json.dumps(w.get('inputSchema', {}), ensure_ascii=False) for w in server.values())])
    kennt = set(re.findall(r'[A-Za-z][A-Za-z0-9_]*', alles))
    alt = json.loads(VERTRAG.read_text(encoding='utf-8')) if VERTRAG.exists() else {}
    extra = set(alt.get('nur_in_antworten', []))
    namen = set().union(*(genannt(t) for t in texte().values()))
    # Zugesagt, aber auf diesem Server noch nicht da: Der Skill nennt dazu immer den Ersatz.
    kommt = set(alt.get('angekuendigt', [])) - kennt
    fehlt = sorted(namen - kennt - extra - kommt)
    if fehlt:
        print('Der Skill nennt, was der Server nicht kennt:\n  ' + '\n  '.join(fehlt), file=sys.stderr)
        return 1
    werkzeuge = {n: {'eingaben': list(server[n].get('inputSchema', {}).get('properties', {})),
                     'pflicht': server[n].get('inputSchema', {}).get('required', [])} for n in sorted(namen & set(server))}
    faehigkeiten = sorted(wahl.faehigkeiten.split(',')) if wahl.faehigkeiten else alt.get('faehigkeiten', [])
    vertrag = {'server': wahl.server, 'faehigkeiten': faehigkeiten, 'werkzeuge': werkzeuge, 'felder': sorted((namen & kennt) - set(server)),
               'nur_in_antworten': sorted(namen & extra - kennt), 'angekuendigt': sorted(namen & kommt)}
    zeilen = json.dumps(vertrag, ensure_ascii=False, indent=1)
    zeilen = re.sub(r'\[\s+([^\[\]{}]*?)\s+\]', lambda m: '[' + re.sub(r'\s*\n\s*', ' ', m.group(1)) + ']', zeilen)
    VERTRAG.write_text(zeilen + '\n', encoding='utf-8')
    print(f'{len(werkzeuge)} Werkzeuge, {len(vertrag["felder"])} Felder, {len(vertrag["nur_in_antworten"])} nur in Antworten')
    return 0


if __name__ == '__main__':
    sys.exit(main())
