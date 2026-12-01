# Der Instagram-Agent-Skill, deutsche Fassung

Dreizehn Claude-Skills, die einen Instagram-Account betreiben, komplett auf
Deutsch: Anleitungen, Beispiele, Wortlisten und Prüfwerkzeuge. Kostenlos, MIT,
keine Anmeldung, kein API-Schlüssel, nichts zu verbinden.

Einer schreibt deine Reels aus 26 Hook-Formeln und bewertet den Hook, bevor du
einen Take daran verschwendest. Einer findet die Reels, die in deiner Nische
gerade wirklich funktionieren, und sortiert sie danach, wie weit jedes seinen
eigenen Account übertroffen hat. Einer schreibt die Caption und zeigt dir genau,
was der Feed vor dem „… mehr“ anzeigt. Einer bewertet dein Profil mit 100
Punkten, prüft Impressum und Werbekennzeichnung und schreibt neu, was Punkte
kostet. Einer plant die Woche.

Und einer ist der Humanizer, und der ist der Grund, warum der Rest brauchbar
ist. Er entfernt Gedankenstriche, KI-Floskeln und unsichtbare
Wasserzeichen-Zeichen aus einem Entwurf und bewertet, was übrig bleibt, mit
fünf Prüfungen, bevor du ihn überhaupt siehst.

**Nichts wird gepostet, bevor du ja sagst.** Diese Skills schreiben. Du postest.

Diese Fassung ist eine deutsche Bearbeitung des englischen Originals von Jake
Schincariol ([instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)).
Was für Deutsch geändert wurde, steht unten unter „Was die deutsche Fassung
anders macht“.

## Installieren

Diese Fassung kommt als `.plugin`-Datei. In Claude die Datei öffnen und in der
Vorschau auf den Installieren-Button klicken.

In Claude Code: den Ordner entpacken und die Skills kopieren.

```bash
cp -r skills/ig-* ~/.claude/skills/
```

Ohne Claude Code? Füg eine einzelne `SKILL.md` oben in einen Chat ein, dann
läuft sie als Modus. Dann fehlen dir die Python-Werkzeuge, und die sind der
größte Teil von `/ig-reel` und `/ig-human`, aber der Rest funktioniert.

Danach zehn Minuten in `templates/voice.md` stecken. Kopier sie nach
`~/.claude/instagram/voice.md` und füll sie aus, oder schick Claude drei
eigene Reels und sag „schreib meine voice.md daraus“. Jeder Skill liest diese
Datei. Bleibt `~/.claude/instagram/` in deiner Umgebung nicht von Sitzung zu
Sitzung erhalten, leg den Ordner dorthin, wo er bleibt (verbundener Ordner,
Google Drive), und sag Claude einmal, wo er liegt.

## Die dreizehn

| Befehl | was er macht |
| --- | --- |
| `/ig-reel` | Eine Idee zu einem Reel. Erst das [Ziel](skills/ig-reel/ziele.md), dann drei Hooks aus [26 Formeln](skills/ig-reel/hooks.json), bewertet im Text und [im Bild](skills/ig-reel/erste-drei-sekunden.md), dann Skript, Bildschirmtext und Taktplan mit Zeitmarken. |
| `/ig-viral` | Findet Reels und Karussells, die in deiner Nische funktionieren, sortiert nach Vielfachem über dem Median jedes Accounts, benennt die Formel, schreibt die Swipe-Datei und baut eigene Hooks auf dem bewährten Gerüst. |
| `/ig-caption` | Die Caption, geprüft. Zeigt dir die 125 Zeichen, die der Feed vor dem Tippen wirklich zeigt, und prüft die Werbekennzeichnung. |
| `/ig-carousel` | Karussells. Das Cover, das zum Wischen bringt, Folientext und die 1080x1350-Dateien. |
| `/ig-story` | Die tägliche Story-Abfolge, welcher Sticker welche Aufgabe hat, und der DM-Trichter, bei dem sie sich zuerst bewegen. |
| `/ig-profile` | Bewertet dein Profil nach einer [12-teiligen Rubrik](skills/ig-profile/rubric.json) mit 100 Punkten, prüft Impressum und Werbekennzeichnung, schreibt in der richtigen Reihenfolge neu. |
| `/ig-plan` | Die Woche. Was gepostet wird, welches Format, wann, und die 10 Accounts für die Engagement-Runde. |
| `/ig-human` | Der Humanizer. Zwei Skripte, die wirklich laufen, mit deutscher Floskel-Liste. |
| `/ig-comment` | Kommentare unter fremden Beiträgen. Neun Typen, gewählt nach dem, was der Beitrag ist. Nie „🔥🔥🔥“. |
| `/ig-reply` | Der Thread unter deinem eigenen Beitrag. Sortiert in Keyword / Interessent / Substanz / Frage / Zuspruch / Rauschen und schreibt in dieser Reihenfolge. |
| `/ig-dm` | Die Keyword-Lieferung, die erste Nachricht, der Kooperations-Pitch und die zwei Nachfassungen. Zwei. |
| `/ig-repurpose` | Ein Video, ein Podcast oder ein Newsletter zu einer Woche Reels und Karussells, die jeweils allein stehen. |
| `/ig-audit` | Nachbetrachtung dessen, was du schon gepostet hast. Sortiert nach Ausreißer-Vielfachem und Teilen pro Reichweite, nicht nach Aufrufen, misst jedes Reel an seinem Ziel und diagnostiziert Flops an den ersten drei Sekunden. |

