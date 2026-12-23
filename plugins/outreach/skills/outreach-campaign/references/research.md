# Research-Fokus formulieren — Anker für die Personalisierung

> Der Research-Agent sammelt, womit der E-Mail-Agent den Opener baut. Ein guter Research-Fokus
> beschreibt ANKER, keine Datenfelder.

## Die Anker-Hierarchie (Server kennt sie — dein Fokus verstärkt sie fürs Angebot)

Den Aufhänger wählt erst der Mail-Schritt (`lead.emailGeneration.systemPrompt`, Block AUFHÄNGER; die
Regel selbst im Teil `intro` der Copy-Regeln der App, `get_copy_rules`). Die Recherche liefert dafür
belegte Funde in dieser Rangfolge:

1. **Erlebnis eines einzelnen Kunden** aus einer Rezension der letzten 18 Monate, mit greifbarem Detail
   (Anlass, Ablauf, Zeit, Person im Betrieb) und Datum. „Nettes Team“ ist kein Erlebnis. Bewertungen
   deshalb immer zuerst recherchieren (Google, Bewertungsportale der Branche, Shop-Bewertungen).
2. **Wiederkehrendes Lob mit eigenem Gegenstand**, das mindestens drei Rezensionen der letzten 18 Monate
   tragen, mit Zahl der Rezensionen. Ab 30 Bewertungen und einem Schnitt ab 4,5 stehen Anzahl und
   Schnitt mit Quelle dabei.
3. **Abhebendes Detail über den Betrieb**: eigenes Projekt mit dem, was dort gemacht wurde, eigenes
   Konzept oder Verfahren, seltene Spezialisierung, Auszeichnung mit Jahr, Firmengeschichte mit ihrem
   Ereignis. Zertifikate, Siegel, Maschinen und Ausstattung sind nur schwache Anker. Auch Stellenanzeigen/Wachstum: festhalten, was
   die Anzeige über den Betrieb verrät (Wachstum, Spezialisierung, Projekt), nicht nur dass gesucht wird.
4. **Anzahl und Schnitt allein**, ohne Worte zum Inhalt: dieselben Schwellen (30 Bewertungen, 4,5),
   nie vor einer Kundenstimme oder einem abhebenden Detail. Das erste Intro nennt Anzahl und Schnitt nur,
   wenn der `intro`-Prompt sie ausdrücklich verlangt. Werte aus dem Import (Google-Profil in den
   Lead-Attributen) gelten als Quelle; widersprechen sich Quellen, den kleineren Wert notieren. Reicht
   Google nicht, dürfen Anzahl und Schnitt eines anderen Bewertungsportals der Branche stehen
   (Treatwell, Jameda …), mit denselben Schwellen auf diesem Portal und mit dem Portal als Quelle.
5. **Ersatzsatz der Kampagne** (ein ganzer Satz, was der Betrieb macht und wo, ohne Eignung oder
   Wertung): steht im `intro`-Prompt, nicht in der Recherche. Ein schwaches, aber echtes Detail geht ihm vor.

**Bezug zum Angebot:** Zuerst zählt, wie greifbar ein Fund ist. Unter ähnlich greifbaren nimmt der Opener
den, der zum Angebot der Kampagne passt (bei einem Hotel und Tagungsgästen die Rezension zum
Seminarraum, nicht das Lob fürs Essen); vor einem festen „Deswegen“ kommt der Bezug zuerst.
Der Fokus-Text darf deshalb nennen, welche Funde zum Angebot passen; die Recherche kennt das Angebot
sonst nicht.

**Austauschtest:** Ein Fund, der auf zehn andere Betriebe derselben Branche in der Stadt passt, ist
kein Anker, auch nicht mit Nutzen („digital scannen, hilft bei Würgereiz“).

**Sperrliste je Kampagne (Pflicht):** Leite aus Branche und Zielgruppe die branchenüblichen
Leistungen ab, die keinen Opener tragen (meist 6 bis 10 Begriffe: was steht bei fast jedem Betrieb
dieser Branche auf der Leistungsseite?). Sie steht gleichlautend im
`researchAgentConfig.additionalPrompt` UND im `intro`-Prompt. Beispiel Dental: Angstpatienten,
Lachgas, Sedierung/Narkose, Kinderbehandlung, Notdienst, Prophylaxe/Dentalhygiene, digitaler
Scan/Abdruck, Implantate allgemein. Ein gesperrtes Thema zählt nur als Lob aus Bewertungstexten.

Anker sind POSITIV verwendbar (der Opener ist ein Lob). Schwächen, Lücken und vermuteten Bedarf hält der
Recherchebericht nicht fest: Den Bedarf beurteilt die Qualifizierung. Keine Variable anlegen, die ein
Problem des Leads benennt.

## So formulierst du `researchAgentConfig` / Frage 9 des Guides

