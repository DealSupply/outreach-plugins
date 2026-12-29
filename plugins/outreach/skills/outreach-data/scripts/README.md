# Vergleich ohne externe Abfragen

Mit `python3 -I vergleich.py probe.json` im Skriptordner rechnen. Keine Dateien mit Klarnamen, Kontakten, URLs oder Nachrichten ablegen. Nur gleich abgegrenzte Firmenstichproben in der gewünschten Vergleichsreihenfolge einsetzen. Je Firma vorher selbst eine stabile Kennung vergeben, Standort und Domain prüfen, mehrere Personen einer Firma zusammenführen. Für den Vergleich gilt bei allen Wegen dieselbe Definition für den Mindestkontakt. Wenn die Rolle Pflicht ist, auf oberster Ebene `"rolle_pflicht": true` setzen. Dann zählen nur passende Firmen mit belegter Rolle und erfülltem Mindestkontakt. Über `"neue_person_bei_bestand": ["alt"]` je Weg bekannte Firmen mit einer tatsächlich neuen, belegten Zielperson kennzeichnen. Diese Firmen erscheinen separat und erhöhen nicht die Zahl neuer Firmen. Mehrere Personen derselben Firma zählen hier einmal. Das Skript ersetzt diese Beurteilung nicht.

Je Zeile vier Texte: Firmenkürzel, Passung, richtige Rolle belegt, Mindestkontakt erfüllt. Die Passung kommt aus den gelieferten Angaben oder dem Urteil einer Kampagne, nicht aus selbst gelesenen Websites. Werte `ja`, `nein`, `?`. Ungeprüft bleibt offen. Bestand und Sperren beziehen sich auf den Zeitpunkt vor allen Tests. `deckel` ist die freigegebene Einzelgrenze, `ist` die tatsächlich abgerechneten Kosten einschließlich Folgeschritten. Keine Schätzung einsetzen. Gemeinsame Kosten genau einmal zuordnen. Widersprüchliche Zeilen derselben Firma innerhalb eines Weges vorab klären. Das Skript führt keine Freigaben oder Suchen aus.

Bewerten zwei Wege die **Passung** derselben Firma mit `ja` und `nein`, zählt sie in jedem betroffenen Weg als `offen`. `widersprueche_passung` zählt solche Firmen insgesamt einmal. Sie zählen weder als nutzbar noch als neue Person im Bestand. Die Kosten bleiben erhalten. Kläre den Befund und rechne danach neu. Ein `?` widerspricht keinem Beleg. Ob ein Weg die richtige Rolle oder einen Kontakt gefunden hat, kann sich von Weg zu Weg unterscheiden.

```json
{
  "budget": {"Credits": 12},
  "bestand": ["alt"], "gesperrt": ["stopp"],
  "wege": [
    {"name":"Datenbank", "einheit":"Credits", "deckel":4, "ist":3,
     "probe":[["a","ja","ja","ja"],["alt","ja","ja","ja"],["b","?","?","?"]]},
    {"name":"Maps", "einheit":"Credits", "deckel":8, "ist":6,
     "probe":[["a","ja","nein","ja"],["c","ja","?","ja"],["stopp","ja","ja","ja"]]}
  ]
}
```

Erwartung: zwei neue nutzbare Firmen für neun Credits. Beide Wege finden A, nur Maps liefert C. `exklusiv` vergleicht mit allen anderen Wegen, `zusaetzlich` mit den jeweils vorherigen. `je_firma` ist der Gesamtpreis je neuer nutzbarer Firma, hier 4,50 Credits. Bei mehreren Einheiten oder ohne Treffer bleibt der Gesamtstückpreis leer. Positive Stückpreise unter 0,01 werden mit mindestens vier Nachkommastellen gezeigt, nicht als kostenlos. Bei offenen Angaben nur die nachgewiesene Teilmenge vergleichen. Ein leerer Lauf mit Kosten bleibt in der Gesamtsumme enthalten.
