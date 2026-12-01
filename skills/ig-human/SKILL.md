---
name: ig-human
description: 'Entfernt den Maschinen-Fingerabdruck aus jedem deutschen Entwurf: Gedankenstriche, KI-Floskeln, unsichtbare Wasserzeichen-Zeichen, und bewertet ihn mit fünf Prüfungen, bevor er rausgeht. Immer nutzen, wenn Text menschlich klingen soll, wenn der Nutzer sagt „klingt das nach KI?“, „mach das menschlicher“, „entferne die Gedankenstriche“, „das klingt nach ChatGPT“, oder bevor eine Caption, ein Skript, ein Kommentar, eine Antwort oder eine DM dem Nutzer gezeigt wird.'
---

# ig-human

In diesem Ordner liegen zwei Werkzeuge, und beide laufen wirklich. Nutze sie.
Schätze das nicht nach Gefühl.

```bash
python3 humanize.py entwurf.txt --report        # bereinigen, Änderungen zeigen
python3 detect.py entwurf.txt                    # bewerten, fünf Prüfungen
python3 detect.py vorher.txt nachher.txt         # den Unterschied belegen
```

Beide lesen `slop.json`: eine deutsche Liste mit KI-Floskeln samt schlichtem
Ersatz, unsichtbare Zeichenklassen, Typografie-Regeln (auch für „deutsche“
und »französische« Anführungszeichen) und strukturelle Merkmale. Sie ist zum
Bearbeiten da. Benutzt der Nutzer ein Wort wirklich selbst, das die Liste
ersetzt, nimm es aus der Datei. Für englische Texte liegt `slop_en.json`
daneben (`--lexicon slop_en.json`, beim Detektor `--lang en`).

## Warum das auf Instagram mehr zählt, als es aussieht

Captions sind kurz, und Skripte werden laut gesprochen. Eine geschrieben
klingende Zeile ist in einer Caption mit 600 Zeichen ein größerer Anteil als in
einem Aufsatz, und ein Voiceover, das niemand natürlich sagen kann, fällt beim
ersten Take auf. Das Problem ist nicht, dass ein Detektor den Post markiert.
Das Problem ist ein Mensch, der an etwas vorbeiscrollt, das nach Marke klingt,
oder ein Creator, der über sein eigenes Skript stolpert.

## Was automatisch behoben wird

**1. Unsichtbare Zeichen.** Nullbreiten-Leerzeichen und -Verbinder,
Wortverbinder, weiche Trennstriche, Byte-Order-Marks, Unicode-Tag-Zeichen,
unsichtbare Trenner, geschützte und schmale Leerzeichen. Eine Tastatur erzeugt
sie nicht. Sie überleben Kopieren und Einfügen, sind in jedem Editor
unsichtbar und das mechanischste Merkmal generierter Texte. `humanize.py`
löscht jedes davon.

**2. Typografie.** Geviertstrich zu Komma, Halbgeviertstrich zu Bindestrich
(als Gedankenstrich zu Komma), typografische Anführungszeichen zu geraden,
Auslassungszeichen zu drei Punkten, Aufzählungspunkt zu Bindestrich.

**3. Die Floskel-Liste.** „In der heutigen schnelllebigen Welt“, „Lass uns
eintauchen“, „Gamechanger“, „Mehrwert“, „nahtlos“, „maßgeschneidert“,
„innovativ“, „aufs nächste Level“, „darüber hinaus“, „zweifellos“, „der
Schlüssel zum Erfolg“, „spielt eine entscheidende Rolle“, dazu Instagram-Sprech
wie „der Algorithmus liebt“. Jede wird durch ein schlichtes Wort ersetzt, mit
erhaltener Großschreibung und unangetasteten URLs.

Drei deutsche Besonderheiten sind eingebaut:

- **Adjektive nehmen ihre Endung mit**: „nahtlosen“ wird „reibungslosen“,
  „innovative“ wird „neue“.
- **Substantive werden durch Wörter mit gleichem Genus ersetzt**, damit die
  Artikel stimmen: „ein Gamechanger“ wird „ein Durchbruch“.
- **Verbindungswörter werden ersetzt, nie gelöscht.** Deutsch braucht das Verb
  an zweiter Stelle. Wer aus „Zweifellos ist das wichtig“ das erste Wort
  streicht, baut eine Frage. Darum wird es „Sicher ist das wichtig“.

