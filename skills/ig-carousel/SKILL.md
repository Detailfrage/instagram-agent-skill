---
name: ig-carousel
description: 'Baut ein Instagram-Karussell: das Cover, das zum Wischen bringt, den Text Folie für Folie und die 1080x1350-Dateien zum Hochladen. Nutzen, wenn der Nutzer „Karussell“, „Slides“, „Folien“, „Swipe-Post“, „mach daraus ein Karussell“ sagt, oder eine Idee hat, die aus einer Liste oder aus Schritten besteht und als Einzelbild sterben würde.'
---

# ig-carousel

Karussells sind das Format mit der längsten Verweildauer im Raster, weil ein
Wischen eine Interaktion ist und ein Scrollen nicht. Sie bekommen außerdem eine
zweite Chance: Instagram kann ein Karussell jemandem, der beim ersten Mal nicht
reagiert hat, erneut ab einer späteren Folie zeigen. Folie zwei muss also auch
für sich stehen.

Das Format belohnt eine Idee, in Schritte zerlegt. Es bestraft eine Caption,
die in Stücke geschnitten wurde.

## Wann statt eines Reels

Nimm ein Karussell, wenn die Idee **eine Reihenfolge hat und wiederholt gelesen
werden muss**: Schritte, ein Modell mit Teilen, ein Vorher und Nachher, eine
Liste, die man screenshotten will. Nimm ein Reel, wenn die Idee Bewegung, ein
Gesicht oder eine Auflösung hat, die man passieren sehen muss.

Ist die Idee eine einzige Behauptung, ist sie keins von beiden. Gib sie an
`/ig-reel` weiter und sag das.

## Aufbau

6 bis 10 Folien. Erlaubt sind 20, und 20 sind fast immer ein Buch, das niemand
zu Ende liest. Unter 5 fängt das Wischen gar nicht erst an.

```
1         COVER     der Hook. Höchstens 6 Wörter, in einer Größe, die im Raster
                    als Vorschaubild lesbar ist. Darunter eine Zeile Versprechen.
2         EINSATZ   warum das wichtig ist, in einem Satz. Diese Folie ist auch
                    ein zweites Cover, also kein Vorlauf.
3 bis N   EINE IDEE PRO FOLIE. Überschrift mit 3 bis 7 Wörtern, darunter
                    höchstens 25 Wörter. Braucht eine Folie einen Absatz, sind
                    es zwei Folien.
N+1       ZUSAMMENFASSUNG  alles als Liste. Das ist die Screenshot-Folie.
LETZTE    AUFRUF    eine Handlung. Speichern, ein Keyword kommentieren oder folgen. Eine.
```

## Regeln für den Folientext

- **Das Cover ist 80 % des Ergebnisses.** Sechs Wörter. Groß. Nichts im Rest
  rettet ein Cover, bei dem niemand wischt.
- **Deutsche Wörter sind lang.** Sechs Wörter können auf dem Cover schnell 50
  Zeichen sein. Zähl auch die Zeichen, brich lange zusammengesetzte Wörter auf
  oder nimm Ziffern: „5 FEHLER IM ANGEBOT“ statt „FÜNF ANGEBOTSERSTELLUNGSFEHLER“.
- **Für den Raster-Ausschnitt gestalten.** Das Profilraster schneidet auf ein
  Hochformat zu, das höher als breit ist, und das genaue Verhältnis hat sich
  mehr als einmal geändert. In 1080x1350 bauen und den Cover-Text deutlich in
  der Mitte halten, mit 120 Pixeln Abstand zu jedem Rand, dann spielt der
  Ausschnitt keine Rolle.
- **Folien nummerieren** (3/8). Leute wischen eher bis zum Ende, wenn sie das
  Ende sehen.
- **Keine Folie ist ein Absatz.** Was nicht in 25 Wörtern geht, wird geteilt.
- **Die Zusammenfassungs-Folie ist die, die Leute screenshotten und
  verschicken.** Verschicken ist das stärkste Signal, das man verdienen kann.
  Sie muss allein und ohne Kontext lesbar sein.
- **Der Handle auf jeder Folie**, klein, unten in der Ecke. Screenshots reisen
  ohne dich.
- **Alt-Text mindestens auf dem Cover.** Er wird von Screenreadern und von
  Instagram gelesen.
- **Bezahlte Kooperation?** Dann „Werbung“ oder „Anzeige“ sichtbar schon auf
  dem Cover, nicht erst in der Caption. Gerichte haben verlangt, dass die
  Kennzeichnung im Vorschaubild im Raster erkennbar ist.

## Die Dateien bauen

Instagram will 1080x1350 (4:5), JPEG oder PNG, bis zu 20 Elemente. Als HTML
bauen und jede Folie ausgeben:

```bash
# ein <section> pro Folie, 1080x1350, page-break-after: always
# dann Chrome headless --print-to-pdf, oder ein HTML-zu-Bild-Werkzeug, das du schon nutzt
```

HTML mit `width:1080px; height:1350px`, einer einzigen Akzentfarbe und
Schrift nicht kleiner als 32px, weil das auf einem Handy in einem Drittel der
echten Größe gelesen wird. Gibt es im Projekt einen Marken-Skill oder ein
Designsystem, nutze es und erfinde keine Farbpalette. Lässt der Nutzer seine
Karussells in Canva bauen, schreib den Folientext so, dass er ihn direkt in
seine Vorlage übernehmen kann.

## Ausgabe

Zuerst der Text Folie für Folie, als nummerierte Liste, die der Nutzer in zehn
Sekunden lesen und bearbeiten kann, bevor irgendetwas gerendert wird. Dann die
**Caption**, die bei einem Karussell Aufgabe B aus `/ig-caption` ist: Die
Caption muss hier arbeiten, weil das Cover seine sechs Wörter schon
verbraucht hat.

Beides durch `/ig-human`. Die Dateien erst bauen, wenn der Nutzer den Text
freigegeben hat.

```
KARUSSELL  ·  8 Folien

1  COVER    DIE 18.000-€-KLAUSEL
            Ein Satz, der jetzt in jedem Vertrag steht.
2  EINSATZ  Ich hatte freigegeben. Neun Tage später wollten sie das Geld zurück.
3           WAS DRINSTEHT
            Zahlung bei Lieferung, nicht bei Freigabe.
...
7  ZUSAMMEN Alle vier Zeilen, der Reihe nach.
8  AUFRUF   Kommentiere VERTRAG und ich schicke dir die ganze Klausel.

Caption: Aufgabe B, Hook in Zeile 1, ein Aufruf, 3 Tags.
```

Nichts wird hochgeladen. Der Nutzer postet es.