## Die Werkzeuge, die wirklich laufen

Keine Abhängigkeiten, kein Netzwerk, nichts wird hochgeladen. Sie laufen auf
deinem Rechner, mit deinem Text. Alle Beispiel-Ausgaben unten sind echte
Ausgaben dieser Fassung.

### Hooks

```bash
python3 hookscore.py hooks.txt              # Optionen sortieren
python3 beats.py skript.txt --target 30     # timen, bevor du drehst
```

```
HOOK-RANKING
==============================================================================
->  87.0 STARK    Keiner sagt dir, dass deine ersten 30 Reels floppen werden.
        schwächste: KONKRETHEIT (75)
    84.4 STARK    18.000 Euro hat mich eine fehlende Vertragsklausel gekostet.
        schwächste: ANSPRACHE (70)
    53.0 OK       Hör auf zu scrollen, wenn du 2026 auf Instagram wachsen w...
        schwächste: SPANNUNG (70)
        K.-o.-Grund: Startet mit „hör auf zu scrollen“. Wer um Aufmerksamkeit
                     bittet, beweist, dass er sie nicht verdient hat.
        K.-o.-Grund: Emoji im Hook.
     8.2 SCHWACH  Hey Leute, heute wollte ich mal über Content-Strategie re...
        schwächste: GEWICHT VORN (0)
        K.-o.-Grund: Begrüßung. Niemand ist in den Feed gekommen, um begrüßt
                     zu werden.
```

`beats.py` schätzt, wie lange jede Zeile gesprochen dauert, stapelt sie zu
Zeitmarken und markiert die vier Dinge, die ein Reel im Schnitt umbringen: einen
Hook über drei Sekunden, einen Takt, der lang genug ist, dass Leute gehen,
eine Strecke von Zeilen ohne etwas Konkretes, und keinen Loop zurück zur
ersten Zeile.

```
TAKTPLAN  ·  61 Wörter  ·  ~24.4 s bei 150 wpm  ·  Ziel 30 s
========================================================================
  0:00.0   3.2s  HOOK    18.000 Euro hat mich eine fehlende Klausel gekostet.
                         ^ Hook dauert 3.2 s, über der 3-s-Marke
  0:03.2  11.6s  MITTE   Hier ist die genaue Klausel, die jetzt in jedem ...
                         ^ 11.6 s auf einem Takt
  0:14.8   3.2s          Paragraf 4. Zahlung bei Lieferung, nicht bei Freigabe.
  0:18.0   3.2s          Freigabe ist ein Gefühl. Lieferung ist ein Datum.
  0:21.2   3.2s  CTA     Diese eine Zeile ist mir 18.000 Euro wert.
------------------------------------------------------------------------
  - Takt 1 braucht 3.2 s. Kürze ihn auf höchstens 7 Wörter, sonst landet der
    Hook, nachdem die Entscheidung gefallen ist.
  - Takt 2 läuft über 4 s. Teil die Zeile oder wechsle innerhalb des Takts
    das Bild. Ein starres Bild ist der Moment, in dem Leute gehen.
  - Loop: Der letzte Takt wiederholt „18.000, euro“ aus dem Hook. Zweite
    Wiedergaben sind geschenkte Reichweite.
  - 5.6 s unter dem Ziel. Entweder 14 Wörter dazu oder kurz drehen. Kurz ist
    meistens richtig.
```

