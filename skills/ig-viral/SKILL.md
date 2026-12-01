---
name: ig-viral
description: Findet die Reels und Karussells, die in der Nische des Nutzers gerade funktionieren, sortiert sie danach, wie weit jedes seinen eigenen Account übertroffen hat, benennt die Hook-Formel bzw. den Folienaufbau und macht daraus eine Swipe-Datei und eigene Hooks, die die bewährte Struktur behalten. Nutzen bei „finde virale Videos“, „welche Karussells laufen in meiner Nische?“, „was funktioniert gerade?“, „was posten andere in meiner Nische?“, „analysier diesen Account“, „bau mir eine Swipe-Datei“, oder wenn der Nutzer fragt, was er als Nächstes machen soll, und keinen Beleg dafür hat.
---

# ig-viral

Der Recherche-Skill. Alles andere in diesem Paket schreibt; dieser hier geht
schauen. Monatlich laufen lassen, nicht täglich. Formeln halten eine Saison.

In diesem Ordner liegt ein Werkzeug, und es läuft:

```bash
python3 swipe.py gesammelt.tsv --out ~/.claude/instagram/swipe.md
```

## Die eine Idee, die das lohnend macht

**Rohe Aufrufe sind kein Beleg.** Ein Account mit zwei Millionen Followern und
400.000 Aufrufen hatte einen ruhigen Dienstag. Ein Account mit viertausend
Followern und 400.000 Aufrufen hat etwas gefunden, und dieses Etwas lässt sich
übernehmen.

Also wird hier alles nach dem **Ausreißer-Vielfachen** sortiert: Aufrufe
geteilt durch den aktuellen Median dieses Accounts. Alles über 3x ist ein
Signal. Alles unter 1,5x ist der normale Tag dieses Accounts und lehrt dich
nichts, egal wie groß die Zahl aussieht.

Sammle Accounts **höchstens etwa 10x so groß wie der Nutzer**. Eine Formel, die
bei 2 Millionen Followern funktioniert, funktioniert oft, weil sie bei 2
Millionen Followern ist.

## Schritt 1: die Accounts auswählen

Frag den Nutzer nach 6 bis 12 Accounts, oder schlag welche vor und lass sie
freigeben:

- **4 direkte:** gleiche Nische, gleiches Angebot, etwas weiter.
- **4 benachbarte:** andere Nische, gleiches Publikum. Hier werden Formate
  ausgeliehen, bevor jemand in der Nische sie hat. Englischsprachige Accounts
  sind hier ausdrücklich erlaubt: Formate kommen oft Monate früher im
  englischen Raum an.
- **2 bis 4 übergroße:** viel größere Accounts, nur fürs Format, nie für
  Rhythmus oder Ton.

Bitte ihn auch, seine eigene **Gespeichert-Sammlung** zu öffnen. Das ist der
schnellste und relevanteste Bestand, den es gibt, und er ist schon nach seinem
Geschmack gefiltert.

## Schritt 2: schauen gehen

Nutze das Browser-Werkzeug, das diese Sitzung tatsächlich hat: einen
eingebauten Browser, eine Erweiterung im Chrome des Nutzers, oder Computer
Use. Es gibt dafür keine Schnittstelle, und es braucht keine, weil die Menge
klein genug zum Lesen ist.

**Regeln, die nicht verhandelbar sind:**

- **Nie im Namen des Nutzers bei Instagram anmelden und nie nach einem
  Passwort fragen.** Braucht eine Seite eine Anmeldung, ist der Nutzer derjenige,
  der schon angemeldet ist. Seinen Browser mit ihm zusammen steuern, oder ihn
  bitten, Inhalte einzufügen.
- **Das ist Lesen, kein Scrapen.** Zehn Accounts, je ein Dutzend Reels, in
  menschlichem Tempo. Automatisiertes Sammeln in Menge verstößt gegen Instagrams
  Nutzungsbedingungen und führt zu gesperrten Aktionen. Keinen Crawler bauen,
  keinen Scraping-Dienst nutzen, das nicht im Hintergrund in Schleife laufen
  lassen.
