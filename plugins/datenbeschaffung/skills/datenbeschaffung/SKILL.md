---
name: datenbeschaffung
description: >-
  Einstieg bei „Datenbeschaffung“, „Leads beschaffen“, „Leadliste aufbauen“, „Leads scrapen“, „Liste für Instantly“ oder „Wo finde ich Leads?“. Plant mit dem Kunden kleine Vergleichsproben zuerst in DealSupply und ergänzt gezielt externe Quellen. Geschenklisten und persönliche Demos vor der normalen Beschaffung an demo-leadliste geben. Weg-Skills nicht direkt starten.
---

# Datenbeschaffung: Welche Firmen passen zum Angebot?

## Vor Phase 0: Geschenk oder reguläre Beschaffung?

Bei einer **geschenkten Leadliste**, einer **Firmenliste als Demo** oder dem ausdrücklichen Modus `demo-leadliste` sofort an `demo-leadliste` übergeben und hier stoppen. Noch kein `ping`, keine Kontoprüfung und kein regulärer Pilot. Für das Geschenk gibt es **keinen Import, keine Skalierung und keinen Versand**. Fehlt der Demo-Skill, die Grenze erklären und stoppen. Eine kleine Probe für die eigene Kampagne ist nicht automatisch ein Geschenk. Ist der Zweck offen, zuerst klären, für wen die Liste ist.

## Kundengespräch v1

Bekannte Angaben aus dem Gespräch übernehmen, nichts erneut abfragen. In der Sprache des Kunden bleiben, keine Werkzeugnamen oder internen Abläufe erklären. Erst das Angebot verstehen, dann gemeinsam Gebiet, Ziel und geeignete Suchwege bestimmen. Eine begründete Empfehlung geben und nur die nächste offene Entscheidung erfragen. Ein Beratungswunsch löst keine Ausführung aus.

> „Du bietest Wartung für gewerbliche Kühlanlagen an. Ich würde zuerst Betriebe mit eigener Kühltechnik suchen und reine Büros ausschließen. Sollen wir in Köln anfangen oder ist ein anderes Gebiet für dich wichtiger?“

Im laufenden Gespräch die Schritte als kurze Lernnotiz festhalten: Ziel, Ausgangsweg und Filter, beobachtetes Hindernis, geänderte Kategorie oder alternative Quelle, gemessene zusätzliche Treffer, Kosten und verbleibende Lücke. Nur ausdrücklich geäußerte Unzufriedenheit separat kennzeichnen, nie aus einer schwachen Probe ableiten. Keine Rohdaten, kein externes Protokoll und kein Ticket für jeden Suchversuch. Bei einem Hindernis im Chat **Problem, Alternative und Ergebnis** nennen: Was fehlt, was wäre stattdessen sinnvoll, was wurde tatsächlich erreicht und was ist noch offen? Nicht still die Quelle wechseln. Fehler oder Wünsche nie still melden. Erst fragen, ob der Nutzer genau das an DealSupply melden möchte. `report_feedback` nur nach ausdrücklichem Ja dazu.

## Phase 0: Zugang und Rahmen klären

Bei einem regulären Kontoauftrag zuerst `ping`, dann den Ziel-Workspace klären, bei Bedarf über `list_workspaces`. Erst danach `get_credit_balance` für diesen Workspace prüfen, außerhalb des Standards mit `workspace=<uuid>`. Ohne Verbindung keine Kontowerkzeuge aufrufen. Für alle Schritte denselben Arbeitsbereich verwenden. Signaturen, Rechte und Workspace-Regeln: `../datenbeschaffung-referenzen/references/dealsupply-mcp.md`.

- **Mit DealSupply:** Die im Arbeitsbereich tatsächlich verfügbaren Funktionen, Plan, Abrechnungsmodus und Serverversion beachten. Bei `billing_mode: byok`, älteren Versionen oder fehlenden Rechten keine gesperrte Funktion versprechen. Ist `account.subscription_required` wahr, vor einer Beschaffung mit Importziel den fehlenden Plan klären. Eine einzelne fehlende Funktion macht nicht alle internen Wege unbrauchbar.
- **Keine Verbindung:** Erst klären, ob ein Konto besteht. Bei vorhandenem Konto `datenbeschaffung-setup` anbieten. Ein Verbindungsfehler ist kein Beleg für fehlende Abdeckung. Bei gewünschter manueller CSV-Übergabe den fehlenden Bestandsabgleich klar benennen.
- **Ohne DealSupply-Konto:** Externe Beschaffung mit eigener Sperrliste und geprüfter Datei für Instantly nach `../datenbeschaffung-referenzen/references/ohne-dealsupply.md`. Keine nachgelagerte Recherche in DealSupply versprechen.

