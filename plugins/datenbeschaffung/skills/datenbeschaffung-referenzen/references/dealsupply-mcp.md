# DealSupply-MCP: Import- und Bestands-Tools

Vertragsstand: MCP 4.0.0 (16.10.2026: Leads ohne E-Mail), Credits je Lead seit MCP 3.0.0,
Workspaces seit MCP 4.5.0, Filter und Ansichten seit MCP 4.32.0. Die Referenz deckt die Tools ab, die in der Datenbeschaffung gebraucht
werden. Die vollständige Werkzeugliste liefert die
Tool-Discovery des MCP-Servers; jede Werkzeugbeschreibung dort ist der aktuelle Vertrag und geht
dieser Referenz im Zweifel vor.

**Versionsprüfung:** `ping` liefert `version`. Ab `4.0.0` gilt diese Referenz („E-Mail ODER eigene
Website“). Älterer Server (auch 3.x, der Stand mit Credits zum Festpreis) oder `ping` ohne Version: Jede Zeile braucht weiter eine gültige E-Mail
(alter Kontrakt, `build_csv.py --uebergabe email`), und `import_leads` lehnt den ganzen Aufruf ab,
sobald eine Zeile ohne gültige E-Mail dabei ist. Welcher Kontrakt gilt, entscheidet allein die
`ping`-Version, nie der Wortlaut einer Fehlermeldung: Auch die Meldung eines 4.0.0-Servers nennt
`"email"` („needs a valid "email" or a usable "website"“).

## Was DealSupply heute (nicht) kann

- DealSupply findet ab MCP 4.16.0 selbst neue Leads: lokale Betriebe über Google Maps (Leads finden) und
  Entscheider in Firmen (Personensuche). Beides führt das Plugin outreach (`outreach-leads-finden`,
  `outreach-personensuche`); für diese Fälle zuerst dorthin verweisen. Diese Referenz deckt die beiden
  Suchen nicht ab.
- Für die Wege dieses Plugins gilt weiter: DealSupply führt keine Scrape-Läufe bei Apify oder Outscraper
  aus, hat dafür keinen Quellenkatalog und kein serverseitiges Impressum.
- Der Kunde scrapt mit **eigenem Apify- oder Outscraper-Konto** außerhalb von DealSupply, bereinigt die
  Ergebnisse und lädt sie hoch: über die Oberfläche (Leads, CSV-Import) oder per MCP `import_leads`,
  optional in eine Liste (`create_list`, `list_id`).
- Kosten fallen beim Anbieter an. DealSupply erfasst sie nicht; wer sie festhalten will, trägt sie in
  `source` der Liste ein (`costUsd`).
- Import und Listen kosten in DealSupply keine Credits. Credits kosten die KI-Verarbeitung im
  Server-Lauf (`start_lead_run`), Leads finden, die Personensuche, die Übernahme ähnlicher Firmen und bezahlte Zusätze wie
  E-Mail-Check, E-Mail-Suche und Werbe-Check. Vorher immer den Preis zeigen und ein Ja einholen. Jeder neue Lead belegt aber einen Platz im Lead-Limit des Plans.
- Es gibt keinen Probelauf als Produktfunktion. Der Pilot ist ein kleiner, freigegebener Scrape beim
  Anbieter.

## Konventionen

- Argumente der Tools sind snake_case (`list_id`, `lead_ids`, `attribute_mappings`).
- Fehler kommen als Tool-Ergebnis mit `isError: true` und dem Text `<code>: <Meldung>`. Die Codes
  stehen unten bei den Tools.
- Scopes: `leads:read` zum Lesen, `leads:write` zum Schreiben (schließt Lesen ein), `campaigns:read` für `list_workspaces`. Fehlt der Scope,
  Verbindung und Berechtigungen der MCP-Verbindung klären.
- Antworten tragen teils ein Feld `appUrl` mit einem Link in die App; dem Nutzer gern weitergeben.

## Workspace

Eine Verbindung reicht für alle Workspaces des Nutzers in der App. Leads, Listen und Bestand gehören
zu genau einem Workspace. Abgleich, Liste und Import laufen deshalb immer im selben, gewählten
Workspace; ein Bestandsindex oder eine Prüfung aus einem anderen Workspace zählt nicht.

- **Workspace klären,** bevor abgeglichen wird: `list_workspaces` (nur lesend) zeigt je Workspace
  `uuid`, Name, `role`, Plan und mit `default: true` den, den Aufrufe ohne Angabe nehmen. Bei
  mehreren fragen, in welchen importiert wird, und die Wahl für das Gespräch merken.
- **Aufrufe ohne Objekt-ID** (`check_leads_exist`, `export_leads` ohne `list_id`, `list_lists`,
  `search_leads`, `create_list`, `import_leads` ohne Liste und Kampagne, `mark_leads_contacted` mit
  E-Mail-Adressen) bekommen `workspace=<uuid>`, wenn der gewählte nicht der Standard ist. Ohne Angabe
  gilt der Standard-Workspace; eine unbekannte uuid lehnt der Server mit `workspace_not_found` ab.
- **Aufrufe mit `list_id`, `lead_ids`, `campaign_id` oder `job_id`** laufen von selbst im Workspace
  des Objekts; dort kein `workspace` mitgeben. Liste und Kampagne eines Aufrufs müssen im selben
  Workspace liegen, sonst `workspace_mismatch`.
- **Vor dem Anlegen der Liste und vor dem Import den Workspace nennen** („Import in Agentur Nord“).
  Jede Antwort nennt ihn (`workspace` mit `uuid`, `name`, `role`).
- **Rolle `viewer`:** nur lesen. `create_list`, `import_leads` und die anderen Schreib-Werkzeuge
  lehnt der Server mit `workspace_read_only` ab.