- **Die Formel übernehmen, nie das Video.** Die Hook-Form, den Aufbau, die
  Länge, das Schnittmuster. Nicht ihr Skript, nicht ihre Stimme, nicht ihren
  Schnitt. Jede Zeile in der Swipe-Datei dem Account zuordnen, von dem sie kommt.

**Was pro Reel festgehalten wird**, in den Worten des Creators:

| Feld | Hinweis |
| --- | --- |
| account | Handle |
| followers | aus dem Profil |
| median | die letzten 12 Reels überfliegen und die mittlere Aufrufzahl nehmen |
| views | dieses Reel |
| hook | die erste Zeile, gesprochen oder auf dem Bildschirm, wörtlich, auch mit schlechter Grammatik |
| Bildschirm | die erste Textkarte, falls anders |
| Länge | Sekunden |
| Aufruf | worum am Ende gebeten wurde |

Der Median ist das Wichtige. Ohne ihn sortierst du wieder nach Followerzahl,
und genau dagegen gibt es diesen Skill.

**Wenn Instagram nicht genug zeigt:** Dieselbe Hook-Grammatik läuft auf
YouTube Shorts, wo Aufrufzahlen und Transkripte öffentlich sind und keine
Anmeldung nötig ist. Das ist ein legitimer zweiter Bestand, und der
gesprochene Hook ist leichter zu bekommen:

```bash
# Aufrufzahlen der Shorts eines Kanals
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@HANDLE/shorts" > kanal.json

# die gesprochene erste Zeile eines Shorts, aus den automatischen Untertiteln
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "de.*" \
  --sub-format json3 -o hook "https://www.youtube.com/watch?v=VIDEO_ID"
```

Nimm jedes Untertitel-Wort mit Zeitmarke unter 3,0 Sekunden. Das ist der Hook,
wie er gesagt wurde, nicht wie er geschrieben wurde. Für englische Kanäle
`--sub-langs "en.*"`. (`yt_dlp` muss installiert sein und braucht
Internetzugang; fehlt beides, bleib bei Instagram und lass den Nutzer einfügen.)

## Schritt 3: sortieren

Eine tabulatorgetrennte Datei mit Kopfzeile füllen und das Skript laufen
lassen. Englische oder deutsche Spaltennamen gehen beide:

```
account	followers	median	views	hook
@jemand	48000	11000	412000	Keiner sagt dir, dass deine ersten 30 Reels floppen werden
```

```bash
python3 swipe.py gesammelt.tsv --out ~/.claude/instagram/swipe.md
```

Es rechnet das Ausreißer-Vielfache aus, benennt die Hook-Formel mit denselben
26 Formeln, aus denen `/ig-reel` schreibt, bewertet jeden Hook mit
`hookscore.py` und zeigt, was das obere Drittel vom unteren trennt. Deutsche
Hooks werden mit den deutschen Mustern erkannt, englische Hooks aus
Nachbar-Nischen mit den englischen Originalen.

## Schritt 4: sagen, was es bedeutet, vorsichtig

Drei Dinge berichten, nicht mehr:

1. **Welche Formeln im oberen Drittel überrepräsentiert sind**, mit Zahlen.
   Zwei Formeln, die je viermal über sechs Accounts auftauchen, sind ein
   Befund. Eine, die zweimal auftaucht, nicht.
2. **Was das obere Drittel strukturell gemeinsam hat**, das dem unteren fehlt:
   Hook-Länge, ob die Auflösung visuell ist, ob sich das erste Bild bewegt, wo
   der Aufruf sitzt.