Den Modus an alle Folgeschritte weitergeben. Für externe CSVs gilt ab `ping.version` 4.0.0 der Übergabemodus `kontakt` (E-Mail oder eigene Website). Bei älteren oder unbekannten Versionen und ohne DealSupply gilt `email` (jede Zeile braucht eine Adresse). Ein Profil auf einer Plattform ist keine eigene Website. Die Importfähigkeit einer Zeile ist kein Nachweis, dass sie bereits anschreibbar ist.

## Phase 1: Wunschkunden und Ausschlüsse bestätigen

`../datenbeschaffung-referenzen/references/icp.md` nutzen. Einen konkreten Satz mit erkennbaren Merkmalen und Ausschlüssen vorschlagen. Bei unklarer Zielgruppe helfen die zehn Wunschkunden aus der Referenz.

> „Wir suchen [Rolle] in [Branche und Größe] in [Gebiet], erkennbar an [Merkmal]. [Ausschlüsse] zählen nicht. Ziel sind [Anzahl] neue Firmen mit [erforderlicher Kontaktweg].“

Für Sperrlisten, Volumen und weitere Qualitätsfragen gilt `../datenbeschaffung-referenzen/references/listen-und-icp.md`. Außerhalb Deutschlands, Österreichs und der Schweiz vor der Wegwahl `../datenbeschaffung-referenzen/references/ausserhalb-dach.md` lesen. Die Messwerte aus DACH nicht auf andere Länder übertragen.

## Phase 2: Suchwege gemeinsam auswählen

`datenbeschaffung-quellenstrategie` laden. Bei verbundenem DealSupply zuerst passende interne Wege gegenüberstellen: Personensuche, Firmensuche nach Beschreibung oder Filtern (`find_companies`), lokale Suche mit **jeder Maps-Kategorie getrennt**, ähnliche Firmen und Signale nach Verfügbarkeit. Die vorhandenen Fachskills führen die Suchen aus. Für interne Wege braucht der Nutzer kein eigenes Apify-Konto.

Gemeinsam ein aussagekräftiges Testgebiet, dieselben Prüfkriterien und kleine vergleichbare Stichproben festlegen, etwa 20 verschiedene Firmen je Weg. Noch **keine Suche** ausführen. Auch bei mehreren passenden Wegen bleibt es ein gemeinsamer Plan. Die Probe endet mit einem Vergleich, nicht beim ersten Treffer eines Fachskills.

### Externe Ergänzung nur bei begründetem Bedarf

Bei zu wenigen oder falschen Treffern zuerst die Ursache benennen und intern nachbessern. Erst für die verbleibende Lücke eine externe Quelle vorschlagen. Ist intern nachweislich kein geeigneter Weg verfügbar, fehlt ein Konto oder wünscht der Nutzer ausdrücklich eine eigene Quelle, dies erklären und direkt eine externe Probe planen. Nicht allein anhand der Branche nach außen wechseln. Doppelte Beschaffung vermeiden.

| Verbleibende Aufgabe | Vorhandener Weg-Skill |
|---|---|
| Lokale Betriebe, Praxen, Handwerk, Industrie mit Maps-Eintrag | `weg-c-local-maps` |
| B2B-Firmen über Websites oder Datenbanken | `weg-a-b2b-google` oder `weg-a-apollo` |
| Software- und SaaS-Firmen | `weg-f-saas` |
| Onlineshops | `weg-b-ecom-google`, für die Beratung zu StoreLeads `weg-b-storeleads` |
| Coaches mit Website oder beruflichem Profil | `weg-d-coaches-google` oder `weg-d-coaches-linkedin` |
| Personenmarken über Instagram-Profile oder Beiträge | `weg-d-instagram-google` oder `weg-d-instagram-hashtag` |
| Plattform-Verkäufer, etwa auf Amazon, Etsy oder eBay | `weg-e-plattform` |
| Sehr große externe Mengen mit längerer Laufzeit | `outscraper-bulk` erst für die gesondert geplante große Suche |

Für Sonderfälle ohne passenden Weg `datenbeschaffung-individuell` laden. Auch dort zuerst nur planen. **Kein Mini-Pilot vor der Kostenfreigabe**, auch nicht mit kleinem Deckel. Spezielle Suchtechniken, Anbieter und Datenfelder bleiben beim jeweiligen Weg-Skill.

