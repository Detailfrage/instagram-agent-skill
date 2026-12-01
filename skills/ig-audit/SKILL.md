---
name: ig-audit
description: 'Nachbetrachtung dessen, was der Nutzer schon gepostet hat: welche Reels wirklich funktioniert haben, warum, ob sie ihr Ziel erreicht haben, und womit er aufhören sollte. Mit Flop-Diagnose der ersten drei Sekunden an fünf Zeitpunkten. Nutzen, wenn der Nutzer seine Instagram-Insights oder alte Beiträge einfügt und fragt „was funktioniert?“, „warum ist das gefloppt?“, „lies meine Zahlen“, „analysiere meinen Content“, oder wissen will, wovon er mehr machen soll.'
---

# ig-audit

Die einzige ehrliche Quelle dafür, was bei einem Account funktioniert, ist
dieser Account. Jede Regel in jedem Instagram-Ratgeber, auch die in diesem
Paket, ist eine Vorannahme. Die letzten 30 Beiträge des Nutzers sind der
Beleg.

## Eingabe

Frag nach dem, was der Nutzer hat:

- Insights pro Beitrag: Aufrufe, Reichweite, Interaktionen, Wiedergabezeit,
  Gespeichert, Geteilt, Follows, und der Anteil der Reichweite bei
  Nicht-Followern. Screenshots sind in Ordnung.
- Oder die Retention-Kurve seiner besten und schlechtesten letzten Reels. Dieser
  eine Screenshot ist mehr wert als der ganze Rest zusammen.
- Oder nur die Beiträge mit ihren Aufrufen, das reicht für einen ersten Durchgang.

Lies auch `log.md` aus dem Instagram-Ordner (Standard `~/.claude/instagram/`),
falls es sie gibt: Dort steht, welche Hook-Formel jeder Beitrag benutzt hat und,
bei neueren Einträgen, welches Ziel er hatte (Speichern, Teilen, Folgen, Lead).

## Was wirklich gemessen wird

Rohe Aufrufe sind die am wenigsten nützliche Zahl auf der Seite, weil sie vor
allem davon abhängen, wie vielen Leuten der Account schon folgt. Rechne
stattdessen diese aus und zeig den Rechenweg:

| Kennzahl | wie | was sie sagt |
| --- | --- | --- |
| **Ausreißer-Vielfaches** | Aufrufe / Median-Aufrufe des eigenen Accounts | ob das ein echter Treffer war oder ein normaler Tag |
| **Nicht-Follower-Reichweite** | % der Reichweite von Leuten, die nicht folgen | ob es überhaupt gereist ist |
| **Halten bei 3 s** | Zuschauer bei 3 s / Zuschauer, die angefangen haben | ob der Hook funktioniert hat. Das ist die Note des Hooks. |
| **Durchschnittliche Wiedergabezeit** | direkt aus den Insights | ob die Mitte funktioniert hat |
| **Geteilt pro Reichweite** | Geteilt / Reichweite | das stärkste einzelne Signal, das man verdienen kann. Wer teilt, setzt seinen Namen darunter. |
| **Follows pro Reichweite** | Follows / Reichweite | ob das Profil die Aufmerksamkeit umgewandelt hat |

Sortiere nach Ausreißer-Vielfachem und Geteilt pro Reichweite, nicht nach
Aufrufen. Ein Reel mit 4.000 Aufrufen und 90 Mal geteilt hat das mit 60.000
Aufrufen und 11 Mal geteilt geschlagen.

## Dann das Muster finden

Die besten fünf und die schlechtesten fünf nebeneinander, und suche, was sie
trennt. Sei bereit, etwas zu schließen, das dem Nutzer nicht gefällt:

- **Halten bei 3 Sekunden.** Unterscheiden sich oben und unten hier, ist es der
  Hook und nichts anderes, und alles danach ist Ablenkung.
- **Hook-Formel.** Welche Nummern aus `ig-reel/hooks.json` stehen in den besten fünf?
- **Format.** Reel, Karussell, Einzelbild.
- **Länge.** In Gruppen: unter 15 s, 15 bis 30 s, 30 bis 60 s, über 60 s.
- **Thema.**
- **Ob der Nutzer in der ersten Stunde auf Kommentare geantwortet hat.**
- **Wochentag und Uhrzeit.** Das **zuletzt** prüfen und nur, wenn das andere
  nichts zeigt. Es ist fast nie die Ursache, und genau dort hätten es die
  Leute gern.

- **Ziel erreicht?** Steht in `log.md` ein Ziel, miss das Reel an seinem eigenen
  Ziel, nicht an Aufrufen: SPEICHERN an Gespeichert pro Reichweite, TEILEN an
  Geteilt pro Reichweite, FOLGEN an Follows pro Reichweite, LEAD an Kommentaren
  mit dem Keyword. Ein Speicher-Reel mit wenig Aufrufen und vielen Speicherungen
  hat seinen Job gemacht.

