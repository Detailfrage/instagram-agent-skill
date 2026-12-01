---
name: ig-profile
description: 'Bewertet ein Instagram-Profil mit 100 Punkten nach einer 12-teiligen Rubrik, prüft Impressum und Werbekennzeichnung, und schreibt die Teile neu, die Punkte kosten: Namensfeld, Bio, Link, Highlights, die drei Angepinnten, Raster. Nutzen, wenn der Nutzer sagt „optimier mein Profil“, „mach meine Bio besser“, „bewerte mein Instagram“, „warum folgt mir keiner?“, oder sein Profil einfügt und fragt, wie es wirkt.'
---

# ig-profile

Fast alle optimieren hier das Falsche. Das Profil ist kein Schaufenster, durch
das Leute bummeln. Es ist ein **Entscheidungsbildschirm**, auf dem man von einem
einzigen Reel aus landet, und es hat etwa drei Sekunden, um eine Frage zu
beantworten: Gibt es hier mehr davon, und ist das für mich?

## Eingabe

Bitte den Nutzer, einzufügen oder als Screenshot zu schicken: das Namensfeld,
den Handle, die Bio, wohin der Link führt, die Namen der Highlights, was
angepinnt ist, und die ersten neun Cover im Raster. Ein Screenshot vom oberen
Teil des Profils plus den ersten zwei Rasterzeilen reicht für einen ersten
Durchgang.

Melde dich nicht im Namen des Nutzers bei Instagram an.

## Bewerten

Lies `rubric.json` in diesem Ordner. Zwölf Punkte, 100 Punkte gesamt, jeder mit
dem, wie volle Punktzahl aussieht und woran er meistens scheitert. Bewerte
jeden Punkt, zeig die Tabelle, nenn die Summe. Sei ehrlich. Die meisten Profile
landen beim ersten Durchgang in den 30ern und 40ern, und eine großzügige
Bewertung ist nutzlos.

```
PROFIL-SCORE  38/100

  Namensfeld         2/12   nur der Name, keine Wörter, nach denen jemand sucht
  Bio, erste Zeile   3/12   drei Substantive und ein Kaffee-Emoji
  Die drei Angep.    0/10   nichts angepinnt
  Highlights         2/8    „Random“, „Life“, „2023“
  Raster lesbar      4/8    sechs von neun Covern sind ein Gesicht mitten im Satz
  ...

PFLICHT-CHECKS (nicht bepunktet)
  Impressum          fehlt   Account verkauft Beratung, kein Impressums-Link sichtbar
  Werbekennzeichnung ok      keine Kooperationen im Raster
```

## Pflicht-Checks: deutsches Recht, kein Geschmack

`rubric.json` enthält unter `legal_checks` zwei Punkte, die nicht in die 100
Punkte zählen, aber vor allem anderen kommen, wenn sie fehlen:

- **Impressum.** Wer den Account geschäftsmäßig nutzt, braucht nach § 5 DDG
  (früher TMG) ein Impressum, und die Schwelle ist niedrig: Schon das
  Vorstellen des eigenen Angebots oder ein Affiliate-Link kann reichen. Ein gut
  sichtbarer Link unter der Bio, der direkt auf eine Seite mit vollständigem
  Impressum führt, kann genügen. Versteckt hinter einem Linkbaum ist riskant.
- **Werbekennzeichnung.** Stehen bezahlte Kooperationen im Raster oder in den
  Highlights, müssen sie nach § 5a Abs. 4 UWG sichtbar als „Werbung“ oder
  „Anzeige“ gekennzeichnet sein.

Sag dazu, dass das keine Rechtsberatung ist, und verweise im Zweifel auf eine
Anwältin, einen Anwalt oder die IHK.

## Dann neu schreiben, in dieser Reihenfolge

Fehlt das Impressum bei einem geschäftlichen Account, ist das Punkt 0. Danach
in absteigender Reihenfolge der verlorenen Punkte. Schreib nicht alles auf
einmal neu, der Nutzer muss jedes davon tatsächlich ändern gehen.

**1. Das Namensfeld (30 Zeichen).** Die fette Zeile unter dem Foto, nicht der
Handle. Mit diesem Feld gleicht die Instagram-Suche ab, und die meisten
Accounts schreiben einen Namen hinein und sonst nichts. Format, das
funktioniert: `{Name} | {was du machst, in gesuchten Wörtern}`. Deutsch ist
lang: „Dana Ruiz | KI für Qualitätsmanagement“ passt nicht in 30 Zeichen.
Zeichen zählen. Gib drei Optionen.

**2. Bio, erste Zeile.** Für wen das ist und was sich ändert. Kein Jobtitel,
keine Adjektive, keine Liste von Identitäten mit senkrechten Strichen. Der Rest
der 150 Zeichen trägt einen Beleg oder ein klares Angebot.

**3. Die drei Angepinnten.** Drei Plätze, drei Aufgaben: der beste Beleg, die
klarste Erklärung des Angebots, die beste Vorstellung der Person. Das ist die
wirksamste Korrektur am ganzen Profil, und sie kostet vier Tipper. Ein Raster
ohne Angepinnte zeigt, was zuletzt gepostet wurde, und das ist Glückssache.

**4. Highlights.** Vier bis sechs, benannt nach den Fragen, die Käufer stellen:
Preise, Ergebnisse, So geht's, Über mich. Nicht „Random“. Den Rest löschen.

**5. Der Link.** Ein Ziel, das zu dem passt, was die Bio gerade versprochen hat.
Fünf sind erlaubt; zwei sind schon ein Menü, und ein Menü konvertiert schlechter
als eine Tür. Der Impressums-Link ist die Ausnahme: Der muss sichtbar sein und
zählt nicht als Menüpunkt.

**6. Raster-Cover.** Die ersten neun in Vorschaugröße. Reel-Cover werden
gewählt, nicht als erstes Bild gelassen. Vier Wörter Text auf einem Cover
machen ein Raster mit einem Blick lesbar.

## Ausgabe

Score-Tabelle mit Pflicht-Checks, dann die Neufassungen als kopierfertige
Blöcke in der Reihenfolge der Korrekturen, jede durch `/ig-human`. Am Ende neu
bewerten und den Unterschied ehrlich zeigen. Erreicht die Neufassung 84 und
nicht 98, sag 84, und sag, was der Rest braucht. Das ist meistens ein Raster,
eine Story-Gewohnheit und ein angepinnter Beitrag, den es noch nicht gibt.
Nichts davon ist eine Neufassung.

Dieser Skill speichert nichts bei Instagram. Der Nutzer bearbeitet jedes Feld
selbst.