### Die Caption

```bash
python3 caption.py caption.txt --keywords "Angebot schreiben,Angebotsvorlage"
python3 caption.py caption.txt --werbung    # bezahlte Kooperation
```

Instagram zeigt im Feed etwa 125 Zeichen einer Caption und versteckt den Rest
hinter einem Tippen. Fast jede Caption, die scheitert, scheitert dort. Also
zeigt das Skript zuerst genau dieses Fenster als Kasten, so wie ein Fremder
beim Scrollen es liest. Es setzt die aktuelle Hashtag-Grenze durch, **fünf pro
Beitrag**, seit Dezember 2025, erkennt Begrüßungen in der ersten Zeile, und
warnt, wenn eine Caption nach Kooperation aussieht (Rabattcode, #ad,
Partnerschaft), aber „Werbung“ oder „Anzeige“ fehlt.

### Der Humanizer

```bash
python3 humanize.py entwurf.txt --report    # bereinigen, jede Änderung zeigen
python3 detect.py entwurf.txt                # bewerten, fünf Prüfungen
python3 detect.py vorher.txt nachher.txt     # den Unterschied belegen
```

**Was automatisch rausgeht:** unsichtbare Zeichen, typografische Zeichen
(Geviertstriche, „deutsche“ und »französische« Anführungszeichen) und eine
deutsche Floskel-Liste: „In der heutigen schnelllebigen Welt“, „Lass uns
eintauchen“, „Gamechanger“, „Mehrwert“, „nahtlos“, „maßgeschneidert“, „aufs
nächste Level“, „darüber hinaus“, „zweifellos“, „der Schlüssel zum Erfolg“ und
weitere. Sie liegt in [`slop.json`](skills/ig-human/slop.json) und ist zum
Bearbeiten da.

Der Ersatz bleibt grammatisch: Adjektive nehmen ihre Endung mit („nahtlosen“
wird „reibungslosen“), Substantive werden durch Wörter mit gleichem Genus
ersetzt („ein Gamechanger“ wird „ein Durchbruch“), und Verbindungswörter am
Satzanfang werden ersetzt statt gelöscht, weil Deutsch das Verb an zweiter
Stelle braucht.

**Was markiert statt behoben wird:** „Nicht nur X, sondern auch Y“, „Es ist
wichtig zu beachten, dass …“ (nach „dass“ steht das Verb am Ende, Löschen allein
macht den Satz kaputt), „In einer Welt, in der …“, Dreier-Aufzählungen, die
Video-Vorrede, Emoji-Listen, Hashtag-Wände, Reflex-Köder, „Ich hoffe, das
hilft!“. Einen Satz umzubauen braucht Urteilsvermögen.

Ein absichtlich schlechter KI-Text fällt mit 24,3 durch (AUFFÄLLIG). Nach
`humanize.py`, mit den markierten Strukturen noch nicht umgeschrieben, steht er
bei 40,2. Den Rest bringen nur das Umschreiben und echte Zahlen. Zwei
natürlich geschriebene deutsche Captions bestehen mit 83,7 und 78,5.

### Die Swipe-Datei

```bash
python3 swipe.py gesammelt.tsv --out ~/.claude/instagram/swipe.md
```

Rohe Aufrufe sind kein Beleg. `swipe.py` sortiert nach dem Vielfachen über dem
eigenen Median jedes Accounts, benennt die Hook-Formel (deutsche Hooks mit den
deutschen Mustern, englische mit den englischen) und zeigt, was das obere
Drittel vom unteren trennt.

```
SWIPE-DATEI  ·  4 Reels  ·  4 Accounts  ·  Basis: Account-Median
==============================================================================
    20.0x  Hook  87  #3  Das sagt dir keiner      @a                 160.000
           „Keiner sagt dir, dass deine ersten 30 Reels floppen werden.“
    20.0x  Hook  87  #3  Das sagt dir keiner      @d                  30.000
           „Nobody tells you your first 30 reels are supposed to flop.“
    15.0x  Hook  84  #1  Kosten-Geständnis        @c                 300.000
           „18.000 Euro hat mich eine fehlende Klausel gekostet.“
     3.0x  Hook   0  -   nicht zugeordnet         @b                   9.000
           „Hey Leute, heute zeige ich euch meinen Workflow.“
```

