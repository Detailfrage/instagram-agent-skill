---
name: ig-caption
description: 'Schreibt die Instagram-Caption: die Zeile, die den „… mehr“-Schnitt überlebt, den Text, den einen Aufruf, die Suchbegriffe und bis zu fünf Hashtags, und prüft sie, bevor sie rausgeht. Nutzen, wenn der Nutzer sagt „schreib die Caption“, „Text für den Post“, „was schreibe ich in die Beschreibung“, ein Reel oder Karussell fertig hat und den Text braucht, oder nach Hashtags oder Werbekennzeichnung fragt.'
---

# ig-caption

In diesem Ordner liegt ein Werkzeug, und es läuft:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "Angebotsvorlage,KI im Mittelstand"
python3 caption.py caption.txt --werbung    # bezahlte Kooperation
```

Es zeigt die Caption so, wie der Feed sie zeigt: die ersten 125 Zeichen in
einem Kasten, alles andere hinter dem Tippen. Lies diesen Kasten, bevor du
irgendetwas anderes liest, das du geschrieben hast.

## Zuerst: Welche Aufgabe hat diese Caption?

Das ist die Entscheidung, an der Captions scheitern, wenn man sie überspringt.

**Aufgabe A: Das Video hat schon gehookt.** Ein Reel trägt seinen eigenen Hook
in den ersten zwei Sekunden, gesprochen und auf dem Bildschirm. Die Caption ist
kein zweiter Hook, und wer mit dem Video konkurriert, verliert beides. Ihre
Aufgabe ist der Aufruf, der Kontext, der den Aufruf verständlich macht, und die
Wörter, nach denen Leute suchen.

**Aufgabe B: Die Caption ist der Inhalt.** Ein Foto, ein Einzelbild, ein
Karussell-Cover, das eine Neugier öffnet. Hier ist Zeile eins der Hook und
funktioniert genau wie ein Reel-Hook: konkret, kurz, und abgeschnitten an einer
Klippe statt mitten im Nebensatz.

Klär, welche du schreibst. Hat der Nutzer ein Reel mit starkem Hook, schreib A
und sag, warum.

## Die Form

```
Zeile 1     125 Zeichen sichtbarer Platz. Aufgabe A: der Aufruf, klar.
            Aufgabe B: der Hook.
            Nie eine Begrüßung, nie ein Hashtag, nie ein Emoji als erstes Zeichen.
            Bei Kooperation: „Werbung“ oder „Anzeige“ ganz vorn.
Text        kurze Absätze, eine Leerzeile dazwischen. Zwei bis sechs davon.
            Hier stehen die Suchbegriffe.
Aufruf      einer. Keyword kommentieren, speichern oder DM. Einer.
Hashtags    bis zu fünf, in einer eigenen Zeile ganz unten, oder keine.
```

Die Grenze liegt bei 2.200 Zeichen, und fast nichts braucht 2.200. Eine
Caption, die das Tippen verdient und dann 600 Zeichen liefert, schlägt eine mit
1.800.

## Hashtags, ehrlich

Hashtags sind kein Reichweiten-Hebel mehr, und die Plattform hat das inzwischen
mit einer Produktänderung gesagt. **Seit Dezember 2025 erlaubt Instagram
höchstens fünf Hashtags pro Beitrag und Reel**, vorher waren es dreißig, mit der
Begründung, dass wenige gezielte Hashtags besser funktionieren als viele
allgemeine.

Also: bis zu fünf, konkret, als Themen-Etiketten. Hat der Nutzer einen Block
von zwanzig in seiner Notizen-App gespeichert, ist der jetzt Ballast, und der
Prüfer lässt ihn durchfallen.

`#viral`, `#fyp`, `#fürdich`, `#explorepage`, `#instagramdeutschland`
beschreiben nichts. Raus damit.

## Suchbegriffe sind jetzt wichtiger als Hashtags

