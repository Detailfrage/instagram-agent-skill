# Die ersten drei Sekunden im Bild

`hookscore.py` bewertet, was gesagt wird. Diese Datei prüft, was man **sieht**.
Beides zusammen entscheidet, ob jemand bleibt: Der gleiche Satz kann auf
einer starren Karte floppen und mit einem Bild, auf dem etwas passiert,
funktionieren. Die Wörter waren nicht der Unterschied. Das Bild war es.

## Was das ist und was nicht

Faustregeln, keine Messung. Sie stammen aus dem Vergleich von Gewinnern und
Flops eines einzelnen englischsprachigen Accounts aus der KI-Nische. Sie
decken sich mit dem, was über Halten bei 3 Sekunden allgemein bekannt ist,
aber sie sind nicht an deutschen Accounts oder anderen Nischen geprüft. Nutze
sie, um offensichtliche Fehler zu finden: ein leeres erstes Bild, eine Karte,
die sich nicht bewegt, Text, den man ohne Ton nicht versteht. Welcher von zwei
sauberen Einstiegen besser läuft, sagen sie nicht. Das sagt nur die
Retention-Kurve des Nutzers, und die schlägt diese Liste.

## Die acht Prüfpunkte

Jeder Hook wird für Bild 0 bis Sekunde 3 durchgegangen:

1. **Bild 0 bewegt sich schon.** Kein Einblenden aus Schwarz, kein leeres
   Bild, kein Logo, das sich langsam aufbaut.
2. **Bild 0 zeigt etwas, das der Zuschauer sofort erkennt:** sein Problem,
   das Werkzeug, das er kennt, das Ergebnis. Keine abstrakten Hintergründe
   (Tunnel, Weltall, Farbverläufe), die nichts über das Thema sagen.
3. **Das größte Element nimmt mindestens 40 % des Bildes ein** und bewegt
   sich ab Bild 1.
4. **Vor Sekunde 3 passiert etwas, das man nicht übersieht:** eine Zahl
   rattert hoch und rastet ein, etwas setzt sich zusammen, kippt, bricht,
   wird durchgestrichen, ein Vorher springt auf ein Nachher.
5. **Die Kernaussage landet bei etwa 1,2 bis 1,6 Sekunden**, groß, mit
   starkem Kontrast, Wort für Wort im Takt der Stimme. Nicht bei 0 (noch kein
   Grund hinzuschauen), nicht nach 3 (zu spät).
6. **Das erste gesprochene Wort kommt innerhalb von 0,5 Sekunden**, und es
   ist das Thema oder der Zuschauer, kein Füllwort. „Selbstständige:“ statt
   „Also,“.
7. **Es funktioniert ohne Ton.** Bildschirmzeile und Bild allein erzählen die
   Behauptung.
8. **Es geht um den Zuschauer**, sein Konto, sein Geschäft, sein Geld. Nicht
   um den Nutzer selbst, nicht um „KI“ oder „die Zukunft“ allgemein.

Besteht ein Hook nicht alle acht, wird der Einstieg umgebaut, bevor das
Skript weitergeschrieben wird. Nicht der Satz, das Bild.

Ein Punkt, der sich mit den Regeln in `SKILL.md` überschneidet, ist Absicht:
„Bewegung im ersten Bild“ und „Bildschirmzeile ab Bild 1“ stehen dort schon.
Hier werden sie zeitlich genau.

## Der Ablauf von Bild 0 bis Sekunde 3

Die bewährte Reihenfolge ist **Bewegung, Einrasten, Behauptung**: Das bewegte
Element läuft etwa eine Sekunde, rastet ein (die Zahl steht, das Teil sitzt),
und dann springt die eine Zeile auf. So hat das Auge zuerst etwas zu tun und
dann einen Grund zu lesen.

Schreib den Einstieg für jeden der drei Hooks so auf:

```
EINSTIEG  #1 Kosten-Geständnis
  0,0 s  [was zu sehen ist, schon in Bewegung, erkennbar]
  0,5 s  [erstes gesprochenes Wort] …
  1,2 s  [das Ereignis rastet ein] + [Bildschirmzeile, Wort für Wort]
  3,0 s  [Übergang in den Einsatz]
  PRÜFUNG  1 ✓  2 ✓  3 ✓  4 ✗  5 ✓  6 ✓  7 ✓  8 ✓   → 7/8, Punkt 4 fehlt
```

Ist der Nutzer derjenige, der vor der Kamera steht, gilt das genauso: Er ist
schon in Bewegung (geht ins Bild, hält etwas hoch, zeigt auf den Bildschirm),
und die Bildschirmzeile steht ab Bild 1. Ein ruhiges Gesicht, das erst Luft
holt, ist ein starres Bild.

## Muster, die durchfallen

Diese fünf Einstiege lagen bei den Flops vorn. Fällt einer davon auf, gleich
benennen:

- **Abstrakter Hintergrund** ohne etwas, das der Zuschauer kennt.
- **Starre Karte:** das Bild bei 0,5 s und bei 3 s sieht gleich aus.
- **Leeres oder schwarzes Bild 0.**
- **Kleine, blasse Schrift:** dünne Serifenschrift, helle Farben, wenig Kontrast.
- **Thema statt Zuschauer:** „KI verändert alles“, „mein Jahr in Zahlen“.

## Flop-Diagnose an fünf Zeitpunkten

Wenn ein Reel schon gepostet ist und niedrig bei 3 Sekunden hält (siehe
`/ig-audit`), nicht das ganze Video besprechen. Nur fünf Bilder anschauen,
als Screenshot vom Nutzer oder aus dem Video gezogen:

**0 s · 0,5 s · 1 s · 2 s · 3 s**

1. Gegen die acht Prüfpunkte und die fünf Durchfall-Muster halten.
2. Prüfen, ob der Hook das Ziel aus `ziele.md` überhaupt bedient.
3. **Die eine Änderung nennen, die am meisten gebracht hätte.** Eine, nicht
   sieben.
4. Einen neuen Einstieg im Format oben schreiben, der alle acht besteht, und
   die gesprochene Zeile durch `hookscore.py` schicken.

Hält das Reel bei 3 Sekunden gut und verliert danach, liegt es nicht am
Einstieg. Dann ist es die Mitte: `beats.py` und die Regel „mit jedem Takt das
Bild wechseln“.

---

Quelle der Grundidee: der Skill „virality“ aus Ootto-AI/claude-content-skills
(MIT), für dieses Paket neu auf Deutsch geschrieben. Die Beispiele und
Aufrufzahlen des Originals stammen von einem Account und sind hier bewusst
nicht übernommen.