- **Älterer Server** (kein `list_workspaces`): Alles läuft im Standard-Workspace, `workspace` nie
  mitgeben.

## Überblick

| Tool | Zweck | Scope |
|---|---|---|
| `list_workspaces` | Workspaces mit Rolle, Plan und Standard (`default`) | read (`campaigns:read`) |
| `check_leads_exist` | E-Mails und Domains gegen den Bestand prüfen (Dedup vor Anreicherung und Import) | read |
| `export_leads` | Bestand als `json`, `csv` oder kompakter Index (`index`) | read |
| `list_lists` | Eigene Listen mit Zählern und Herkunft | read |
| `get_list` | Eine Liste mit Metadaten und Leads (paginiert) | read |
| `search_leads` | Suche im Lead-Bestand des Workspaces | read |
| `describe_lead_filters` | Felder, Operatoren und Werte des Filters der App (ab MCP 4.32.0) | read |
| `count_leads` | Leads eines Filters oder einer Ansicht zählen, auf Wunsch je Wert (ab MCP 4.32.0) | read |
| `list_lead_views` | System- und gespeicherte Ansichten, auf Wunsch mit Zahlen (ab MCP 4.32.0) | read |
| `get_credit_balance` | Konto: freie Plätze im Lead-Limit (`account`), Guthaben und Abrechnungsmodus; nur lesend | read |
| `create_list` | Liste mit Herkunft anlegen | write |
| `import_leads` | Leads importieren (asynchron, `job_id`) | write |
| `get_job_status` | Status eines asynchronen Jobs | read |
| `bulk_set_lead_attributes` | Dieselben Attributwerte auf viele Leads setzen | write |
| `add_leads_to_campaign` | Vorhandene Leads einer Kampagne zuordnen | write |
| `mark_leads_contacted` | Kontaktstatus mehrerer Leads setzen | write |
| `delete_list` | Liste löschen, optional sichere Leads mit | write |

## Signaturen

```text
list_workspaces()
check_leads_exist(emails?: string[], domains?: string[], workspace?: string)
export_leads(format?: "json"|"csv"|"index" = "json", list_id?: integer,
             contact_status?: string = "", limit?: integer, offset?: integer = 0,
             filter?: object, view_id?: string|integer, workspace?: string)
list_lists(limit?: integer = 25, offset?: integer = 0, workspace?: string)
get_list(list_id: integer, limit?: integer = 25, offset?: integer = 0)
search_leads(query?: string = "", contact_status?: string = "", attribute_key?: string = "",
             attribute_value?: string = "", in_campaign?: string = "",
             limit?: integer = 20, offset?: integer = 0,
             filter?: object, view_id?: string|integer, workspace?: string)
describe_lead_filters(place?: "global"|"campaign"|"review" = "global", campaign_id?: integer,
                      workspace?: string)
count_leads(place?: string = "global", campaign_id?: integer, filter?: object,
            view_id?: string|integer, facets?: string[], value_search?: string, workspace?: string)
list_lead_views(place?: string = "global", campaign_id?: integer, with_counts?: boolean = false,
                workspace?: string)
create_list(name: string, description?: string = "", source?: object, workspace?: string)
get_credit_balance(workspace?: string)
import_leads(leads: object[], campaign_id?: integer, list_id?: integer,
             attribute_mappings?: object, allow_partial?: boolean = false, workspace?: string)
get_job_status(job_id: string)
bulk_set_lead_attributes(lead_ids?: integer[], attributes: object, create_missing?: boolean = false,
                         filter?: object, view_id?: string|integer, workspace?: string)
add_leads_to_campaign(campaign_id: integer, list_id?: integer, lead_ids?: integer[],
                      filter?: object, view_id?: string|integer)
mark_leads_contacted(emails?: string[], lead_ids?: integer[], status?: string = "contacted",
                     source?: string = "mcp", confirm_reset?: boolean = false,
                     filter?: object, view_id?: string|integer, workspace?: string)
delete_list(list_id: integer, delete_leads?: boolean = false, confirm_delete?: boolean = false)
```

`workspace` ist die uuid aus `list_workspaces` und gehört nur in Aufrufe ohne Objekt-ID (Abschnitt
„Workspace“). Ältere Server kennen das Argument nicht. `filter` und `view_id` gibt es ab MCP 4.32.0
(Abschnitt „Filter und Ansichten“); auf älteren Servern nie mitschicken.

## Bestand prüfen

### check_leads_exist

Bis zu 1000 Einträge je Aufruf (E-Mails und Domains zusammen).

- **E-Mail-Treffer** berücksichtigen auch Zweitadressen (`matched_via`: `primary` oder
  `secondary`, ab MCP 4.11.0 auch `second_person` für die zweite Person der Firma, ab MCP 4.126.0
  `blocked` für jede weitere Adresse, die ein gesperrter Lead führt, etwa auf seiner Kontaktkarte).
- **Domain-Treffer** (`firma.de`, ohne Protokoll und `www`) treffen Website-Host und E-Mail-Domain
  nach ganzen Labels: `mueller.de` trifft `mueller.de` und `shop.mueller.de`, nie
  `baeckerei-mueller.de`. Umlaut-Eingaben rechnet der Server in Punycode um.
- **`match_kind`** je Domain-Treffer:
  - `website_identity`: Die Website des getroffenen Leads ist genau diese Domain. Für eine Zeile
    ohne E-Mail ist das derselbe Lead: Der Import würde sie nur verknüpfen.
  - `company_known`: Treffer über Subdomain oder E-Mail-Domain, nur „Firma ist bekannt“. Ein
    Warnsignal, kein automatischer Ausschluss.
- **Älterer Server ohne `match_kind`** (verglich per Teilstring): selbst nachprüfen. Derselbe Lead
  nur, wenn der Host der `website` des Treffers (ohne `www.`) gleich der geprüften Domain ist;
  alles andere als „Firma bekannt“ werten.