Erst nach der Wegwahl mit `datenbeschaffung-setup` den nötigen Zugang und die Preisstufe prüfen. Kosten externer Anbieter laufen über das eigene Konto des Nutzers. Auf teurere Adressprüfungen im kostenlosen Apify-Plan vorab hinweisen. Token nie im Chat erfragen, ausgeben oder weiterreichen. Details: `../datenbeschaffung-referenzen/references/setup.md`.

## Phase 2b: Welche Daten brauchen wir wirklich?

Den Mindestkontakt für alle Wege gleich festlegen. Nach `../datenbeschaffung-referenzen/references/datenumfang.md` und `../datenbeschaffung-referenzen/references/personalisierung.md` erklären, was die Quelle belegt und was erst später recherchiert wird. Für einen persönlichen Einstieg geeignete Merkmale samt Herkunft erhalten, etwa Rezensionen, Sortiment oder Shop-Technologie. Kostenpflichtige Zusatzfelder vorab ins Angebot aufnehmen.

- **Mit DealSupply:** Für externe Listen reicht im Modus `kontakt` eine E-Mail, auch eine allgemeine Adresse, oder die eigene Website. Fehlende Ansprechpartner und persönliche Adressen können in einer späteren Recherche gesucht werden. Das ist keine Trefferzusage. Ist die Zielperson schon für den Vergleich nötig, auf allen Wegen gleichwertig prüfen oder die Lücke sichtbar lassen. Bei Websites ohne E-Mail die Zahl nennen und Vorabanreicherung gegen spätere Recherche mit aktuellen Kosten und Platzbedarf abwägen. Die Entscheidung liegt beim Nutzer. Keine ungefragte Anreicherung.
- **Ohne DealSupply:** Adressen und Ansprechpartner nach `ohne-dealsupply.md` beschaffen. Domains ohne Adresse über `impressum-enrichment` und bei Bedarf `kontaktseiten-fallback` bearbeiten. Wer keine E-Mail hat, fällt aus der Datei. Anreicherung und Verifizierung gehören ins Budget.

## Phase 3: Bestand und Sperren vor dem ersten bezahlten Lauf prüfen

- **Mit DealSupply:** `export_leads(format="index")` bzw. `check_leads_exist` und bei Bedarf `list_lists` nach `../datenbeschaffung-referenzen/references/outreach-uebergabe.md`, Schritt 0. Bekannte Domains soweit passend schon in der Suche ausschließen. Mehrere Personen derselben Firma sind nicht automatisch derselbe Lead. Lesen braucht `leads:read`, Listenänderungen und Import brauchen `leads:write`. Vor einem geplanten Import `account.free_slots` mit der Zahl neuer Leads abgleichen (`null` bedeutet unbegrenzt). Bei Platzmangel Umfang oder Plan klären, nichts eigenmächtig löschen.  Der Index bringt höchstens 10.000 Leads je Abruf. Steht `remaining` über 0, mit `offset` weiterladen und alle Seiten in eine Indexdatei zusammenführen. Sonst fehlen im Abgleich bekannte Leads und Sperren.
- **Ohne DealSupply:** Der Nutzer exportiert seine Sperrliste mit Kunden, Ex-Kunden, Abmeldungen und Beschwerden aus dem CRM. Nach `ohne-dealsupply.md` die Domains ausschließen und vor jeder bezahlten Anreicherung `sperrliste.py --crm <export.csv> --in … --out …` nutzen.
- **Immer:** `do_not_contact` niemals überschreiben oder umgehen. Kontaktierte Bestandsleads nicht als neu behandeln. Ein fehlender Abgleich bleibt offen. Listenmitgliedschaft ist keine Versandfreigabe.

## Phase 4: Probe vergleichen, große Suche separat entscheiden

1. `datenbeschaffung-pilot` laden. Für den abgestimmten Plan alle konkreten Angebote in **einem Testbudget** zeigen, mit Obergrenzen getrennt nach Credits und jeder Währung. Auch eine Suche selbst kann kosten (`search_cost`). Externe Preise aktuell prüfen, `../datenbeschaffung-referenzen/references/kosten.md` nur zur Kalkulation nutzen. Vor dem ausdrücklichen Ja keine kostenpflichtige Probe. Verpflichtende Einzelbestätigungen bleiben bestehen. Neue Angebote separat bestätigen lassen.
2. Nur die vereinbarten Schritte über die jeweiligen Fachskills ausführen. Externe Suchläufe liefern zunächst Rohdaten nach `../datenbeschaffung-referenzen/references/csv-spalten.md`. Für den Zugriff gilt `../datenbeschaffung-referenzen/references/zugriff.md`. Nur vereinbarte Zusatzfelder über `build_csv.py --keep` bewahren. `enrichment-waterfall` ist eine Ausnahme für einzelne wertvolle Leads mit bekanntem Ansprechpartner, keine allgemeine Lückenfüllung.
3. Im Chat Menge, Passung, Ansprechpartner, neue nutzbare Firmen, zusätzlichen Nutzen gegenüber allen anderen Wegen und tatsächliche Kosten vergleichen. Keine automatische Entscheidung nach einer Trefferquote. Bei Lücken zurück zu Phase 2. Auch Wiederholungen und externe Ergänzungen brauchen ein neues Angebot und ein eigenes Ja.
4. Bei ausreichendem Ergebnis mit einer Empfehlung stoppen. Für die **große Suche** Gebiet, Zielmenge, gewählte Wege, Kapazität und aktuelle Angebote erneut vorlegen. Erst nach separater Freigabe ausführen. Der Pilot erlaubt weder Skalierung noch Import.