## Was die deutsche Fassung anders macht

- **Umlaute.** Das Original zerlegte „fünf“ in zwei Wörter. Alle Werkzeuge
  zählen jetzt Unicode-Buchstaben.
- **Großschreibung.** Das Original zählte jedes großgeschriebene Wort mitten im
  Satz als Namen, also als konkret. Deutsch schreibt jedes Substantiv groß.
  Konkret ist hier: Zahlen, Zahlwörter, Preise, Monate, Marken, Wörter wie
  ChatGPT oder LinkedIn, @Handles.
- **Wortlisten.** Spannungswörter, schwache Einstiege, Imperative, Ansprache
  (du und Sie), Geldwörter, Umgangssprache, alle deutsch, in
  [`lang_de.py`](skills/ig-reel/lang_de.py) zum Erweitern.
- **26 Hook-Formeln auf Deutsch**, mit deutschen Vorlagen, Beispielen,
  Bildschirmtexten und Erkennungsmustern. Die englischen Originale stehen in
  derselben Datei unter `en`, damit `/ig-viral` auch englische Accounts aus
  Nachbar-Nischen auswerten kann.
- **Sprechtempo 150 statt 165 Wörter pro Minute**, weil deutsche Wörter länger
  sind. Das ist ein Startwert; miss dein eigenes Tempo einmal.
- **Deutsches Recht.** Impressumspflicht (§ 5 DDG) und Werbekennzeichnung
  (§ 5a Abs. 4 UWG) in `/ig-profile`, `/ig-caption`, `/ig-story`,
  `/ig-carousel` und `/ig-dm`, dazu eine `--werbung`-Prüfung im Caption-Prüfer.
  Keine Rechtsberatung.
- **Fehlerbehebungen im Original:** Schwache Einstiege wurden als Wortanfang
  erkannt, also galt jeder Hook mit „You…“ als Einstieg „yo“ und jeder mit
  „Software…“ als „so“. Jetzt nur noch ganze Wörter. Der Caption-Prüfer erkennt
  jetzt Begrüßungen in der ersten Zeile, die die Anleitung schon immer verboten
  hat.

Englisch funktioniert weiter als stille Option: `--lang en` bei `hookscore.py`,
`beats.py` und `detect.py`, `--lexicon slop_en.json` beim Humanizer.

## Was gemessen wurde, und was nicht

**Im Original:** Der Autor hat den Hook-Bewerter an 74 echten englischen
Kurzvideo-Hooks getestet, den ersten drei Sekunden der jeweils acht besten und
acht schlechtesten Shorts von fünf Kanälen. Ergebnis: Er erkennt schlechte
Hooks gut (AUC 0,83 gegen absichtlich schlecht geschriebene). Er erkennt keine
Gewinner: Die Hits eines guten Creators von seinen Flops zu unterscheiden
gelang mit AUC 0,56, ein Münzwurf wäre 0,50. Der ehrliche Einsatz ist also:
offensichtlich schwache Hooks aussortieren, bevor du drehst, dann deiner
eigenen Retention-Kurve vertrauen.

**In der deutschen Fassung:** Die deutschen Listen wenden dieselben fünf
Prüfungen an und sind **nicht** an deutschen Performance-Daten gemessen.
Geprüft wurde, dass sie gleich urteilen wie das Original: 16 Hooks, jeweils auf
Englisch und in deutscher Übersetzung, bekommen dasselbe Urteil, 23 neu
formulierte deutsche Hooks werden der richtigen Formel zugeordnet, und sieben
typische deutsche Leerlauf-Einstiege werden alle als SCHWACH erkannt. Die
Testsätze stammen aus der Bearbeitung selbst. Das zeigt Gleichbehandlung,
keinen Erfolg auf Instagram.

## Das Kleingedruckte, und das ist der ehrliche Teil