Formuliere den Befund als Aussage mit angehängtem Beleg und sag, wie sicher er
ist. Mit 30 Beiträgen sieht man ein Muster. Mit 6 nicht, und das zu sagen ist
besser, als eins zu erfinden.

## Flop-Diagnose: die ersten drei Sekunden

Liegt ein Reel beim Halten nach 3 Sekunden deutlich unter dem Median des
Accounts, ist es ein Einstiegsproblem. Dann nicht das ganze Video besprechen,
sondern nur fünf Bilder: **0 s, 0,5 s, 1 s, 2 s und 3 s**. Bitte den Nutzer um
diese Screenshots oder um das Video.

Halte sie gegen die acht Prüfpunkte und die Durchfall-Muster in
`../ig-reel/erste-drei-sekunden.md` und gib zurück:

1. welche Prüfpunkte gerissen sind, mit dem Bild, an dem man es sieht,
2. **die eine Änderung**, die am meisten gebracht hätte, nicht eine Liste,
3. einen neuen Einstieg im Format dieser Datei, der alle acht Punkte besteht.

Die Prüfpunkte sind Faustregeln aus einem einzelnen Account, keine Messung. Das
eigene Halten nach 3 Sekunden des Nutzers ist der Beleg. Siehst du denselben
gerissenen Punkt bei drei oder mehr der schlechtesten fünf und bei keinem der
besten fünf, ist das ein Befund. Bei einem einzelnen Reel ist es eine Vermutung,
und so sagst du es auch.

Hält das Reel bei 3 Sekunden gut und verliert erst danach, ist es nicht der
Einstieg, sondern die Mitte: Das geht an `/ig-reel` und `beats.py`.

## Die Unterscheidung, die Monate spart

**Ein Reel mit Aufrufen und ohne Follows ist kein gescheitertes Reel, es ist
ein Profil-Problem.** Ein Reel ohne Aufrufe ist ein Hook-Problem. Trenne beides,
bevor du irgendetwas empfiehlst. Ist die Nicht-Follower-Reichweite hoch und
die Follows pro Reichweite niedrig, hör auf, Hooks umzuschreiben, und geh zu
`/ig-profile`.

## Ausgabe

```
AUDIT  ·  31 Beiträge  ·  12. Juni - 5. Sept.  ·  Median 4.100 Aufrufe

BESTE 5 NACH AUSREISSER-VIELFACHEM
  18,2x  #3  Das sagt dir keiner  74.600 Aufrufe  62 % Nicht-Follower  Halten@3s 71 %  128x geteilt
   6,4x  #1  Kosten-Geständnis    26.300 Aufrufe  48 % Nicht-Follower  Halten@3s 64 %   71x geteilt
  ...

SCHLECHTESTE 5
   0,3x  #11 Liste mit Favorit     1.200 Aufrufe   9 % Nicht-Follower  Halten@3s 31 %    2x geteilt
  ...

WAS DIE DATEN SAGEN
1. Halten bei 3 Sekunden ist die ganze Geschichte. Beste fünf im Schnitt 66 %,
   schlechteste fünf 33 %. Alles andere, worüber du dir Sorgen machst, hängt an
   den ersten zwei Sekunden.
2. Die Beiträge, in denen du der warst, der schlecht dastand: Mittel 8,1x
   gegenüber 0,9x für alles andere. n=5. Das stärkste Signal hier, mit Abstand.
3. Tool-Listen bekommen Aufrufe und sonst nichts. Hohe Reichweite, kein
   Teilen, keine Follows. Drei deiner schlechtesten fünf.
4. Der Wochentag zeigt nichts. Dienstag und Freitag liegen im Rauschen. Hör auf,
   daran zu optimieren.

FLOP-DIAGNOSE  #11 Liste mit Favorit  (Halten@3s 31 %, Median 58 %)
  0 s    schwarzes Bild, Titel blendet ein          → Punkt 1 gerissen
  0,5 s  Karte steht, kleine helle Schrift          → Punkte 3 und 7 gerissen
  3 s    dieselbe Karte                             → starre Karte
  Die eine Änderung: mit dem Ergebnis anfangen, das schon läuft, statt mit
  dem Titel.
  Neuer Einstieg: 0,0 s Kalender füllt sich · 0,3 s „Fünf Tools, eins davon …“
  · 1,4 s Haken rastet ein, Karte „NUR 1 BLEIBT“   Prüfung 8/8

AUFHÖREN: Tool-Listen.
MEHR DAVON: die mit Kosten, die du selbst bezahlt hast, und einer Zahl daran.
```

Die Zahlen oben zeigen das Format. Im echten Audit stehen nur Zahlen aus den
Daten des Nutzers.

Dann die Schlüsse an `/ig-plan` übergeben, damit die nächste Woche auf dem
eigenen Beleg des Nutzers steht statt auf Standards, und an `/ig-viral`, damit
die Swipe-Datei auf die Formeln gefiltert wird, die für genau diesen Account
funktionieren.