- Zeilen ohne E-Mail lassen sich nur über `domains` prüfen.
- Treffer teilen sich einen gemeinsamen Deckel: je Trefferliste (`email_matches`, `domain_matches`)
  höchstens 10 mal die Zahl der Eingaben, nicht 10 je Eintrag. `summary.truncated=true` meldet, dass
  der Deckel erreicht ist; dann zählt die Zusammenfassung zu wenig (`emails_found`,
  `domains_matched`, `do_not_contact_hits`). Ursache ist meist eine zu breite Domain oder viele Leads
  auf demselben Host, etwa einer Kette: die Eingabe enger fassen oder aufteilen und erneut prüfen.

Antwort: `email_matches[]` (`query`, `lead_id`, `email`, `contact_status`, `in_campaigns`,
`matched_via`), `domain_matches[]` (`domain`, `lead_id`, `email` (kann null sein), `website`,
`contact_status`, `match_kind`) und `summary` mit `emails_checked`, `emails_found`, `emails_new`,
`domains_checked`, `domains_matched`, `do_not_contact_hits`, `truncated`. Vor bezahlter Anreicherung und noch einmal unmittelbar vor
`import_leads` ausführen. `do_not_contact`-Leads niemals in eine Kampagne importieren.
Treffer mit `contact_status: do_not_contact` vor jedem Import aus der Liste nehmen, auch ohne Kampagne.
Ab MCP 4.126.0 hält der Import jede Zeile auf, deren Adresse oder Person ein gesperrter Lead führt, und zählt sie in
`blocked`. Kollegen und Adressen, die der gesperrte Lead nicht nennt, werden trotzdem neue, anschreibbare Leads.
Auf älteren Servern erkennt der Import einen gesperrten Lead nur an seiner eigenen und seiner Versandadresse und an genau derselben
Website. Hat die Zeile keine Website oder eine Subdomain, kann ein neuer Lead entstehen. Steht die
Adresse dort nur als weitere Adresse (`matched_via: secondary`) oder gehört sie der zweiten Person der
Firma (`second_person`), kann sonst ein neuer Lead entstehen, der angeschrieben wird. Eine abweichende
Versandadresse findet umgekehrt nur der Import, nicht diese Prüfung.

### export_leads

- `format="index"`: je Lead nur `{e, d, s}` plus `se`:
  - `e`: die E-Mail des Leads. Bei Leads ohne E-Mail leer (`""`, ab MCP 4.0.0). Skripte müssen
    auch `null` vertragen (`dedup.py` tut das).
  - `se`: Zweitadressen (nur wenn vorhanden).
  - `d`: Host der Website ohne `www.` (andere Subdomains bleiben stehen) oder null; `s`: Kontaktstatus.
  Einmal vor einem Scrape ziehen, lokal gegen die Scrape-Ergebnisse matchen (über `e`, `se` UND `d`:
  ein Lead ohne E-Mail ist nur über seine Domain bekannt) und bekannte Domains in die
  Query-Ausschlüsse geben.
- `format="json"` liefert Zeilen (`email` kann null sein), `format="csv"` CSV-Text (Zelle `email`
  dann leer). Beide ohne Qualifizierungsinfo (Urteile gelten pro Kampagne).
- **Keine Versandliste:** Ohne `contact_status` stehen auch kontaktierte und gesperrte Leads darin. Freigabe,
  Qualifizierung und Adresse sind nicht geprüft, auch nicht mit `contact_status="not_contacted"`. Zum Anschreiben
  `export_campaign_leads` nehmen (`outreach-export`).
- `list_id` begrenzt auf eine Liste, ohne Angabe gilt der gesamte Bestand des Workspaces. `contact_status` filtert
  (leer = alle). `limit` 1 bis 10000 (Standard 1000, beim Index 10000), paginiert über `offset`;
  die Antwort trägt `total` und `remaining`.

### list_lists, get_list, search_leads

- `list_lists` (`limit` 1 bis 100): je Liste `id`, `name`, `description`, `source`, `leads_total`,
  `leads_in_campaigns`, `leads_contacted`. Beantwortet „was habe ich schon gescrapt?“; vor einem
  neuen Scrape ansehen.
- `get_list` (`limit` 1 bis 200): Metadaten plus eine Seite Leads (`id`, `email` (null bei Leads ohne
  Adresse), `sendingEmail` (Versandadresse: von der Recherche gefundene Adresse, sonst `email`),
  `contactEmailState`, `company`, `website`, `city`, Kontaktstatus,
  Kampagnenzugehörigkeit), ohne Qualifizierungsinfo; `total`, `remaining`.
- `search_leads`: Suchtext (mindestens 2 Zeichen, leer erlaubt bei gesetztem Strukturfilter) gegen
  E-Mail, Firma, Website und Ort. Filter `contact_status` (`not_contacted`,
  `exported_to_instantly`, `contacted`, `replied`, `opportunity`, `do_not_contact`),
  `attribute_key` plus `attribute_value` (Custom-Attribut, exakte Übereinstimmung ohne
  Groß-/Kleinschreibung), `in_campaign` (`none` oder `any`). `limit` 1 bis 100. Liefert je Lead
  `email` (kann null sein), `sendingEmail`, Kontaktstatus sowie Kampagnen- und Listenzugehörigkeit. Für einzelne Existenzprüfungen im Bulk
  `check_leads_exist` bevorzugen.

### Filter und Ansichten (ab MCP 4.32.0 laut `ping`)

Ab MCP 4.32.0 wählen die Werkzeuge Leads mit demselben Filter wie die Filterspalte der App. Für die
Datenbeschaffung heißt das: den Bestand zählen und eingrenzen, ohne Seiten zu laden.