## Phase 5: Geprüfte Liste übergeben

Pilot-Treffer können bereits in der jeweiligen Testliste liegen. Die betroffenen Listen vor dem Test benennen. Eine Liste nicht nachträglich ungefragt löschen oder nochmals importieren. Bei einem Listenauftrag die Ergebnisse vor der Übergabe prüfen. Für externe Dateien `listen-qualitaet` vollständig durchlaufen: Format (`build_csv.py --uebergabe …`), Dubletten, Bestand bzw. Sperrliste, E-Mail-Prüfung und manuelle Stichprobe. **16 von 20** ist der spätere Listencheck, keine Schwelle für den Quellenvergleich. Keine Roh-CSV als fertige Liste übergeben. Ohne DealSupply endet der Auftrag mit der geprüften Datei und der Anleitung für Instantly.

Mit DealSupply nur nach bestätigtem Importauftrag in den gewählten Workspace übernehmen. Bei internen Suchen die vorgesehenen Übernahmewege und Preisbestätigungen des jeweiligen Fachskills verwenden, keinen zweiten CSV-Import auslösen. Externe Daten über `import_leads` oder die Oberfläche übergeben. Herkunft an der Liste (`source` bei `create_list`) bzw. in der CSV (`quelle`) erhalten.

Erst auf separaten Verarbeitungsauftrag die bestätigte Kampagne nach `outreach-campaign`, Phase 4, auf Wunschkunde, Angebot, Kriterien, Ausschlüsse und Agentenanweisungen prüfen. Bei einer neuen Kampagne schon vor der Beschaffung im Setup klären. Für die Recherche je nach Datenlage `basis` bei aussagekräftigen Websites und Rezensionen oder `smart` empfehlen, wenn Website und Rezensionen wenig für einen persönlichen Einstieg hergeben. `smart` kostet mehr und sucht dann einmal im Web nach Bewertungen oder einem Detail, nicht nach fehlenden E-Mail-Adressen. Änderungen entscheidet der Nutzer.

Erst dann die vereinbarten Leads über `add_leads_to_campaign` zuordnen. Für `qualification`, `research` und `email` den Outreach-Workflow mit eigenem Preisangebot über `quote_lead_run` und bestätigtem `start_lead_run` oder den vereinbarten Abo-Lauf nutzen. Keine erfundene `list_id`, nicht automatisch alle Kampagnenleads auswählen. Beschaffung und Import starten weder Verarbeitung noch Versand.

**Vor der Freigabe der Mails warnen:** Ist die Kampagne mit Instantly verknüpft und die automatische Übertragung an, geht jeder freigegebene Lead kurz danach ohne weitere Frage nach Instantly und wird dort angeschrieben. Den Stand vorher mit `get_instantly_status` prüfen.

Meldet das Angebot `charging: guide`, ist der Preis ein Richtpreis. Gebucht wird mindestens dieser Preis, bei höherem Aufwand mehr, höchstens das Doppelte. Vor dem Ja auch `max_credits` nennen.

## Abschluss im Chat

Zuerst Ergebnis und Empfehlung nennen. Kompakt belegen: Gebiet, Suchwege und Filter, Rohmenge, eindeutige Firmen, Passung, Zielpersonen, verworfene Treffer je Grund, neue nutzbare Firmen, Überschneidungen, tatsächliche Kosten je Einheit und offene Prüfungen. Bei Übergabe zusätzlich verifizierte und übergebene Zeilen, Anteil mit persönlichem Einstieg, Websites ohne Adresse bzw. ohne DealSupply den Anteil mit Vornamen nennen. Klar sagen, was der Nutzer noch selbst prüfen muss und welche Schritte nicht erfolgt sind.