**Diese Skills posten nicht auf Instagram.** Es gibt eine echte Content
Publishing API für professionelle Konten, aber sie braucht eine
Meta-Entwickler-App, eine verknüpfte Seite, ein langlebiges Token und eine
App-Prüfung, und das kann kein Skill liefern. Alles andere, womit Leute Posten,
Kommentieren, Folgen oder DMs automatisieren, ist Browser-Automatisierung oder
ein Drittanbieter-Werkzeug, und beides verstößt gegen
[Instagrams Nutzungsbedingungen](https://help.instagram.com/581066165581870) und
führt zu gesperrten Aktionen. Also endet jeder Skill gleich: ein
kopierfertiger Block, und du postest ihn.

Die eine Ausnahme sind automatische Keyword-Antworten in DMs, die Instagram
über eigene Werkzeuge und zugelassene Partner unterstützt und die nur
auslösen, nachdem jemand zuerst kommentiert hat. `/ig-dm` sagt, wo diese Grenze
liegt.

**`/ig-viral` liest, es scrapt nicht.** Zehn Accounts, je ein Dutzend Reels, in
menschlichem Tempo, mit dir am Steuer deines eigenen Browsers. Es fragt nie nach
deinem Passwort und meldet sich nie als du an.

**Die fünf Erkennungs-Prüfungen sind lokale Faustregeln, keine Detektor-APIs.**
Sie sind nicht GPTZero, Originality, Copyleaks, Winston oder Turnitin, rufen
diese Dienste nicht auf und können deren Urteil nicht versprechen. Niemand kann
dir ehrlich „unerkennbar“ verkaufen.

**Der Durchgang für unsichtbare Zeichen ist echt und eng.** Er entfernt
Nullbreiten- und Formatzeichen, die in generiertem Text landen und Kopieren
überleben. Das ist kein Versprechen, ein kryptografisches Wasserzeichen zu
umgehen.

**Hier wird nichts erfunden.** Keine erfundenen Kennzahlen, Kunden oder
Ergebnisse unter deinem Namen. Braucht ein Entwurf eine Zahl, die du nicht
genannt hast, kommt er mit `{{deine Zahl}}` und einem Hinweis zurück.

**Rechtliche Hinweise sind keine Rechtsberatung.** Impressum und
Werbekennzeichnung sind so beschrieben, wie sie zum Zeitpunkt der Bearbeitung
(Dezember 2026) in öffentlichen Quellen standen. Im Zweifel eine Anwältin, einen
Anwalt oder die IHK fragen.

**Plattform-Zahlen veralten.** Die Hashtag-Grenze ging im Dezember 2025 von 30
auf 5. Widerspricht etwas hier dem, was Instagram tut, wenn du es liest, hat
Instagram recht.

## Dateien

```
skills/ig-reel/hooks.json          26 Hook-Formeln: Vorlage, Beispiel, Bildschirmzeile,
                                   wofür sie gut ist, woran sie scheitert, Erkennungsmuster;
                                   englische Originale unter "en"
skills/ig-reel/lang_de.py          alle deutschen Wortlisten und Regeln, zum Erweitern
skills/ig-reel/hookscore.py        die fünf Hook-Prüfungen
skills/ig-reel/beats.py            Skript zu Taktplan mit Zeitmarken
skills/ig-reel/ziele.md            die vier Ziele: Speichern, Teilen, Folgen, Lead
skills/ig-reel/erste-drei-sekunden.md
                                   acht Prüfpunkte für das Bild bis Sekunde 3
skills/ig-caption/caption.py       Vorschau des Feed-Schnitts und Caption-Prüfer
skills/ig-human/slop.json          deutsche Floskel-Liste, unsichtbare Zeichen, Strukturen
skills/ig-human/slop_en.json       die englische Original-Liste
skills/ig-human/humanize.py        die drei Reinigungs-Durchgänge
skills/ig-human/detect.py          die fünf Erkennungs-Prüfungen
skills/ig-viral/swipe.py           Ausreißer-Sortierung und Formel-Zuordnung
skills/ig-profile/rubric.json      die 100-Punkte-Rubrik plus Pflicht-Checks
templates/voice.md                 dein Stimmprofil. Das zuerst ausfüllen.
```

## Credit

Original von Jake Schincariol, [opusjake.ai](https://opusjake.ai),
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill).
Deutsche Bearbeitung auf Basis von Version 1.0.0.

Ziele, Einstiegs-Prüfung, Umbau-Regel und Karussell-Modus (2.1.0) gehen auf
Ideen aus [claude-content-skills](https://github.com/Ootto-AI/claude-content-skills)
(MIT) zurück, für dieses Paket neu auf Deutsch geschrieben.

## Lizenz

MIT, wie das Original (siehe `LICENSE`). Nimm es, ändere es, nutze es.