- **Wann:** für jede Frage nach einer Zahl oder Verteilung im Bestand („wie viele Leads habe ich in
  Köln?“, „welche Städte und Kategorien sind schon da?“, „wie viele aus der Liste vom Oktober sind noch
  nicht kontaktiert?“), vor einem Scrape, um die Lücke zu sehen, und für eine Auswahl, die mehr braucht
  als Suchtext, ein Attribut und `in_campaign`. Der Abgleich einzelner Adressen und Domains bleibt bei
  `check_leads_exist`, der lokale Abgleich großer Scrape-Ergebnisse beim Index aus `export_leads`.
- **`describe_lead_filters(place="global")`** nennt Kategorien, Felder (etwa `location.city`, `list.id`,
  `lead.created_at`, `contact.status`), Operatoren und feste Werte, dazu die Ansichten. Feldnamen und
  Werte immer von dort nehmen.
- **Ausdruck:** `{"v":1,"where":[Bedingung | {"any":[Bedingungen]}],"search":"Text"}`. Bedingung:
  `{"field","op","values"}` (`in`, `not_in`), `{"field","op","value"}` (`eq`, `contains`,
  `starts_with`, `gte`, `lte`, `before`, `after`, `last_days`, `older_than_months` mit 1 bis 120 Monaten), mit `"to"` bei `between`, nur
  `{"field","op"}` bei `is_set` und `is_empty`. Bedingungen in `where` gelten zusammen, `{"any":[…]}`
  gilt, wenn eine davon gilt; `"__none__"` heißt „nicht gesetzt“.
- **`count_leads(filter, view_id, facets, value_search)`** gibt `total` und den angewandten Ausdruck
  zurück. Mit `facets` (bis 20 Auswahlfelder, etwa `["location.city"]`) die Zahl je Wert; so findet man
  auch die Werte dynamischer Felder (Städte, Kategorien, Tags, Attribute). In den Filter gehört der
  `key` eines Werts (bei Städten klein geschrieben, `"baar"`), nicht das `label` („Baar“). Je
  dynamischem Feld kommen höchstens die 50 Werte mit den meisten Leads, ohne Kennzeichen in der
  Antwort: Bei 50 Werten die Liste nie als vollständig ausgeben und die Zahlen nicht zur Gesamtzahl
  addieren (die steht in `total`); für einen bestimmten oder seltenen Wert mit `value_search`
  nachfassen, das über die 50 hinaus sucht. `"__none__"` gilt auch bei dynamischen Feldern, obwohl der
  Katalog es dort nicht aufführt: bei `location.city` trifft es die Leads ohne Ort.
- **Leads ohne E-Mail:** `lead.email` mit `is_empty` heißt ohne E-Mail importiert (auch wenn die
  Recherche später eine Adresse gefunden hat); `contact.sending_address` mit `is_empty` heißt, es gibt
  gerade keine Adresse für eine Mail; `contact.email_state` trennt `present`, `searching` (keine
  Adresse, Recherche noch nicht abgeschlossen) und `not_found` (keine Adresse, Recherche abgeschlossen).
- **`list_lead_views(with_counts=true)`** nennt Systemansichten (`all`, `not_contacted`,
  `research_failed`, `interest_shown`) und gespeicherte Ansichten mit ihrer Zahl. Die `id` einer
  Ansicht geht als `view_id` an die Werkzeuge; ein `filter` daneben engt die Ansicht weiter ein.
- **`search_leads` und `export_leads`** nehmen `filter` und `view_id` zusätzlich zu ihren eigenen
  Parametern; bei `search_leads` darf `query` dann leer sein.
- **`add_leads_to_campaign`, `mark_leads_contacted`, `bulk_set_lead_attributes`** nehmen `filter` oder
  `view_id` statt `lead_ids` (nie beides). Vorher mit `count_leads` zählen und die Zahl nennen. Mehr als
  1000 Treffer lehnt der Server mit `limit_reached` ab (er schneidet nie ab), einen Filter ohne Bedingung
  mit `validation_failed`, null Treffer mit `no_leads_matched`.
- **Fehler:** `validation_failed: <Grund> at filter.<Pfad>` nennt die Stelle im Ausdruck; `not_found`
  eine unbekannte, gelöschte oder fremde Ansicht.
- Ansichten speichern und löschen (`save_lead_view`, `delete_lead_view`) führt der Skill
  `outreach-lists` im Plugin outreach, ebenso die Orte `campaign` und `review`.
- **Älterer Server** (kein `describe_lead_filters` in der Tool-Liste): Es bleibt bei `search_leads` mit
  seinen eigenen Filtern, `export_leads` und `check_leads_exist`; `filter` und `view_id` nie mitschicken.

## Importieren

### create_list

`name` (3 bis 255 Zeichen), `description` (bis 2000 Zeichen), `source` (freies Objekt für die
Herkunft). Empfohlene Form:

```json
{"tool": "apify", "actor": "compass/crawler-google-places", "query": "sanitär köln",
 "runAt": "2026-10-03", "costUsd": 1.6}
```

Antwort: `list` mit `id`, `name`, `description`, `source`. Die Herkunft beantwortet später „was habe
ich schon gescrapt?“ und ersetzt ein manuelles Scrape-Log.

### import_leads

Bis zu 10000 Leads je Aufruf; Aufruf asynchron, Antwort mit `job_id`.

- Jede Zeile ist ein JSON-Objekt mit **einer gültigen `email` ODER einer `website`**, die keine
  reine Plattform-URL ist (Facebook, Instagram, Linktree, Doctolib, Branchenportale …; Liste:
  `plattform-hosts.md`). Baukasten-Subdomains wie `praxis.jimdosite.com` zählen als eigene Website.
  Fehlt die E-Mail: `email` weglassen oder `null`. Optional: `company`, `phoneNumber`, `city`.
