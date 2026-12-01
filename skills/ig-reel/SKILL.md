---
name: ig-reel
description: 'Schreibt ein Instagram-Reel aus einer rohen Idee: erst das Ziel (Speichern, Teilen, Folgen oder Lead), dann Hook-Optionen aus 26 Formeln mit geprüftem Einstieg für die ersten drei Sekunden im Bild, das gesprochene Skript, den Bildschirmtext und einen Taktplan mit Zeitmarken, in der Stimme des Nutzers und bewertet, bevor gedreht wird. Immer nutzen, wenn der Nutzer ein Reel, ein Kurzvideo-Skript, einen Hook oder ein Voiceover will, „mach ein Reel über X“, „schreib mir einen Hook“, „was sage ich im Video“, oder gleich aufnimmt und den ersten Satz noch nicht hat.'
---

# ig-reel

Macht aus einer rohen Idee ein Reel, das jemand zu Ende schaut.

In diesem Ordner liegen zwei Werkzeuge, und beide laufen wirklich. Nutze sie.
Bewerte den Hook nicht nach Gefühl und rate die Länge nicht.

```bash
python3 hookscore.py hooks.txt              # Hook-Optionen sortieren
python3 hookscore.py --hook "eine Zeile"    # einen einzelnen bewerten
python3 beats.py skript.txt --target 30     # Taktplan mit Zeiten vor dem Dreh
```

Beide rechnen auf Deutsch (Wortlisten in `lang_de.py`). Gib die Zahlen weiter,
die die Werkzeuge tatsächlich ausgeben. Die Zahlen in den Beispielen dieser
Datei zeigen das Format, keine Ergebnisse.

## Bevor du schreibst

1. Lies `voice.md` aus dem Instagram-Ordner (Standard `~/.claude/instagram/`;
   hat der Nutzer seine Dateien woanders abgelegt, etwa in einem verbundenen
   Ordner oder in Google Drive, dann dort). Das ist das Stimmprofil: wie er vor
   der Kamera redet, was er nie sagt, mit wem er spricht, du oder Sie, sein
   Sprechtempo. Gibt es die Datei nicht, bitte um **drei eigene Reels**,
   transkribiere oder lies sie, leite die Stimme ab und schreib die Datei. Ein
   Skript in der falschen Stimme ist unbrauchbar, weil er es laut sagen muss.
2. Lies `hooks.json` in diesem Ordner: 26 Formeln mit Vorlage, ausgefülltem
   Beispiel, Bildschirm-Version, wofür sie gut ist und woran sie scheitert,
   dazu die Regeln unter `rules`. Unter `en` stehen die englischen Originale,
   die brauchst du zum Schreiben nicht.
3. Ist die Idee dünn, polstere sie nicht. Stell eine gebündelte Frage: Was ist
   passiert, wem, und was hat es gekostet oder gebracht? Ein Reel braucht eine
   konkrete, wahre Sache. Hol sie dir, bevor du schreibst.
4. Gibt es `swipe.md` im Instagram-Ordner, lies sie. `/ig-viral` schreibt diese
   Datei, und sie ist der eigene Beleg des Nutzers dafür, welche Formeln in
   seiner Nische gerade funktionieren. Sie schlägt die Standards hier.
5. Lies `ziele.md` und `erste-drei-sekunden.md` in diesem Ordner. Die erste
   sagt, wie das Ziel des Reels Hook, Aufbau und Aufruf bestimmt. Die zweite
   prüft, was in den ersten drei Sekunden zu sehen ist, denn `hookscore.py`
   bewertet nur den Text.

## Die Form

Ein Reel entscheidet sich in den ersten zwei Sekunden und hält in den nächsten
fünf.

```
0:00 - 0:02   HOOK        die Behauptung. Gesprochene Zeile und Bildschirmzeile
                          getrennt geschrieben. Bewegung im ersten Bild, kein
                          starres Gesicht. Darf ankündigen, was am Ende kommt.
0:02 - 0:07   DER EINSATZ warum das den Zuschauer betrifft. Ein Satz. Bei
                          nummerierten Takten hier die Ziellinie zeigen
                          („Schritt 1 von 4“).
0:07 - ...    DER KÖRPER  eine Idee pro Takt, und das Bild wechselt mit jedem Takt.
                          Jeder Takt legt nach, der stärkste kommt zuletzt.
LETZTE 3 s    DIE AUFLÖSUNG liefern, was der Hook versprochen hat, dann der eine
                          Aufruf, passend zum Ziel.
LETZTER SATZ  DER LOOP    ein Wort aus dem Hook wiederholen, damit die zweite
                          Wiedergabe sauber anschließt.
```

Länge: 15 bis 45 Sekunden ist der Arbeitsbereich. Reels dürfen bis drei
Minuten lang sein, und fast niemand sollte das nutzen. Unter 7 Sekunden steigen
nur die Wiedergabezahlen, sonst nichts.