3. **Die nicht zugeordneten Zeilen.** Jeder Hook, den das Skript nicht benennen
   konnte, ist entweder Rauschen oder eine Formel, die noch nicht in
   `hooks.json` steht. Lies sie von Hand. Das ist die wertvollste Spalte der
   Ausgabe, und deshalb zeigt das Skript ihre Zahl.

Dann die Stichprobengröße und die Sicherheit in klaren Worten nennen. Vierzig
Reels über sechs Accounts tragen eine Aussage. Zwölf nicht, und das zu sagen
ist der Unterschied zwischen Recherche und Horoskop.

## Schritt 5: daraus etwas zum Drehen machen

Für die drei besten Formeln **die Version des Nutzers** schreiben: seine eigene
Geschichte, seine eigene Zahl, in der Form, die gerade funktioniert. Jede an
`/ig-reel` weitergeben, mit schon gewählter Formel-Nummer. Kommt die Formel von
einem englischen Account, den Hook direkt auf Deutsch schreiben, nie Wort für
Wort übersetzen.

Gib nie „mach ein Reel wie dieses“ zurück. Gib eine Hook-Zeile zurück, die er
morgen sagen könnte.

### Die Umbau-Regel: Gerüst behalten, Reizwörter tauschen

Bei einem Ausreißer-Hook hat der Beleg das **Gerüst** bestätigt, nicht die
einzelnen Wörter. Also bleibt beim Umbau fest:

- die Formel und die Reihenfolge der Satzteile,
- die Genauigkeit: eine Zahl bleibt eine Zahl, und zwar **eine echte des
  Nutzers**,
- Länge und Rhythmus, ungefähr gleich viele Silben,
- die Spannung und wo sie sich auflöst: Bleibt sie im Original offen, bleibt
  sie offen,
- die Perspektive: du, ich, wir.

Getauscht werden nur die Wörter, die das Gefühl tragen: das Verb, die
Verstärkung, das Substantiv mit der Ladung. Nimm Ersatz aus den anderen
Ausreißer-Hooks derselben Swipe-Datei, nicht aus einem Synonymwörterbuch.

```
Ausreißer:  „Keiner sagt dir, dass deine ersten 30 Reels floppen werden“
  gut       „Keiner sagt dir, dass deine ersten 20 Angebote verlieren müssen“
            Gerüst gleich, Zahl echt, Reizwort getauscht
  schlecht  „Viele Selbstständige verlieren am Anfang Angebote“
            Gerüst weg, Spannung weg, klingt nach Ratgeber
  schlecht  „Keiner sagt dir, dass deine ersten 30 Reels floppen werden“
            wörtlich übernommen: fremde Zeile, und Instagram drückt Kopien
```

Schreib zu jedem der drei besten Ausreißer zwei bis drei Umbauten, lass sie
durch `hookscore.py` laufen und gib die besten an `/ig-reel` weiter. Einen Hook,
der kein Ausreißer war, baust du nicht um: Das würde nur eine schwache Idee
neu anstreichen.

## Karussell-Modus

Dieselbe Idee, ein anderes Format. Nutzen, wenn der Nutzer Karussells plant
oder fragt, welche Karussells in seiner Nische laufen. Die Regeln aus Schritt 2
gelten unverändert: lesen, nicht scrapen, nie anmelden, die Struktur übernehmen,
nie die Folien.

**Was sich ändert:**

- **Die Kennzahl.** Bei Karussells zeigt Instagram öffentlich keine Aufrufe.
  Nimm **Likes plus Kommentare** des Karussells und teile durch den Median
  derselben Summe über die letzten 12 Karussells dieses Accounts. Über 3x ist
  ein Signal, wie bei Reels. Gemischt mit Reels vergleichen geht nicht: Reels
  bekommen anders Reichweite.
- **Was festgehalten wird.** Statt `hook` die Zeile auf Folie 1, wörtlich. Dazu
  die Folienzahl und, für die drei besten, jede Folie und die Caption, als
  Screenshot vom Nutzer oder abgeschrieben.