- Ohne E-Mail sucht die **Recherche** in DealSupply die Kontaktadresse auf der Website. Findet sie
  eine, wird sie Versand- und Identitätsadresse. Findet sie keine, scheidet der Lead aus
  (`no_contact_email`) und bekommt nie eine Mail. Bis dahin kostet er Qualifizierung und Recherche
  und belegt einen Platz im Lead-Kontingent.
  Ist in der Kampagne das E-Mail-Power-up an, kommen dessen Kosten dazu: 1 Credit je gefundener und
  bestätigter Adresse, für Prüfungen und Suchen ohne Treffer die Anbietergebühr in Credits. `quote_lead_run` zeigt den Preis vorher.
- Eine ungültige E-Mail neben einer brauchbaren Website wird verworfen, der Lead kommt ohne E-Mail
  rein (Hinweis `invalid_email_ignored`).
- Zeilen ohne E-Mail werden über die Website (Host) dedupliziert: Eine zweite Zeile mit derselben
  Website und ein Bestands-Lead mit dieser Website gelten als derselbe Lead. Ausnahme: Eine Person aus der Personensuche
  ohne E-Mail erkennt der Import nicht an der Website. Die Zeile wird ein neuer Firmen-Lead und belegt einen Platz.
- **Bekannte Google-Maps-Schlüssel** behält der Import auch ohne Mapping: `place_id`/`placeId`,
  `cid`, `rating`/`totalScore`, `reviews_count`/`reviewsCount`, `reviews_tags`/`reviewsTags`,
  `google_rezensionstexte` (Zeilen `JJJJ-MM-TT · N★ · Text` oder Array aus `{text,
  publishedAtDate, stars}`, ohne Namen der Verfasser) und `business_status`. Die Rezensionen
  liest die Recherche als eigenen Block und sucht dann nicht noch einmal nach Bewertungen.
- **Place ID und CID am Lead (ab MCP 4.16.0):** Der Server erkennt die Place ID unter jedem
  Spaltennamen, der sie nennt („Place ID“, „Google Place ID“ …), in Google-Maps-Links
  (`place_id:`, `query_place_id=`, `placeid=`, `!1s0x…:0x…`) und als `ChIJ…`-Wert in jeder Spalte; die CID
  leitet er selbst aus der Place ID ab. Mit bestehenden Leads gleicht nur eine Place ID ab, die unter
  einem Schlüssel steht, der nach Place ID heißt; eine aus einem Link füllt nur ein leeres Feld. Beide
  Kennungen werden nie überschrieben. `get_lead_data` und `export_leads` zeigen sie als `googlePlaceId`
  und `googleCid`.
  Ältere Server kennen nur `place_id`/`placeId`/`google_place_id`. Kurzlinks (`maps.app.goo.gl`)
  ersetzen die Place ID nicht. Ohne Place ID sucht das Bewertungs-Power-up den Eintrag später
  über Name und Ort, bei Ketten und Praxen mit mehreren Ärzten trifft das öfter daneben.
- **Die Person der Zeile** (`firstName`, `lastName`, `academicTitle`, `salutation` oder `fullName`, dazu `jobTitle`)
  übernimmt der Import ab MCP 4.1.0 ohne Mapping. Bei bekannten Leads ersetzt der Name der Zeile eine recherchierte
  Schreibweise derselben Person, nie eine von Hand berichtigte. Das ändert auch die Anrede. Firma, Telefon und Ort bekannter
  Leads füllt der Import nicht, auch nicht, wenn sie leer sind.
- `google_id` (von Outscraper) bleibt ohne Mapping als Attribut „Google ID“ erhalten. Es ist nicht die Place ID.
- **Alle anderen Schlüssel** (auch `inhaber`, `kategorie`,
  `companyClean`, `hinweis`, `quelle`) werden nur gespeichert, wenn sie in `attribute_mappings`
  deklariert sind; sonst gehen sie verloren. Empfohlene Namen: `outreach-uebergabe.md`, Schritt 3.
  Mapping je Spalte entweder
  `{"action":"create_new","name":"Anzeigename","fieldType":"text"}` oder
  `{"action":"map_existing","fieldKey":"bestehender_key"}`.
- `campaign_id` verknüpft die Leads mit einer Kampagne (Pipeline-Status `processing`); ohne Angabe
  liegen sie unkategorisiert im Bestand. Bekannte Leads kommen auch dann dazu, wenn sie schon in einer anderen Kampagne
  laufen. Sie können zweimal Credits kosten. Und sie bekommen zwei Mails, wenn eine der Kampagnen über eine Datei
  verschickt wird und niemand die Angeschriebenen mit `mark_leads_contacted` einträgt. Deshalb vorher `in_campaigns` aus
  `check_leads_exist` ansehen und fragen.
- `list_id` (aus `create_list`) sammelt ALLE Leads des Imports in der Liste, neue wie bereits
  bekannte.
- Der Import startet **keine** KI-Verarbeitung. Qualifizierung, Recherche und E-Mail-Texte starten
  erst über `start_lead_run`.
- **Teilimport:** Zeilen, die die Regel nicht erfüllen, werden einzeln abgelehnt und sofort
  gemeldet; alle übrigen gehen in den Job. Nur wenn keine einzige Zeile importierbar ist, kommt
  `validation_failed`.
