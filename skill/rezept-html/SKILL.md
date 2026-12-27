---
name: rezept-html
description: Verwandelt Rezepte aus Links, Screenshots, Fotos oder kopiertem Text in eine deutsche Koch-Seite mit Foto aus der Quelle und abhakbaren Schritten und Zutaten.
---

# Rezept als HTML-Seite

Das Aussehen steckt vollständig in `assets/vorlage.html`. Keine andere Rezeptseite als Vorlage lesen und HTML/CSS nicht von Hand schreiben: `scripts/bauen.py` baut die Seite.

## 1. Rezept erfassen
- Eingabe: Link, Screenshots, Fotos oder kopierter Text.
- Deutsch in Schweizer Schreibweise (ss statt ß), metrische Einheiten.
- Nichts erfinden. Fehlende Mengen leer lassen (erscheinen als "–") und im Hinweis erwähnen.
- Eigene Ergänzungen und Umrechnungen kennzeichnen.
- Allergie- und Sicherheitshinweise übernehmen.
- Anleitungen in eigenen, knappen Worten.

## 2. Bild aus der Quelle ableiten
Reihenfolge:
1. Mitgeschicktes Foto des Gerichts.
2. Screenshot oder Foto der Quelle: das Gericht ausschneiden, ohne Bedienelemente, Text und Personen.
3. Link: Hauptbild der Seite (meist `og:image`) herunterladen.
4. Geht das nicht (z. B. Download gesperrt), einmal um das Bild bitten und die Seite vorerst ohne erstellen.

Kein Bild aus einer anderen Quelle und kein erzeugtes Bild verwenden. Das Ergebnis ansehen, bevor es eingebaut wird. `bauen.py` schneidet mittig auf 4:3 zu; liegt das Gericht nicht in der Mitte, vorher selbst zuschneiden.

## 3. Daten als JSON schreiben
```json
{
 "slug": "name-ohne-umlaute",
 "titel": "Kurzer Gerichtname",
 "ueberschrift": "Gerichtname mit Zusatz",
 "kategorie": "Aus dem Schmortopf",
 "meta": "Zeiten · Temperatur · Portionen",
 "kurz": "6 Portionen, ca. 1 Std.",
 "suchtext": "Ein bis zwei Sätze, was die Seite zeigt.",
 "quelle": {"name": "Website, Autor", "url": "https://..."},
 "zutatenhinweis": "optional",
 "zutaten": [{"gruppe": "Sauce", "liste": [["90 ml", "Sojasauce"]]}],
 "schritte": [{"phase": "Sauce", "titel": "Sauce ansetzen", "zutaten": [["90 ml", "Sojasauce"]], "text": "Anleitung", "hinweis": "optional"}]
}
```
Zutatengruppen: z. B. Sauce, Fleisch, Optional, Beilage. Jeder Schritt führt nur seine eigenen Zutaten mit Mengen auf.

## 4. Bauen
`python3 <skill-ordner>/scripts/bauen.py rezept.json ausgabe --bild foto.jpg`

Ergebnis: `slug.html` (eigenständige Seite), `slug.jpg` (600×450), `slug.karte.html` (Karte für die Übersicht), `slug.artifact.html`.

## 5. Abliefern
- `slug.artifact.html` als privates Artifact veröffentlichen, sonst `slug.html` als Datei senden.
- Nur wenn GitHub gewünscht ist: Rezept-Repo gemäss dessen README ergänzen (`slug.html`, `slug.jpg`, Karte in `index.html` in die Liste einfügen), committen und pushen. Gibt es den Namen schon, nachfragen statt überschreiben.
