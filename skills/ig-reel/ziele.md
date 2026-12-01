# Ziele: erst wählen, wofür das Reel da ist

Ein Reel kann nicht alles gleichzeitig. Wer gespeichert werden will, baut
anders als wer geteilt werden will. Deshalb steht das Ziel **vor** dem Hook,
und es entscheidet über drei Dinge: welches Gefühl das Reel auslöst, welche
Hook-Formeln in Frage kommen und welcher eine Aufruf am Ende steht.

Ein Ziel pro Reel. Will der Nutzer zwei, sind es zwei Reels.

## Die vier Ziele

| Ziel | Gefühl beim Zuschauer | was ihn dazu bringt | wie das Reel gebaut ist | der Aufruf |
| --- | --- | --- | --- | --- |
| **SPEICHERN** | Erleichterung, „das brauche ich später“ | ein abgeschlossenes, nummeriertes System | Schritte oder eine Liste, die sich auf einem Bild zusammensetzt, sodass ein Standbild alles zeigt. Die Tiefe steht in der Caption. | „Speicher dir das, bevor es weg ist.“ |
| **TEILEN** | Staunen, Empörung, „das muss X sehen“ | etwas, das den Teilenden klug, früh oder im Recht aussehen lässt | mit dem fertigen Ergebnis anfangen, dann zeigen, wie. Oder eine Ungerechtigkeit benennen, die viele betrifft („du zahlst dafür 2.000 €, es geht für 0 €“). | „Schick das jemandem, der das noch von Hand macht.“ |
| **FOLGEN** | „ich will nicht den Anschluss verpassen“, Vorbild | ein sichtbarer Abstand zwischen vorher und nachher, und ein Account, der das regelmäßig liefert | Ergebnis zuerst, eine echte Zahl, die wächst, ein Look, den man nach drei Reels wiedererkennt. Gut als Serie. | „Folg mir, Teil 2 kommt am Donnerstag.“ |
| **LEAD** | Neugier auf etwas Konkretes, das es geschenkt gibt | eine benannte, kostenlose Sache, die man sich mit einem Keyword holt | den Nutzen zeigen, die Sache selbst nicht. Am Ende: Keyword kommentieren, die Sache kommt per DM. | „Kommentier VORLAGE, ich schick sie dir.“ |

Zwei Dinge gelten für alle vier:

- **Teilen hängt am Absender, nicht am Inhalt.** Leute teilen, was über sie
  etwas sagt. Frag deshalb bei TEILEN: Wie sieht jemand aus, der das
  weiterschickt? Klug, früh dran, auf der richtigen Seite? Wenn keine dieser
  Antworten passt, wird es nicht geteilt, egal wie nützlich es ist.
- **Starke Gefühle tragen weiter als ruhige Tipps.** Staunen, Ärger über etwas
  Ungerechtes, Neugier. Aber nur echte: Siehe „Was nicht geht“ unten.

## Welche Hook-Formeln zu welchem Ziel passen

Geh beim Wählen der drei Hooks in `hooks.json` vom Ziel aus. Grobe Richtung:

- **SPEICHERN:** Listen- und Schritt-Formeln, Zeit-Kollaps, „so geht's“.
- **TEILEN:** Geständnisse, „das sagt dir keiner“, Gegenthese, Vorher-nachher
  mit einer Zahl, die überrascht.
- **FOLGEN:** Serien-Einstiege, Ergebnis zuerst, Tag-X-Formate.
- **LEAD:** Klau-das-Formeln, „ich hab dir X gebaut“, Ergebnis mit
  zurückgehaltener Vorlage.

Das ist eine Richtung, keine Tabelle zum Abhaken. Gibt es `swipe.md`, schlägt
der eigene Beleg des Nutzers diese Liste.

## Der aufgeschobene Höhepunkt: warum Leute bis zum Ende schauen

Der stärkste Hebel für Wiedergabezeit: im Hook versprechen, dass etwas kommt,
und es erst am Ende liefern.

1. **Im Hook ankündigen, nicht zeigen.** Sagen, dass etwas Großes kommt und
   wo: „Tag 6 hat alles verändert“, „die fünfte ist die, die wirklich gewirkt
   hat“, „bleib bis zum letzten Schritt“. Der Zuschauer hat jetzt einen
   konkreten Grund zu bleiben.
2. **Eine sichtbare Ziellinie.** Takte nummerieren oder datieren (Tag 1 bis 6,
   Schritt 1 bis 4), damit man jederzeit weiß, wie weit es noch ist. Früher
   abzubrechen fühlt sich dann an wie etwas verlieren.
3. **Jeder Takt legt nach.** Der beste, überraschendste Moment kommt zuletzt,
   nie in der Mitte. Wird die Auflösung in der Mitte verraten, ist die Spannung
   weg, und die Leute gehen.
4. **Wirklich liefern.** Das Ende bringt genau das, was der Hook versprochen
   hat: das Ergebnis, die Zahl, die Vorlage. Danach sofort der eine Aufruf.

In der Form von `SKILL.md` sitzt das Versprechen im HOOK, die Ziellinie im
EINSATZ und die Einlösung in der AUFLÖSUNG.

## Wo die Auflösung liegt

Entscheide vor dem Skript, wo der Zuschauer bekommt, was versprochen wurde:

- **Im Reel:** bei SPEICHERN, TEILEN und FOLGEN fast immer. Der Beweis ist das
  Reel.
- **In Caption oder DM:** bei LEAD. Das Reel zeigt den Nutzen, die Sache selbst
  kommt per DM. Dann muss das Reel trotzdem etwas Vollständiges zeigen, sonst
  fühlt es sich wie eine Falle an.

## Was nicht geht

Jedes Ziel lässt sich mit Tricks erreichen, die kurzfristig wirken und das
Vertrauen kosten. Die bleiben draußen:

- **Kein Versprechen ohne Einlösung.** Ein Hook, der etwas ankündigt, das nie
  kommt, kostet Speichern, Teilen und beim nächsten Reel die Geduld.
- **Keine erfundene Knappheit.** „Nur heute“, „nur noch 3 Plätze“ nur, wenn es
  stimmt.
- **Keine erfundene Empörung.** Eine Ungerechtigkeit benennen ist gut, wenn es
  sie gibt. Eine aufzubauschen ist es nicht.
- **LEAD: Die DM muss kommen.** Wer „kommentier X“ sagt, verschickt X. Sagt der
  Nutzer, dass er das nicht sicher zuverlässig beantworten kann, nimm SPEICHERN
  oder FOLGEN statt LEAD.
- **Keine Zahl, die der Nutzer nicht belegen kann.** Siehe die Regeln in
  `SKILL.md`.

Im Zweifel bei Knappheit, Preisvergleichen oder Countdowns: Ist der Skill
`marketing-psychology:dark-pattern-check` installiert, prüft er, ob das
rechtlich und fair ist.

---

Quelle der Grundidee: der Skill „going-viral“ aus Ootto-AI/claude-content-skills
(MIT), für dieses Paket neu auf Deutsch geschrieben, ohne dessen Kennzahlen
zu übernehmen, die sich nicht prüfen lassen.