- **Lead-Limit:** Nur neue Leads belegen einen Platz im Account (neue E-Mail-Adresse, bei einer Zeile
  ohne E-Mail eine neue Website); bekannte werden kostenlos verlinkt und angereichert. Vorher
  `get_credit_balance` lesen: `account.free_slots` (`null` = unbegrenzt) muss die neuen Leads fassen.
  Passen sie nicht, lehnt der Server den ganzen Aufruf mit `limit_reached` ab und nennt belegte,
  erlaubte und freie Plätze. `allow_partial=true` importiert dann nur die ersten neuen Leads in
  Listenreihenfolge bis zur Grenze; das nur nach Rückfrage beim Nutzer. `account.subscription_required:
  true` heißt kein aktives Abo: Dann lässt sich nichts importieren, zuerst einen Plan wählen.
- Antwort: `status`, `job_id`, `received`, `accepted`, `rejected_total`, `rejected_rows` (höchstens
  100: `[{row, code, field, reason}]`, `row` ist der nullbasierte Index der Eingabe),
  `notices_count`, `queued`, `campaign_id`, `list_id`, `new_leads`, `known_leads`, `free_slots`,
  `expected_skipped_over_limit`, `appUrl`, `message`. Die vollständige Liste der Ablehnungen steht im
  Job-Ergebnis (`rejected`, dort heißt der Index `rowIndex` statt `row`, die Werte sind gleich).
- Ablehnungscodes in `rejected_rows`: `not_an_object`, `missing_contact` (weder E-Mail noch
  Website), `invalid_email` (ungültige E-Mail ohne brauchbare Website), `invalid_website`,
  `platform_only_website` (nur Plattform-URL, keine E-Mail), `website_too_long`. Ab MCP 4.76.0 wird
  eine Zeile ohne E-Mail und ohne eigene Website trotzdem ein Lead, wenn sie eine Google-Place-ID
  unter einem Schlüssel trägt, der nach Place ID heißt (`place_id`, `placeId`); eine Plattform-URL in
  `website` bleibt dann weg (Hinweis `website_ignored`). Ein solcher Lead ist erst mit E-Mail
  anschreibbar.
- `limit_reached` ist in der Tool-Antwort kein Zeilencode, sondern ein Fehler für den ganzen Aufruf
  (siehe unten). Als Zeilencode steht es nur im Job-Ergebnis `rejected`: Zeilen, die erst während
  des Jobs am Kontingent scheiterten.

Fehler: `validation_failed` (leere Liste, **keine einzige importierbare Zeile** mit Zeilennummern und
Codes der ersten 20, ungültiges Mapping), `limit_reached` (mehr als 10000 Zeilen, Lead-Limit des
Plans: die neuen Leads passen nicht in die freien Plätze, der Aufruf importiert dann nichts; oder kein
aktives Abo), `import_failed`. Zu große Dateien in Blöcke von höchstens 10000 teilen.
Eine Anfrage darf höchstens 4 MiB groß sein, sonst kommt HTTP 413. Mit Rezensionstexten kleinere Blöcke nehmen.

### get_job_status

`get_job_status(job_id)` bis zum Endzustand abfragen (nicht raten, wann der Import fertig ist).
Antwort: `job_id`, `appUrl`, `type`, `status` (`pending`, `processing`, `completed`, `failed`),
`result`, `error`, `created_at`, `updated_at` und, falls vorhanden, Fortschritt
(`progress_percent`, `progress_message`, `failure_reason`, `started_at`, `completed_at`).

`result` des Imports (die Zahlen 1:1 berichten):

| Feld | Bedeutung |
|---|---|
| `imported` | Neu angelegte plus neu verknüpfte Leads |
| `created` | Neu angelegte Leads, die die Zusammenführung überlebt haben |
| `relinked` | Bestands-Leads, die nur neu verknüpft wurden |
| `consolidated` | Mit bestehenden Leads zusammengeführte Zeilen |
| `email_filled` | Bestands-Leads ohne E-Mail, deren Website eine Zeile mit E-Mail trug |
| `total` | Zeilen im Aufruf |
| `duplicates` | Liste der schon bekannten Leads, bei denen keine Kampagne zu verknüpfen war (nie doppelt angelegt). Bekannte, die neu in die Kampagne kamen, zählt `relinked`. Je Eintrag `email` (kann null sein), `website`, `matchedVia` (`email`, `domain` oder `place_id`) |
| `internalDuplicates` | Liste der Dubletten innerhalb der Eingabe, mit `matchedVia` und `duplicateOfRowIndex` |
| `do_not_contact_hits` | Liste der Treffer mit `do_not_contact` (`leadId`, `email`, kann null sein) |
| `blocked` | Ab MCP 4.126.0: Zeilen, die ein gesperrter Lead aufgehalten hat. Weder in `imported` noch in `consolidated` enthalten |
| `known_values_kept` | Ab MCP 4.134.0: Werte bekannter Leads, die der Import stehen ließ: `kept_by_hand` (von Hand gesetzt), `kept_cleared` (von Hand geleert), `kept_existing` (schon gefüllt). Zahlen über 0 nennen, nicht nachschreiben |
| `rejected` / `rejected_count` / `rejected_by_code` | Abgelehnte Zeilen (`rowIndex`, `code`, `field`, `value`; höchstens 500) mit Gesamtzahl und Zahl je Code |
| `notices` / `notices_count` | Hinweise zu angenommenen Zeilen (`invalid_email_ignored`, `website_ignored`, `website_shortened`, `phone_dropped`, `field_truncated`) |
| `linked_to_list` | Bei `list_id`: `list_id`, `name`, `newly_linked`; sonst null |
| `errors` | Liste der Zeilenfehler (Text) |
| `limit_reached`, `skipped_over_limit` | Wegen des Lead-Limits nicht importierte neue Leads (nur mit `allow_partial`), die ersten in `skipped_over_limit_rows`; dazu `lead_limit`, `free_slots_before`, `leads_in_account`. Ein Job `failed` mit `limit_reached` hat nichts importiert |

## Nachbearbeiten

