# Research-Fokus formulieren — Anker für die Personalisierung

> Der Research-Agent sammelt, womit der E-Mail-Agent den Opener baut. Ein guter Research-Fokus
> beschreibt ANKER, keine Datenfelder.

## Die Anker-Hierarchie (Server kennt sie — dein Fokus verstärkt sie fürs Angebot)

Maßgeblich ist der Abschnitt „Abhebung und Austauschtest“ in `outreach-copy` →
`references/copy-lehre.md`. Für die Recherche heißt das:

Rangfolge seit 31.10.2026 (Entscheidung Giuliano, zweite Fassung):

1. **Anzahl und Schnitt der Bewertungen mit Lob-Thema** (bester Anker, immer zuerst recherchieren), nur
   bei mindestens 30 Bewertungen und einem Schnitt ab 4,5 und nur, wenn gelesene Rezensionen ein Lob mit
   Inhalt belegen; darunter trägt die Zahl keinen Anker. Werte aus dem Import
   (Google-Profil in den Lead-Attributen) gelten als Quelle; widersprechen sich Quellen, den kleineren
   Wert notieren. Dazu das Lob-Thema, das die meisten gelesenen Rezensionen tragen, in ein oder zwei
   Worten mit Zählung („ruhiger Umgang mit Angstpatienten (3 Rezensionen)“).
2. **Lob aus Bewertungstexten**: Google-Bewertungen über Bewertungsportale und Verzeichnisse, Trusted
   Shops, Shop-Bewertungen. Konkrete paraphrasierbare Aussagen über DIESEN Betrieb (was genau gelobt
   wird, wie viele Bewertungen dieses Lob tragen).
3. **Abhebendes Detail von der Website**: eigener Name oder eigenes Konzept, ungewöhnliche Zeit oder
   Zahl, eigenes Verfahren, seltene Spezialisierung, Projekt, Auszeichnung, Geschichte. Auch
   Stellenanzeigen/Wachstum: festhalten, was die Anzeige über den Betrieb verrät (Wachstum,
   Spezialisierung, Projekt), nicht nur dass gesucht wird.
4. **Anzahl und Schnitt allein**, ohne belegtes Lob-Thema (ab 30 Bewertungen und 4,5).
5. **Fallback der Kampagne** (Branche/Region): steht im `intro`-Prompt, nicht in der Recherche.

**Austauschtest:** Ein Fund, der auf zehn andere Betriebe derselben Branche in der Stadt passt, ist
kein Anker, auch nicht mit Nutzen („digital scannen, hilft bei Würgereiz“).

**Sperrliste je Kampagne (Pflicht):** Leite aus Branche und Zielgruppe die branchenüblichen
Leistungen ab, die keinen Opener tragen (meist 6 bis 10 Begriffe: was steht bei fast jedem Betrieb
dieser Branche auf der Leistungsseite?). Sie steht gleichlautend im
`researchAgentConfig.additionalPrompt` UND im `intro`-Prompt. Beispiel Dental: Angstpatienten,
Lachgas, Sedierung/Narkose, Kinderbehandlung, Notdienst, Prophylaxe/Dentalhygiene, digitaler
Scan/Abdruck, Implantate allgemein. Ein gesperrtes Thema zählt nur als Lob aus Bewertungstexten.

Anker sind POSITIV verwendbar (der Opener ist ein Lob). Schmerzpunkte und Lücken sind trotzdem
wertvoll — für die Qualifizierung, für `pain_point`-Variablen und die Kontakt-Empfehlung — aber
sie gehören NIE in den Opener-Anker.

## So formulierst du `researchAgentConfig` / Frage 9 des Guides

Konkret aufs Angebot gemünzt, 3–5 Punkte. Beispiel (Webdesign/SEO an Handwerk):

```
Pro Lead herausfinden:
1. Zuerst die Bewertungen: Anzahl und Schnitt mit Quelle (Import-Werte aus den Lead-Attributen gelten),
   dazu ein zitierfähiges Kundenlob über DIESEN Betrieb und wie viele Bewertungen es tragen (Treffer
   von Bewertungsportalen öffnen). Bester Opener-Anker: ab 30 Bewertungen und 4,5 die Zahl mit dem
   häufigsten Lob-Thema.
2. Was den Betrieb von anderen seiner Branche abhebt (eigenes Verfahren wie ein 3D-Rundgang vor der
   Badsanierung, ungewöhnliche Zeiten, seltene Spezialisierung, Auszeichnung). Austauschtest: passt
   der Fund auf zehn andere Betriebe der Stadt, ist er kein Anker.
3. Zustand des Web-Auftritts sachlich: Alter/Technik der Website, lokale Auffindbarkeit
   (für Qualifizierung und pain_point - NICHT für den Opener).
4. Entscheider mit Vornamen und Rolle (Impressum/Team-Seite), inkl. Quelle; bei generischen Adressen
   wie info@ ist er die Person für die Anrede.
5. Region/Einzugsgebiet, falls das Offer regional argumentiert.
Sperrliste (nie als Opener-Anker vormerken, außer als Lob aus Bewertungstexten): Badsanierung,
Heizungstausch, Wärmepumpe allgemein, Notdienst, barrierefreies Bad, Meisterbetrieb, Beratung vor Ort.
```

## Recherche-Stufe (`researchAgentConfig.researchTier`)

Wie viel der Agent im Netz sucht, steht nicht im Fokus-Text, sondern in der Stufe: `basis` (nur Website
und importierte Daten, Bewertungszahlen aus dem Import), `smart` (danach höchstens eine Bewertungssuche,
wenn kein starker Anker belegt ist) oder `deep` (Websuche nach Bedarf, auch Presse, Verzeichnisse,
Register). Der Schlüssel ist optional; ohne ihn gilt die Stufe des Kontos (neue Konten Smart). Nur
setzen, wenn der User es für diese Kampagne will, z. B. `deep` für größere B2B-Unternehmen. „Zuerst die
Bewertungen“ im Fokus wirkt bei Basis und Smart über die Import-Werte und die eine Smart-Suche, nicht
über zusätzliche Suchen.

Die Stufe bestimmt auch den Credit-Preis je Lead im Server-Lauf (im Standardmodell etwa Basis 0,75,
Smart 1, Deep 2 Credits; verbindlich ist das Angebot von `quote_lead_run`). `deep` deshalb nur mit
Zustimmung des Nutzers setzen. Im Abo-Lauf kostet keine Stufe Credits, Deep braucht dort mehr Kontingent.

## Anti-Muster

- „Alles über die Firma herausfinden" — der Agent verbrennt Budget auf Irrelevantem.
- Nur Defizite suchen lassen — dann gibt es keinen Lob-Anker und der Opener wird generisch.
- Fakten verlangen, die Websites fast nie zeigen (Umsatz, Marge) — erzeugt Halluzinationsdruck;
  der Server verbietet Erfundenes, also kommt dann schlicht nichts.
- Mehr als 5 Punkte — Priorität schlägt Vollständigkeit (die Sperrliste zählt nicht mit).
- Standardleistungen als Anker verlangen („Spezialisierung: Angstpatienten, Implantate?“): Dann
  beginnen alle Opener gleich. Was jeder anbietet, gehört auf die Sperrliste.
