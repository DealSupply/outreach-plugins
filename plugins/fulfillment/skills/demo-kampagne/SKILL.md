---
name: demo-kampagne
description: Entwirft eine zugesagte Musterkampagne oder Beispielsequenz für die eigenen Zielkunden des ausgewählten Empfängers. Für „Demo-Akquise-Kampagne“, „Mailsequenz als Türöffner“ oder „Musterkampagne für den Lead“. Keine echte Kampagneneinrichtung, kein Import, kein Versand.
---

# Demo-Kampagne

Bei echten Antworten zuerst `../fulfillment/SKILL.md` (Abschnitt „Nach einer Antwort“) beachten: Übersicht über `outreach-inbox`, Auswahl eines Falls, danach tatsächlich gesendete Variante und Verlauf prüfen. Ohne Plugin den Nutzer auswählen und den Verlauf belegen lassen. Bei Empfänger- oder Postfachwechsel stoppen.

Der Empfänger der Demo ist der **gedachte Absender** der Beispielkampagne. Die Beispiele sind ein lokales Dokument für ihn. Keine Kampagne anlegen, keine Kontakte importieren oder anschreiben. Für eine reine Firmenliste `demo-leadliste` nutzen.

## 1. Den Betrieb verstehen

Aus belegten Website-Inhalten oder Angaben des Nutzers ein Kurzbriefing bilden: Was verkauft der Betrieb, wem, mit welchen Belegen? Welche Tonalität passt? Lücken markieren. Bei synthetischen Proben nur fiktive Firmen verwenden, keine echten Kontakte suchen.

## 2. Zielgruppe und Angebot

- Zielgruppe: „[Branche] mit [Größe] in [Region], erkennbar an [Merkmal]. Nicht: [Ausschluss].“ Nur sinnvolle und belegte Kriterien übernehmen.
- Einen konkreten Türöffner wählen, den der Betrieb selbst liefern kann. In einem Satz begründen, wie er zur eigentlichen Leistung führt. `../fulfillment-referenzen/references/demo-katalog.md` als Machbarkeitshilfe nutzen. Keine erfundene Vorarbeit oder Frist.

## 3. Sequenz entwerfen

Die versprochene Zahl der Mails und Beispiele einhalten. Ohne feste Vorgabe die aktuelle Standardfolge aus `outreach-copy` wählen. Ein kürzeres angefordertes Beispiel als Ausschnitt kennzeichnen, keinen unvollständigen Blueprint als fertig bezeichnen. Anrede und Sprache nach Vorgabe, sonst im Deutschen `du`. Mit `outreach-copy` und vollständigen Teilen `["intro"]` und `["mails"]` von `get_copy_rules` die geltenden Regeln für Betreff, Einstieg, Angebot und Folge anwenden. Bei beiden Aufrufen `language` und `salutation` passend zur Musterkampagne mitgeben, sonst kommen die deutschen Regeln mit `du`. Sitzen ihre Empfänger außerhalb Deutschlands oder gilt die Sie-Form, auch `country` angeben, für Deutschland `DE`. Ohne Land nennt die App in der Sie-Form „Viele Grüße“ statt „Freundliche Grüße“. Keine `campaign_id` des Nutzers mitgeben, denn dann gelten Sprache, Anrede und feste Sätze seiner eigenen Kampagne. Vor Ausgabe die „Prüfung des Blueprints“ aus `outreach-copy` und die Prüflisten der App durchgehen. Bei einer ausdrücklich gewünschten Variablenansicht Platzhalter wie `{{ai.hallo}}` und `{{ai.intro}}` nur im gekennzeichneten Vorlagenabschnitt zeigen.

Ohne `outreach-copy` oder ohne vollständige aktuelle Regeln aus `get_copy_rules` nur Ziel, Angebot, Material und Reihenfolge skizzieren. Keine fertigen Mailtexte, Variablen-Prompts oder behauptete Prüfung. Den nächsten Abschnitt erst mit verfügbarem Regelstand ausführen.

## 4. Beispiel-Mails ausarbeiten

1. Bei zugesagten echten Beispielen passende Firmen aus belegten öffentlichen Quellen oder einer bereits vorliegenden `demo-leadliste` auswählen. Keine neue kostenpflichtige Suche starten. Fehlen Belege, Lücke nennen. Synthetische Beispiele ersetzen keine zugesagten echten Fälle.
2. Je Firma ein konkretes Merkmal wählen, etwa eine spezialisierte Leistung. Austauschtest: Passt der Einstieg unverändert zur nächsten Firma, ist er zu allgemein.
3. Die erste Mail je Beispiel ausformulieren. Keine privaten Namen oder erfundenen Ansprechpartner, bei fehlendem Namen die Regel der App anwenden, nicht selbst eine andere Anrede festlegen. Nur tatsächlich belegte Aussagen, keine Platzhalter im ausformulierten Text. Statt `{{accountSignature}}` stehen dort Name und Firma des gedachten Absenders.

## 5. Darstellen und prüfen

Als lokale Seite nach `../fulfillment-referenzen/references/webseiten-bauplan.md` oder ohne Dateien als Text im Chat zeigen. Inhalt: Entwurfshinweis, Zielgruppe, Angebot und Lieferweg, vereinbarte Sequenz, deutlich markierte Beispiele samt kurzem Hinweis auf den jeweiligen Bezug. Keine erfundenen Antwortquoten oder Kapazitäten.

`../fulfillment-referenzen/references/qualitaet.md` nur als Checkliste nutzen. Getrennte Empfängerversion auf richtige Absenderrolle, zugesagte Anzahl, klare Trennung der Beispiele, Quellen und fehlende Fremddaten prüfen. Keine internen Notizen oder Kontakte beilegen. Prüfstand nennen und stoppen. Kein Upload, kein Speichern am Lead oder im Postfach, kein Versand.