- `bulk_set_lead_attributes`: dieselben Attributwerte auf bis zu 1000 Leads (höchstens 10
  Attribute; die Leads über `lead_ids` oder ab MCP 4.32.0 über `filter`/`view_id`), z. B. `{"kategorie":"Sanitär","quelle":"apify 2026-10-03"}`. Attribute werden über
  den `fieldKey` angesprochen; unbekannte Keys schlagen fehl, außer `create_missing=true` (legt sie
  als Textattribute an). Bestehende Werte werden sofort überschrieben, ohne Vorschau und ohne Zurück, `null` oder ein
  leerer Text leert sie: vorher fragen. Steht das Attribut als Platzhalter in einer Mail, ändert sich die Mail aller Leads,
  die noch nicht in Instantly sind, auch die von freigegebenen und ohne neue Prüfung. Antwort: `updated`,
  `missing_lead_ids`, `attributes_written`, `attributes_created`. Für unterschiedliche Werte je Lead
  `write_lead_details` verwenden.
- `add_leads_to_campaign`: genau eines von `list_id`, `lead_ids` (höchstens 1000) oder ab MCP 4.32.0
  `filter`/`view_id` (höchstens 1000 Treffer). Mit `list_id`
  darf die Liste höchstens 1000 Leads haben, sonst `limit_reached`; größere Listen in
  `lead_ids`-Blöcken verlinken oder in der App unter Leads, Reiter „Listen“, über „Gesamte Liste (N) zuordnen“
  (bis 10.000 Leads). Bereits zugeordnete Leads werden übersprungen, `do_not_contact`-Leads **nie** verlinkt.
  Antwort: `added`, `already_in_campaign`, `skipped_do_not_contact`. Die Qualifizierung beginnt in
  der Zielkampagne von vorn (Urteile gelten pro Kampagne), vorhandene Recherche wird wiederverwendet.
  Ausnahme: War der Lead schon einmal in dieser Kampagne, gelten sein altes Urteil und seine alten Mails wieder. Ab MCP
  4.127.0 geht eine alte Freigabe dabei zurück in die Prüfung, solange der Lead nicht in Instantly ist. Auf älteren Servern
  gilt sie wieder, bei automatischer Übertragung geht der Lead dann ohne neue Prüfung hinaus. Schon kontaktierte Leads
  werden ohne Hinweis zugeordnet, bekommen aber keine neue Mail.
  Die Verarbeitung ist ein eigener Schritt: erst das Angebot aus `quote_lead_run` zeigen, nach dem Ja
  des Nutzers `start_lead_run`.
- `mark_leads_contacted`: setzt den Kontaktstatus über alle Kampagnen des Workspaces (höchstens
  1000), entweder `emails`, `lead_ids` oder ab MCP 4.32.0 `filter`/`view_id`. `status` ist `contacted` (Standard), `replied`, `opportunity`, `do_not_contact` oder
  `not_contacted` (Zurücksetzen nur mit `confirm_reset=true`: Die Leads sind danach wieder anschreibbar, deshalb vorher
  die Zahl nennen und eigens fragen). Status werden nie herabgestuft;
  `exported_to_instantly` setzt nur der Instantly-Push. Leads ohne E-Mail nur über `lead_ids`. Nicht gefundene Einträge stehen in
  `unmatched_emails` beziehungsweise `unmatched_lead_ids`. Dient dazu, extern kontaktierte Leads
  abzugleichen, damit niemand doppelt angeschrieben wird.
  **Der Status stoppt keine laufende Sequenz in Instantly,** auch `do_not_contact` nicht. Wer dort schon eine
  Mail bekommen hat, bekommt weiter Folgemails. Deshalb den Kontakt zuerst in Instantly stoppen oder
  entfernen (unter der Versandadresse, bei zwei Personen je Firma auch Person 2), dann hier sperren. Das dem
  Nutzer jedes Mal sagen. Wer übergeben ist, aber noch keine Mail hat: Ab MCP 4.112.0 nennt die Antwort dafür
  `removal_jobs`. Jeden Job mit `get_job_status` prüfen. Endet er mit `failed` oder nennt die Meldung eine Zahl von
  Kontakten, die bleiben, kann Instantly die gesperrten Leute weiter anschreiben. Welche es sind, sagt der Job nicht: Alle
  Leads dieses Aufrufs in Instantly nachsehen und dort von Hand entfernen. Das Löschen kann auf dem Server ausgeschaltet
  sein, dann endet jeder Job mit `failed`.
  **`emails` findet nicht jeden Lead:** Gesucht wird nur nach der eigenen Adresse des Leads und der von Person 2,
  nicht nach einer abweichenden Versandadresse. Die Antwort sagt trotzdem `success`. Was in `unmatched_emails`
  steht, ist nicht gesperrt (die Liste nennt höchstens 50, die ganze Zahl steht in `unmatched`). Diese Leads mit
  `search_leads(filter={"v":1,"search":"<Adresse>"})` suchen und mit `lead_ids` wiederholen.
  **`source` immer mitgeben** (woher der Kontakt stammt), sonst überschreibt „mcp“ die Herkunft. Leads, deren
  Herkunft mit `instantly:` beginnt, nicht noch einmal auf `contacted` setzen, sondern `sync_instantly` für ihre
  Kampagne aufrufen. Sonst kann der Schutz verloren gehen, der sie vor dem Zurücksetzen bewahrt.
  Zurückgesetzt werden nur kontaktierte Leads ohne Reaktion (keine Antwort, kein Interesse, keine
  Abmeldung, kein Bounce) und mit beendeter Instantly-Sequenz. Ein zurückgesetzter Lead bekommt
  beim nächsten `start_lead_run` neue Recherche und neue E-Mail, braucht eine neue Freigabe und
  lässt sich danach nur in eine andere Instantly-Kampagne übertragen. Alle anderen bleiben
  unverändert und stehen je Grund in `reset_blocked`: `replied`, `opportunity`, `do_not_contact`,
  `reaction`, `sequence_active` (Sequenz läuft noch), `not_synced` (noch nicht mit Instantly
  abgeglichen). Exportierte, nie angeschriebene Leads (vorher in Instantly löschen) setzt ab MCP
  4.23.0 ein Job zurück: Antwort `release_job` (`job_id`, `leads`), Ergebnis per `get_job_status` in
  `execution.progress_message`. Er gibt einen Lead nur frei, wenn Instantly ihn nicht mehr listet und
  seine Kampagne ihm seit dem Push keine Mail geschickt hat; die Recherche bleibt, und der Lead darf
  wieder in dieselbe Instantly-Kampagne. Gründe im Ergebnis: `exported` (liegt noch in Instantly),
  `exported_sent` (hat eine Mail bekommen), `exported_unverified` (nicht bestätigbar, etwa anderer
  Workspace), `instantly_unavailable` (Instantly hat nicht geantwortet, später erneut). Ab MCP 4.36.0 gibt der Job
  Leads aus älteren Übertragungen nur gemeinsam frei: Führt deren Instantly-Kampagne eine Adresse oder hat sie eine
  angeschrieben, die zu keinem Lead des Kontos gehört, bleiben sie gesperrt, und das Ergebnis nennt sie und zählt die
  unbekannten Adressen. Vor 4.23.0
  stehen exportierte Leads als `exported` in `reset_blocked`.
  **Vor dem Zurücksetzen eigens fragen:** Die Leads sind danach wieder anschreibbar. Bei schon angeschriebenen
  Leads kosten Recherche und E-Mail im nächsten Server-Lauf noch einmal Credits. Zahl der Leads nennen und erst
  nach einem Ja `confirm_reset=true` setzen.

