# Zugriffsschicht — Actor starten, Ergebnis abholen

> Die Skills reden nur über **Actor + Input**. WIE der Aufruf rausgeht, steht ausschließlich hier (immer mit dem eigenen Konto des Kunden) —
> damit jeder Weg in jeder Umgebung läuft (Claude Desktop, Claude Code, Codex, jede Umgebung mit HTTP).

## Umgebung feststellen (einmal am Anfang jedes Laufs)

1. Gibt es Apify-MCP-Tools (`search-actors`, `call-actor`, `get-dataset-items`)? → **Weg A: MCP**
2. Sonst: Gibt es einen `APIFY_TOKEN` (nur lokal hinterlegt, nie im Chat erfragen oder ausgeben) und HTTP-Zugriff? → **Weg B: REST**
3. Sonst: Ist `apify` (CLI) installiert und eingeloggt? → **Weg C: CLI**
4. Nichts davon → Setup-Referenz (`setup.md`) durchgehen, NICHT improvisieren.

## Weg A: MCP

| Schritt | Tool | Hinweise |
|---|---|---|
| Actor prüfen | `fetch-actor-details` (pricing, stats, inputSchema) | IMMER vor dem ersten kostenpflichtigen Lauf |
| Lauf starten | `call-actor` mit `input` | Erst nach Freigabe `callOptions.maxTotalChargeUsd` auf den vereinbarten Teildeckel setzen. Übersteigt `pricingInfo.minimalMaxTotalChargeUsd` den Deckel, stoppen. Niemals eigenmächtig erhöhen, auch nicht bei kleinerem Input. |
| Warten | `get-actor-run` mit `waitSecs` | Große Läufe: alle 2–4 Min pollen, nicht dauerpollen |
| Ergebnis | `get-dataset-items` mit `fields=` | Nur benötigte Felder projizieren — spart Kontext |

## Weg B: REST

```
# Lauf starten (asynchron)
POST https://api.apify.com/v2/acts/{actorId}/runs?maxTotalChargeUsd={freigegebenerTeildeckel}
Authorization: Bearer $APIFY_TOKEN
Content-Type: application/json
{ ...input... }
# actorId-Format in URLs: username~actor-name (Tilde statt Slash)

# Status
GET https://api.apify.com/v2/actor-runs/{runId}

# Ergebnis
GET https://api.apify.com/v2/datasets/{datasetId}/items?format=json&fields=...
```

Nur starten, wenn der Tarif diesen Parameter für die geplanten Kosten tatsächlich durchsetzt.

## Weg C: CLI

Ohne belegte Kostenbegrenzung nur Ergebnisse abholen. Ein Timeout ist kein Kostendeckel. Für den Start einen gedeckelten Zugriffsweg wählen.

```
apify datasets get-items {datasetId} --format json
```

## Eiserne Regeln (gelten auf allen Wegen)

1. **Vor jedem bezahlten Schritt** aktuelle Preise im konkreten Tarif prüfen. Anbieter, Aktion, Filter, Höchstmenge, Extras, Erwartungswert, Teildeckel und Gesamtdeckel mit Währung oder Credits vorlegen. Erst nach ausdrücklichem Ja zu genau diesem Angebot starten. Das gilt auch für Tests, `search_cost`, Verifizierung und Wiederholungen. Ein Quellenwunsch, Restguthaben oder ein Richtpreis genügt nicht.
2. **Harte Grenze:** Nur starten, wenn die Kosten inklusive aller Zuschläge technisch begrenzt sind. Teildeckel einschließlich paralleler und noch nicht abgerechneter Aufträge vom genehmigten Gesamtbudget reservieren. Bei unklarem Preis, fehlendem Limit oder Änderungen stoppen und neu anbieten. Nie still Puffer aufschlagen.
3. **Pilot vor Skalierung:** `datenbeschaffung-pilot` prüft den vereinbarten kleinen Ausschnitt je Quelle und Kategorie. Menge erst nach Auswertung und eigenem bestätigtem Angebot. Geschenk-Modus: keine Anbieterläufe oder Importe hier, an `demo-leadliste` zurückgeben.
4. **Actor-IDs kommen aus `apify-actors.md`** — nie raten, nie aus dem Gedächtnis.
5. **Nie einen Actor freigeben, der Vollzugriff auf das Apify-Konto verlangt** („requires full
   access to your account“). Er könnte mit dem Token des Kunden alles im Konto tun. Einen anderen
   Actor wählen und den Fund in `apify-actors.md` vermerken.