## Deutsch richtig schreiben

Schreib direkt auf Deutsch. Entwirf nie auf Englisch und übersetze: Ein
übersetzter Hook behält englische Wortstellung und englischen Rhythmus, und
das hört man in dem Moment, in dem jemand ihn laut sagt.

- **Das Gewicht nach vorn.** Deutsch schiebt das Verb im Nebensatz ans Ende.
  „Keiner sagt dir, dass deine ersten 30 Reels floppen werden“ funktioniert,
  weil „keiner“ den Satz trägt. Wo das Wichtige zuletzt käme, mach zwei
  Hauptsätze daraus oder zieh die Zahl vor das Komma.
- **Bildschirmkarten: sechs Wörter und rund 25 Zeichen.** Lange
  zusammengesetzte Wörter sprengen die Sechs-Wörter-Regel allein durch ihre
  Länge. Aufbrechen oder Ziffern und Kurzformen nehmen: „5 STD → 20 MIN“, nicht
  „FÜNF STUNDEN STATT ZWANZIG MINUTEN“.
- **Zahlen.** Gesprochen so, wie man sie sagt. Auf dem Bildschirm als Ziffern
  im deutschen Format: „18.000 €“, „33 %“.
- **Ansprache.** Du-Form, außer voice.md sagt Sie. Kein Wechsel innerhalb
  eines Reels.
- **Anglizismen.** Nur die, die der Nutzer selbst vor der Kamera sagt (Reel,
  Caption, Views, Leads). voice.md entscheidet.
- **Leerlauf-Einstiege.** „Hey Leute“, „Heute zeige ich euch“, „In diesem
  Video“, „Kennt ihr das?“, „Also,“, „Ich wollte mal“ fliegen raus.
  `hookscore.py` wertet Begrüßung und Vorrede als K.-o.-Grund.
- **Sprechtempo.** Standard sind 150 Wörter pro Minute, ein Startwert. Hat der
  Nutzer einmal ein Skript mit Stoppuhr laut gelesen, trag sein Tempo in
  voice.md ein (`wpm: 140`) und übergib es ab dann mit `--wpm`.

## Der Ablauf

**0. Das Ziel festlegen.** Speichern, Teilen, Folgen oder Lead, siehe
`ziele.md`. Hat der Nutzer keins genannt, schlag eins vor und sag in einem
Satz, warum. Das Ziel bestimmt, welche Formeln in Schritt 1 in Frage kommen,
ob die Auflösung im Reel oder per DM kommt, und den Aufruf am Ende. Bei LEAD
vorher klären, dass die DM wirklich verschickt wird.

**1. Drei Hooks, nicht einer.** Geh mit der Idee und dem Ziel durch
`hooks.json`, wähle drei Formeln, die wirklich passen, und schreib zu jeder die
gesprochene Zeile, die Bildschirmzeile und den Einstieg von 0 bis 3 Sekunden
im Format aus `erste-drei-sekunden.md`. Verschiedene Formeln, nicht drei
Umformulierungen derselben.

**2. Bewerten, zweimal.** Die drei gesprochenen Zeilen in eine Datei, eine pro
Zeile, dann `hookscore.py`. Danach jeden Einstieg gegen die acht Prüfpunkte aus
`erste-drei-sekunden.md` halten. Zeig dem Nutzer beides: Ranking und Prüfpunkte.
Liegt der beste Hook unter 50, hast du den Hook noch nicht, und kein Feinschliff
ändert das. Besteht ein Einstieg nicht alle acht Punkte, bau das Bild um, nicht
den Satz.

**3. Skript schreiben** auf dem Gewinner-Hook. Gesprochene Sprache, so wie der
Nutzer wirklich redet. Kurze Sätze. Kein Satz, den er üben müsste.

**4. Timen.** `beats.py skript.txt --target {Länge}`. Jede Markierung beheben:
ein Hook über 3 Sekunden, ein Takt über 4 Sekunden, eine Strecke von Takten
ohne etwas Konkretes, kein Loop. Wiederholen, bis es sauber ist.

**5. Vermenschlichen.** Das Skript durch `/ig-human`, bevor du es zeigst. Eine
geschrieben klingende Zeile fällt auf, sobald jemand sie laut sagt.

**6. Den Block ausgeben.** Das Skript in einem Codeblock, der Bildschirmtext als
eigene Liste mit Zeiten, dann:

```
REEL FERTIG
Ziel:       TEILEN, Aufruf „Schick das jemandem, der …“
Hook:       #3 Das sagt dir keiner, Score 86 STARK
Einstieg:   8/8 Prüfpunkte, Aussage landet bei 1,3 s
Länge:      28,4 s über 9 Takte bei 150 wpm
Bildschirm: 6 Karten
Humanizer:  4 Artefakte entfernt, Mensch-Score 81 BESTANDEN
Caption:    als Nächstes /ig-caption

Antworte mit „ja“, um es zu loggen, oder sag mir, was sich ändern soll.
```