## Aufräumen

`delete_list(list_id, delete_leads=false, confirm_delete=false)` entfernt standardmäßig nur die
Gruppierung, alle Leads bleiben. Mit `delete_leads=true` erst ohne `confirm_delete`
aufrufen: Ab MCP 4.122.0 kommt eine Vorschau (`status: preview`, `leads`, `deletable`, `kept`), und gelöscht wird nichts.
Nur eine leere Liste ist dann sofort weg. Ältere Server antworten mit `confirmation_required` ohne Zahlen: dann `total`
aus `get_list` nennen. Erst nach einem ausdrücklichen Ja mit `confirm_delete=true` wiederholen. Zusätzlich werden dann nur Leads gelöscht, die nie kontaktiert wurden, in keiner
Kampagne und in keiner anderen Liste sind, ab MCP 4.16.0 (laut `ping`) außerdem ohne laufenden Job und
ohne offene E-Mail-Suche; alle übrigen werden nur gelöst. Ab 4.16.0 bricht der Aufruf mit
`lead_mutation_busy` ab, wenn gerade eine andere Änderung an den Leads läuft (etwa ein Import): kurz
warten und erneut versuchen, gelöscht wurde dann nichts. Das macht Test-Importe
rückgängig und gibt die Plätze im Lead-Limit sofort wieder frei; schon gebuchte Credits für
gelöschte Leads werden nicht erstattet. Antwort: `deleted_list`,
`leads_deleted`, `leads_detached`. Das Löschen von Leads ist unwiderruflich: nur auf ausdrücklichen
Wunsch. `lead_mutation_busy` meldet `add_leads_to_campaign` schon auf älteren Servern.
Vor dem Ja dazusagen: Gelöscht werden auch Leads, die schon vor diesem Import im Bestand waren, wenn sie
unkontaktiert sind und in keiner Kampagne und keiner anderen Liste stehen. Leads, die schon als Datei oder nach
Instantly exportiert wurden, bleiben. Auch ohne `delete_leads` ist die Liste sofort weg, ohne Rückfrage.

## Ausscheiden ohne Adresse

Findet die Recherche für einen Lead ohne E-Mail keine eigene Kontaktadresse, scheidet er mit dem
Grund `no_contact_email` aus: keine Mail-Generierung, keine Freigabe, kein Export, kein
Instantly-Push. `save_lead_variables` und `approve_lead_variables` lehnen ihn mit
`no_contact_email:` ab, `get_lead_data` bleibt erlaubt (die Abo-Recherche braucht es). Der Zustand
steht als `contactEmailState` (`present`, `searching`, `not_found`) an jedem Lead;
`get_lead_run_status` zählt ihn in `skipReasons`. Kommt später eine Adresse dazu (Nachrecherche,
App, `write_lead_details` mit `bestEmail`), fällt die Sperre von selbst weg.

## Weiterverarbeitung

Nach dem Import: Liste prüfen (`get_list`), auf Wunsch einer bestätigten Kampagne zuordnen
(`add_leads_to_campaign`) und über den Outreach-Workflow verarbeiten (`qualification`, `research`,
`email`): erst das Angebot aus `quote_lead_run` zeigen, nach dem Ja des Nutzers `start_lead_run`; ein
Lauf kostet Credits und startet nie von selbst. `start_lead_run` nimmt keine `list_id`; die Auswahl der Leads
erfolgt über die Kampagne, ab MCP 4.32.0 auch über einen Filter oder eine Ansicht der Kampagne
(`outreach-pipeline`). Vorher aktive Lead-Läufe prüfen (`list_lead_runs`). Der KI-Lauf kostet
Credits je Lead, vorher zeigt `quote_lead_run` den Preis. Im Abo-Lauf kostet die KI keine Credits,
eingeschaltete bezahlte Power-ups aber schon: `run_power_up` bucht jeden Aufruf sofort. Vorher fragen. Beides ist getrennt vom Scrape beim Anbieter abzustimmen.