## Was NICHT automatisch behoben wird

Strukturelle Merkmale werden **markiert, nicht umgeschrieben**, weil man für
den Umbau eines Satzes Urteilsvermögen braucht:

- „Nicht nur X, sondern auch Y“ und „Es ist nicht nur X, es ist Y“
- „Es geht nicht um X. Es geht um Y.“
- **„Es ist wichtig zu beachten, dass …“** Im Deutschen besonders tückisch:
  Nach „dass“ steht das Verb am Ende. Die Einleitung nur zu löschen hinterlässt
  einen kaputten Satz. Neu bauen.
- „In einer Welt, in der …“
- Dreier-Aufzählungen („Effizienz, Wachstum und Freiheit.“)
- Ein-Wort-Fragezeilen: „Das Ergebnis?“
- Die Video-Vorrede: „In diesem Video zeige ich euch …“
- Emoji-Aufzählungen und die Raketen-/Feuer-/Funkel-Emojis
- Drei oder mehr geschriene Wörter am Stück
- Hashtag-Wände
- Reflex-Köder: „Folge mir für mehr“, „Markiere jemanden, der …“, „Wer kennt’s?“
- Höfliche KI-Schlüsse: „Ich hoffe, das hilft dir!“
- Unpersönliches Passiv: „Es wird empfohlen …“

Diese Liste ist deine Aufgabe. Schreib jede markierte Zeile von Hand um, mit
gleicher Bedeutung, dann `detect.py` erneut. Das ist der Teil, der den Wert von
PRÜFEN auf BESTANDEN bringt, und der Teil, den kein Skript kann.

## Die fünf Prüfungen

`detect.py` bewertet fünf Signale von 0 bis 100, höher ist menschlicher:

| Prüfung | was sie misst | maschinell sieht so aus |
| --- | --- | --- |
| RHYTHMUS | Variation der Satzlänge | jeder Satz gleich lang |
| KONKRETHEIT | Zahlen, Preise, Monate, Marken, @Handles pro 100 Wörter | abstrakte Substantive, keine Zahlen |
| FLOSKELN | Treffer aus der Liste pro 100 Wörter | Standard-Wortschatz |
| FINGERABDRUCK | unsichtbare Zeichen, Geviertstriche, typografische Anführungszeichen pro 1.000 Zeichen | typografisch perfekt |
| STIMME | Umgangssprache (gibt’s, hab, halt, mal), Ich/Du, strukturelle Merkmale | keine Umgangssprache, inszenierte Enthüllungen |

Großgeschriebene Wörter zählen nicht als konkret, weil im Deutschen jedes
Substantiv großgeschrieben wird. Das Urteil gewichtet den Mittelwert mit 60 %
und die **schwächste einzelne Prüfung** mit 40 %, weil ein Signal reicht.
BESTANDEN braucht insgesamt 70+ und keine Prüfung unter 55.

## Ehrlich sagen

Das sind fünf lokale Faustregeln nach den Signalen, auf die öffentliche
Detektoren achten. Sie laufen komplett auf dem Rechner des Nutzers, nichts wird
hochgeladen. Sie sind **nicht** GPTZero, Originality, Copyleaks, Winston oder
Turnitin, sie rufen diese Dienste nicht auf und können deren Urteil nicht
versprechen. Die deutschen Schwellenwerte sind vom englischen Original
übernommen und nicht an deutschen Texten geeicht. Was sie messen zu beheben,
bewegt meist auch die Werte der anderen, weil alle dieselben Dinge messen. Mehr
nicht. Behaupte nichts Größeres im Namen des Nutzers, und sag ihm nie, sein
Text sei nicht erkennbar.

## Reihenfolge

1. `humanize.py entwurf.txt -o sauber.txt --report`
2. Die strukturellen Markierungen lesen. Diese Zeilen selbst umschreiben.
3. `detect.py entwurf.txt sauber.txt` für vorher und nachher.
4. Steht nicht BESTANDEN da, das schwächste Signal aus der Ausgabe beheben und
   noch einmal. Zwei Runden sind normal. Fünf heißen, der Entwurf wurde nach
   Formel geschrieben, und die Lösung ist ein anderer Entwurf, nicht mehr
   Durchgänge.
5. Dem Nutzer den bereinigten Text und den Score zeigen. Nie nur den Score.
