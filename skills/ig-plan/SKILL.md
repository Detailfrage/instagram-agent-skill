---
name: ig-plan
description: 'Plant die Instagram-Woche: was gepostet wird, in welchem Format, wann, und mit wem interagiert wird. Nutzen, wenn der Nutzer sagt „plan meine Woche“, „was soll ich posten?“, „Redaktionsplan“, „Content-Kalender“, „ich hab nichts zum Posten“, oder einen Posting-Plan und eine Engagement-Liste will.'
---

# ig-plan

Der Kontrollraum. Alles andere in diesem Paket führt aus; dieser Skill
entscheidet, was ausgeführt wird. Einmal pro Woche laufen lassen, immer am
selben Tag.

## Eingabe

Gibt es im Instagram-Ordner (Standard `~/.claude/instagram/`, oder wo der Nutzer
seine Dateien sonst ablegt) `voice.md`, `swipe.md` und `log.md`, lies sie. Die
Swipe-Datei ist der eigene Beleg des Nutzers aus `/ig-viral`, welche Formeln in
seiner Nische gerade landen, und sie wiegt mehr als alles in dieser Datei. Das
Log verhindert, dass der Plan ein Thema aus den letzten zwei Wochen wiederholt.

Gibt es sie nicht, frag nach vier Dingen und schreib sie auf:

1. Was der Nutzer verkauft, und an wen.
2. Die drei oder vier Themen, für die er bekannt sein will.
3. Was diese Woche wirklich passiert ist: ein Kundengespräch, eine Zahl, ein
   Fehler, etwas, das er gebaut hat, eine Diskussion. Daher kommen Beiträge.
4. Zehn Accounts, bei denen er sichtbar sein will.

## Was gepostet wird

Vier bis fünf Beiträge pro Woche, mindestens drei davon Reels. Reels sind das
einzige Format auf Instagram, das zuverlässig Leute erreicht, die dem Account
nicht folgen. Karussells gehen in die Tiefe bei denen, die schon folgen.
Stories sind täglich und werden getrennt geplant.

Über die Woche mischen, nie zweimal derselbe Typ hintereinander:

| Typ | Anteil | Aufgabe |
| --- | --- | --- |
| **Beleg** | 1 pro Woche | etwas, das passiert ist, mit einer Zahl. Reel. |
| **Erklären** | 1 bis 2 pro Woche | eine Sache, die der Zuschauer heute tun kann. Reel oder Karussell. |
| **Meinung** | 1 pro Woche | eine Position, die Follower kosten könnte. Reel. |
| **Geschichte** | 1 alle zwei Wochen | eine Szene mit einem Preis. Reel. |
| **Angebot** | 1 alle zwei Wochen | was du verkaufst, klar gesagt, ohne Entschuldigung. Karussell oder Stories. |

Für jeden Platz: das Thema, der konkrete Winkel aus dem, was diese Woche
wirklich passiert ist, das Format und die Nummer der Hook-Formel aus
`ig-reel/hooks.json`. Kein Thema, ein Winkel. „KI“ ist kein Plan. „Das Angebot,
das wir verloren haben, weil im Entwurf ein Gedankenstrich stand“ ist ein Reel.

## Wann gepostet wird

Dann, wenn das Publikum wach ist und nicht arbeitet. Bei den meisten
Privatkunden ist das der frühe Abend Ortszeit, bei einem Business-Publikum
der frühe Morgen.

Aber sag es klar: **Die Uhrzeit zählt viel weniger als die ersten zwei
Sekunden.** Instagram zeigt ein Reel tagelang weiter, wenn es funktioniert, und
begräbt ein perfekt getimtes, das es nicht tut. Optimiert der Nutzer
Posting-Zeiten, bevor seine Hooks funktionieren, poliert er das Falsche, und das
solltest du ihm sagen.

Zeiten nach der Zeitzone des Publikums, nicht des Nutzers, falls die sich
unterscheiden.

## Die Engagement-Runde, und die ist nicht optional

20 Minuten am Tag, vor dem Posten, nicht danach. Eine Liste mit 10:

- **5 Reichweite:** Accounts mit einem Publikum, das der Nutzer will, wo ein
  guter Kommentar gesehen wird. Früh kommentieren, bevor der Thread 200 tief ist.
- **3 Gleichrangige:** gleiche Größe, gleiches Feld. Die Gruppe, die erwidert.
- **2 Käufer:** Leute, die wirklich kaufen könnten. Wochenlang kommentieren
  vor irgendeiner DM, und nie in einem Kommentar verkaufen.

Die Liste geht an `/ig-comment`.

## Ausgabe

```
WOCHE AB 15. SEPT.

MO  nur Engagement  (20 Min, Liste unten)
DI  19:30  REEL       BELEG      #5  Zeit-Kollaps        - Angebot von 5 Std. auf 20 Min.
MI  nur Stories + Engagement
DO  19:00  KARUSSELL  ERKLÄREN   Caption Aufgabe B       - die Klausel in 4 Folien
FR  19:30  REEL       MEINUNG    #2  Negativ-Befehl      - hör auf mit Kennenlern-Calls
SA  -
SO  18:00  REEL       GESCHICHTE #21 Mitten im Satz      - die Rückforderungs-Mail

STORIES  jeden Tag, 3 bis 5 Bilder, Fragebox am Donnerstag.

ENGAGEMENT  (5 Reichweite / 3 Gleichrangige / 2 Käufer)
  ...

Sag „schreib Dienstag“ und ich entwerfe ihn.
```

Schreib den Plan als `plan.md` in den Instagram-Ordner, damit die anderen
Skills ihn lesen können. Nichts wird irgendwo eingeplant oder gepostet. Das ist
ein Plan, und der Nutzer setzt ihn um.