- **Die Datei.** Für Karussells eine eigene Tabelle und eine eigene Ausgabe,
  damit sich die Zahlen nicht mit den Reel-Aufrufen mischen. Die Spalte
  `views` enthält hier Likes plus Kommentare, `median` den Median dieser Summe:

```
account	followers	median	views	hook
@jemand	12000	340	1450	5 Fehler, die dich jedes Angebot kosten
```

```bash
python3 swipe.py karussells.tsv --out ~/.claude/instagram/swipe-karussell.md
```

Das Skript benennt die Hook-Formel von Folie 1 wie bei Reels. In der Ausgabe
steht weiter „Reels“ und die Zahl in der Aufrufe-Spalte; sag dem Nutzer, dass es
hier Karussells sind und die Zahl Likes plus Kommentare ist.

**Den Aufbau herausziehen.** Für jedes der drei besten Karussells jede Folie
benennen nach ihrer Aufgabe: Hook, Einlösung, Beleg, Schritt, Zusammenfassung,
Aufruf. Dann festhalten:

- was Folie 1 zum Anhalten bringt: Behauptung, Zahl, Gegensatz, Frage,
- wo der Beleg sitzt und welcher Art er ist: Ergebnis, Screenshot, Zahl,
- welche Folie man speichert, und warum,
- wo der Aufruf sitzt und wofür,
- Folienzahl und Lesetakt: eine Idee pro Folie oder nicht.

Am Ende **den Aufbau als nummerierte Liste von Folien-Aufgaben, ohne ein
einziges Themenwort**:

```
AUFBAU  (aus @konto_b, 7,8x)
  1 Hook: Zahl + Verlust
  2 Einlösung: das Ergebnis vorweg
  3 Schritt 1
  4 Schritt 2
  5 Schritt 3
  6 Beleg: Screenshot vorher/nachher
  7 Zusammenfassung zum Speichern
  8 Aufruf: speichern
```

Diesen Aufbau mit Thema, Zielgruppe und Aufruf des Nutzers an `/ig-carousel`
übergeben. Jede Folien-Aufgabe bleibt, jedes Wort ist neu und in der Stimme
aus `voice.md`. Folie 1 bekommt die Umbau-Regel von oben.

## Ausgabe

```
SWIPE  ·  38 Reels  ·  7 Accounts  ·  Basis: Account-Median

AUSREISSER (über 3x)
  38,4x  Hook 86  #3  Das sagt dir keiner  @konto_a    412.000  (Median 10.700)
  11,2x  Hook 79  #9  Klau das             @konto_c    180.000  (Median 16.100)
  ...

WAS ÜBERREPRÄSENTIERT IST
  #3 Das sagt dir keiner   x5 im oberen Drittel, 0 im unteren
  #2 Negativ-Befehl        x4
  Median Hook-Länge        8 Wörter oben, 19 unten

NICHT ZUGEORDNET (6)
  Zwei davon haben dieselbe Form, und die steht nicht in hooks.json: ein Hook,
  der mit dem laut vorgelesenen Kommentar eines anderen anfängt. Lohnt sich
  aufzunehmen.

DEINE VERSION
  #3  „Keiner sagt dir, dass die ersten 20 Angebote verlieren sollen.“
  ...
```

Die Swipe-Datei kommt als `swipe.md` in den Instagram-Ordner. `/ig-reel` und
`/ig-plan` lesen sie beide, und genau darum geht es: Nach dem ersten Lauf
arbeitet der Rest des Pakets mit dem eigenen Beleg des Nutzers statt mit
Standards.

Dieser Skill postet, folgt, liked und schreibt nichts. Er liest.

---

Umbau-Regel und Karussell-Modus gehen auf die Skills „hook-mining“ und
„viral-carousel“ aus Ootto-AI/claude-content-skills (MIT) zurück, für dieses
Paket neu auf Deutsch geschrieben und an die Lese-statt-Scrapen-Regeln oben
angepasst.