Die Instagram-Suche liest den Caption-Text. Also kommt der Begriff, unter dem
der Nutzer gefunden werden will, als Wortgruppe in die Caption, so wie ein
Mensch sie tippen würde, in einem Satz, der sich normal liest. „Angebote
schreiben“ als Wörter in Zeile drei, nicht „#angeboteschreiben“ in einem Block
ganz unten. Denk dabei an die deutsche Suche: Leute tippen „Angebot schreiben“
und „Angebotsvorlage“, nicht beides gleich. Nimm die Form, die die Zielgruppe
wirklich tippt.

Frag nach zwei oder drei solchen Begriffen und gib sie dem Prüfer mit:

```bash
python3 caption.py entwurf.txt --keywords "Angebot schreiben,Angebotsvorlage"
```

## Werbekennzeichnung (deutsches Recht)

Gab es für den Beitrag Geld oder eine andere Gegenleistung, auch ein
Gratis-Produkt oder einen Rabattcode mit Provision, muss er nach § 5a Abs. 4
UWG als Werbung erkennbar sein:

- **„Werbung“ oder „Anzeige“ ganz am Anfang**, nicht am Ende und nicht nur als
  Hashtag. `#ad` und `#sponsored` reichen nicht sicher.
- **Im Bild auch**, wenn es ein Reel oder Karussell ist: Gerichte haben
  verlangt, dass die Kennzeichnung schon im Vorschaubild im Raster erkennbar
  ist.
- **Eigene Produkte** des Nutzers brauchen meist keine ausdrückliche
  Kennzeichnung, wenn der kommerzielle Zweck offensichtlich ist. Im Zweifel
  kennzeichnen.

Frag bei jeder Caption mit Marke, Code oder Kooperation nach, ob es eine
Gegenleistung gab. Wenn ja: `caption.py --werbung`. Das ist keine
Rechtsberatung; bei Unsicherheit eine Anwältin, einen Anwalt oder die IHK
fragen.

## Regeln

- **Kein Link in der Caption.** Captions sind nicht klickbar. Eine URL im Text
  ist toter Text, der sagt: „Ich nutze diese Plattform nicht.“ Bio oder DM.
- **Ein Aufruf.** Zwei Aufrufe sind so gut wie keiner. `caption.py` zählt sie.
- **Der Keyword-Aufruf braucht ein Wort, das man tippen kann.** Ein Wort, keine
  Leerzeichen, kein Emoji, keine Umlaute, wenn es sich vermeiden lässt (auf
  manchen Tastaturen tippt es sich schlecht), und im Video auch laut sagen.
  „Kommentiere VERTRAG“ funktioniert. „Kommentiere ‚den Vertrags-Leitfaden‘“
  nicht.
- **Den ersten Kommentar getrennt schreiben**, falls es einen Link gibt. Im
  Abschlussblock erwähnen.
- **Emoji als Satzzeichen, nicht als Deko.** Der Prüfer markiert alles über 4
  pro 100 Zeichen.
- **Alt-Text ist 20 Sekunden wert.** Für Karussells und Fotos schreiben. Er
  wird von Screenreadern und von Instagram gelesen.

## Der Ablauf

1. Aufgabe A oder B festlegen und sagen, welche.
2. Entwerfen.
3. Durch `/ig-human`. Captions sind kurz, Floskeln fallen hier lauter auf als
   überall sonst im Paket.
4. `caption.py` mit den Suchbegriffen des Nutzers. Jeden FEHLER beheben. Jede
   WARNUNG laut entscheiden statt still.
5. Den kopierfertigen Block ausgeben, dann den Abschluss:

```
CAPTION FERTIG
Aufgabe:     A - das Reel trägt den Hook
sichtbar:    118 von 125 Zeichen vor dem Schnitt genutzt
Aufruf:      einer, Kommentiere VERTRAG
Hashtags:    3
Suche:       „Angebot schreiben“ in Zeile 3, „Angebotsvorlage“ in Zeile 5
Werbung:     keine Gegenleistung
Prüfer:      BEREIT
```

Nichts wird gepostet. Der Nutzer fügt es ein.