Konkret aufs Angebot gemünzt, 3–5 Punkte. Beispiel (Webdesign/SEO an Handwerk):

```
Pro Lead herausfinden:
1. Zuerst die Bewertungen: ein zitierfähiges Kundenlob über DIESEN Betrieb und wie viele Bewertungen
   es tragen (Treffer von Bewertungsportalen öffnen); dazu Anzahl und Schnitt mit Quelle,
   Import-Werte aus den Lead-Attributen gelten. Bester Opener-Anker.
2. Was den Betrieb von anderen seiner Branche abhebt (eigenes Verfahren wie ein 3D-Rundgang vor der
   Badsanierung, ungewöhnliche Zeiten, seltene Spezialisierung, Auszeichnung). Austauschtest: passt
   der Fund auf zehn andere Betriebe der Stadt, ist er kein Anker.
3. Ein eigenes Projekt mit dem, was dort gemacht wurde, Material, Ort oder Ergebnis (eines, keine Liste).
4. Entscheider mit Vornamen und Rolle (Impressum/Team-Seite), inkl. Quelle; bei generischen Adressen
   wie info@ ist er die Person für die Anrede.
5. Region/Einzugsgebiet, falls das Offer regional argumentiert.
Sperrliste (nie als Opener-Anker vormerken, außer als Lob aus Bewertungstexten): Badsanierung,
Heizungstausch, Wärmepumpe allgemein, Notdienst, barrierefreies Bad, Meisterbetrieb, Beratung vor Ort.
```

Die eigene Kontaktadresse eines Leads, der ohne E-Mail importiert wurde (ab MCP 4.0.0), muss
nicht in den Fokus-Text: Die Regeln dafür bringt der Server selbst mit (`lead.researchGeneration.contactEmail`
in `get_lead_data`). Ein Punkt „Kontaktadresse“ im Fokus-Text ist nur eine Gedächtnisstütze; maßgeblich
bleiben die Regeln des Servers (persönliche Adresse von Inhaber oder Geschäftsführung vor info@, nie
geraten, nie Plattform-, Verzeichnis- oder Agenturadressen).

## Recherche-Stufe (`researchAgentConfig.researchTier`)

Wie viel der Agent im Netz sucht, steht nicht im Fokus-Text, sondern in der Stufe: `basis` (nur Website
und importierte Daten, Bewertungszahlen aus dem Import; eine einzige Suche nur, wenn die Website gar nichts liefert), `smart` (danach höchstens eine Bewertungssuche,
wenn kein starker Anker belegt ist) oder `deep` (Websuche nach Bedarf, auch Presse, Verzeichnisse,
Register). Der Schlüssel ist optional; ohne ihn gilt die Stufe des Kontos (neue Konten Smart). Nur
setzen, wenn der User es für diese Kampagne will, z. B. `deep` für größere B2B-Unternehmen. „Zuerst die
Bewertungen“ im Fokus wirkt bei Basis und Smart über das Power-up Google-Bewertungen (ab MCP 4.50.0 ab Werk
an und im Preis enthalten), die Import-Werte und die eine Smart-Suche, nicht über zusätzliche Suchen.

Die Stufe bestimmt auch den Credit-Preis je Lead im Server-Lauf (im Standardmodell etwa Basis 0,75,
Smart 1, Deep 2 Credits; verbindlich ist das Angebot von `quote_lead_run`). Steht dort `charging: guide`, sind das Richtpreise: Gebucht wird mindestens der Richtpreis, höchstens das Doppelte (`max_credits`). `deep` deshalb nur mit
Zustimmung des Nutzers setzen. In der Testphase mit Karte läuft Deep nur als Smart. Im Abo-Lauf kostet keine Stufe Credits (eingeschaltete bezahlte Power-ups schon), Deep braucht dort mehr Kontingent.

## Anti-Muster

- „Alles über die Firma herausfinden" — der Agent verbrennt Budget auf Irrelevantem.
- Nur Defizite suchen lassen — dann gibt es keinen Lob-Anker und der Opener wird generisch.
- Eigene Überschriften, einen eigenen Aufbau oder eine Zeichengrenze für den Bericht vorgeben: Das
  Format steht fest, der Mail-Schritt findet die Aufhänger nur unter seinen Überschriften.
- Fakten verlangen, die Websites fast nie zeigen (Umsatz, Marge) — erzeugt Halluzinationsdruck;
  der Server verbietet Erfundenes, also kommt dann schlicht nichts.
- Mehr als 5 Punkte — Priorität schlägt Vollständigkeit (die Sperrliste zählt nicht mit).
- Standardleistungen als Anker verlangen („Spezialisierung: Angstpatienten, Implantate?“): Dann
  beginnen alle Opener gleich. Was jeder anbietet, gehört auf die Sperrliste.