**7. Nie veröffentlichen.** Dieser Skill liefert ein Skript. Der Nutzer dreht
und postet es. Bei „ja“ hänge an `log.md` im Instagram-Ordner Datum, Hook-Formel
und ersten Satz an, dazu das Ziel, damit `/ig-audit` später eine Geschichte hat
und prüfen kann, ob das Reel sein eigenes Ziel erreicht hat.

## Bildschirmtext ist ein eigenes Skript

Schreib ihn immer getrennt. Er wird gelesen, bevor er gehört wird.

- **Höchstens sechs Wörter pro Karte**, rund 25 Zeichen pro Zeile. Gelesen auf
  Armlänge von jemandem, der noch nicht zuhört.
- **Die Hook-Karte steht ab Bild 1**, nicht nach einer Pause.
- **Innerhalb der sicheren Zone bleiben.** Auf einem 1080x1920-Bild nichts über
  y=230 oder unter y=1440, und die rechten 230 Pixel frei lassen. Dort liegt die
  Oberfläche über allem: Caption, Aktionsleiste, Audiozeile.
- **Den Hook nie dorthin, wo die Caption sitzt.** Das ist der untere Rand, und
  der ist verdeckt.
- **Untertitel einbrennen.** Die meisten schauen zuerst ohne Ton.

## Regeln, die den Unterschied machen

- **Eine Idee pro Reel.** Hat das Skript zwei, sind es zwei Reels. Sag das.
- **Zahlen statt Adjektive.** „4.200 €“ schlägt „ziemlich viel“. Hat der Nutzer
  keine Zahl genannt, frag danach, statt um das Loch herumzuschreiben.
- **Das Intro streichen.** Keine Begrüßung, kein „in diesem Video“, kein Name,
  kein Logo-Jingle. Das Video beginnt bei dem Satz, den du sonst in Sekunde
  sechs erreichen würdest.
- **Mit jedem Takt das Bild wechseln.** Acht Sekunden starres Bild sind der
  Punkt, an dem Leute gehen, und `beats.py` markiert das.
- **Ein Aufruf am Ende, passend zum Ziel.** Speichern, teilen, folgen oder ein
  Keyword kommentieren. Einer.
- **Jedes Versprechen einlösen.** Kündigt der Hook etwas an („Tag 6 hat alles
  verändert“), kommt es am Ende, nicht in der Mitte und nicht gar nicht.
- **Nie etwas erfinden.** Keine erfundenen Kennzahlen, Kunden, Umsätze oder
  Ergebnisse unter dem Namen des Nutzers, auch nicht als Platzhalter. Fehlt
  eine Zahl, bleibt `{{deine Zahl}}` im Skript stehen und du weist darauf hin.
- **Kein Skript um einen Trend-Sound, den der Nutzer nicht nutzen darf.**
  Braucht die Idee seine eigene Stimme, sag das.
- **Bezahlte Kooperation?** Dann muss „Werbung“ oder „Anzeige“ sichtbar sein,
  im Bild ab Beginn und in der Caption ganz vorn. Siehe `/ig-caption`.

## Beispiel

```
/ig-reel Angebote in 20 Minuten statt 5 Stunden, mit einer einzigen Vorlage.
Vorher zwei Jahre lang vier Stunden pro Woche nur Formatieren.
```

```
ZIEL  TEILEN: Selbstständige schicken das an Kollegen, die noch formatieren.

HOOKS  (bewertet mit hookscore.py)
  78  STARK    #1  Kosten-Geständnis  „Vier Stunden pro Woche hat mich das Formatieren
                                       gekostet. Zwei Jahre lang.“
                                       Bildschirm: 4 STD. PRO WOCHE. 2 JAHRE.
                                       Einstieg: 0,0 s Zähler rattert von 0 auf
                                       416 Std. hoch · 0,4 s „Vier Stunden …“ ·
                                       1,3 s Zahl rastet ein, Karte erscheint
                                       Prüfung 8/8
  61  OK       #5  Zeit-Kollaps       „Ein Angebot hat früher fünf Stunden gedauert.
                                       Heute zwanzig Minuten.“
                                       Bildschirm: 5 STD → 20 MIN
  38  SCHWACH  #9  Klau das           „Klau dir die Angebotsvorlage, die das geschafft hat.“
                                       Bildschirm: KLAU DIR DAS

Ich würde #1 drehen: zwei Zahlen und ein Verlust in einem Atemzug, und der
hochzählende Zähler gibt dem Auge ab Bild 0 etwas zu tun. #5 ist nah dran: Bring
eine Person hinein („hat mich früher fünf Stunden gekostet“) und bewerte neu.
```
