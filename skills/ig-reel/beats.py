#!/usr/bin/env python3
"""
beats.py - macht aus einem Reel-Skript einen Taktplan mit Zeitmarken, bevor du
es aufnimmst.

Schätzt, wie lange jede Zeile gesprochen dauert, stapelt sie zu Zeitmarken und
markiert die vier Dinge, die ein Reel im Schnitt umbringen: einen Hook, der über
die Drei-Sekunden-Marke läuft, einen Takt, der lang genug ist, dass Zuschauer
gehen, eine Strecke von Zeilen ohne etwas Konkretes, und eine Gesamtlänge, die
nicht zu dem passt, was du vorhattest.

Die Zeiten sind eine Schätzung aus der Wortzahl und einem Sprechtempo in
Wörtern pro Minute. Genau genug, um einen Schnitt zu planen, kein Ersatz für die
Aufnahme. Deutsch ist Standard, mit 150 Wörtern pro Minute als Startwert,
weil deutsche Wörter länger sind. Stopp einmal die Zeit, während du ein Skript
laut vorliest, und gib dein Tempo mit --wpm an.

„Konkret“ heißt auf Deutsch: eine Zahl, ein Preis, ein Monat, eine Marke oder
ein @Handle. Großgeschriebene Wörter zählen nicht automatisch, weil im
Deutschen jedes Substantiv großgeschrieben wird (siehe lang_de.py).

Aufruf
  python3 beats.py skript.txt
  python3 beats.py skript.txt --target 30
  python3 beats.py skript.txt --wpm 140 --target 45
  pbpaste | python3 beats.py -
  python3 beats.py skript.txt --json
  python3 beats.py script.txt --lang en       # englisches Skript, Original-Regeln
"""

import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:                  # lang_de.py auch unter python3 -I finden
    sys.path.insert(0, HERE)
import lang_de as DE                      # noqa: E402

SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_EN_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)
CONCRETE_DE_RE = re.compile(r"[$€]\s?\d|\b\d[\d,.]*\b")
STOPWORDS_EN = {
    "the", "a", "an", "and", "or", "but", "if", "of", "to", "in", "on", "for",
    "with", "that", "this", "it", "is", "are", "was", "were", "be", "been",
    "you", "your", "i", "my", "me", "we", "our", "they", "them", "he", "she",
    "so", "just", "not", "no", "do", "did", "does", "have", "has", "had",
    "will", "can", "at", "as", "by", "from", "out", "up", "off", "one", "all",
}

HOOK_WINDOW = 3.0        # Sekunden. Danach hat der Daumen schon entschieden.
MAX_BEAT = 4.0           # Sekunden auf einer Idee ohne Wechsel im Bild.
ABSTRACT_RUN = 3         # Takte hintereinander ohne etwas Überprüfbares.


def words(text):
    # „18.000 €“ ist gesprochen ein Wort, hier also auch.
    return DE.words(text)


def concrete(text, lang):
    """Wie viele überprüfbare Dinge eine Zeile enthält: Zahlen, Preise, Namen."""
    if lang != "de":
        return len(CONCRETE_EN_RE.findall(text))
    spoken = [w for w in words(text)
              if DE.is_spoken_number(w) or w.lower() in DE.MONEY_WORDS]
    return len(CONCRETE_DE_RE.findall(text)) + len(spoken) + len(DE.proper_markers(text))


def loop_words(first, last, lang):
    """Wörter, die der letzte Takt mit dem Hook teilt. Deutsch beugt, also
    zählen auch gleiche fünf Anfangsbuchstaben: Angebot / Angebote."""
    stop = DE.STOPWORDS if lang == "de" else STOPWORDS_EN
    a = {w.lower() for w in words(first) if w.lower() not in stop}
    b = {w.lower() for w in words(last) if w.lower() not in stop}
    shared = a & b
    if lang == "de":
        shared |= {x for x in a for y in b
                   if len(x) >= 5 and len(y) >= 5 and x[:5] == y[:5]}
    return shared


def pretty(token):
    """Tausenderpunkt für die Anzeige zurücksetzen."""
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1.", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps):
    """Eine Zeile ist ein Takt, außer eine Zeile ist zu lang für einen."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.5:
            beats.append(line)
            continue
        # Langer Absatz: an Satzenden trennen, damit die Zeiten etwas bedeuten.
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=None, target=None, lang="de"):
    lang = DE.resolve_lang(raw, lang)
    wpm = wpm or (DE.DEFAULT_WPM if lang == "de" else 165)
    wps = wpm / 60.0
    beats = split_beats(raw, wps)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "start": round(clock, 2),
            "dur": round(dur, 2),
            "words": n,
            "text": text,
            "concrete": concrete(text, lang),
            "label": "",
            "flags": [],
        })
        clock += dur
    total = clock

    # Die Positionen beschriften, um die ein Reel gebaut ist.
    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= HOOK_WINDOW:
            r["label"] = "HOOK"
    rows[-1]["label"] = "CTA" if rows[-1]["label"] != "HOOK" else "HOOK/CTA"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "MITTE"

    notes = []
    if rows[0]["dur"] > HOOK_WINDOW:
        rows[0]["flags"].append(f"Hook dauert {rows[0]['dur']:.1f} s, über der 3-s-Marke")
        notes.append(f"Takt 1 braucht {rows[0]['dur']:.1f} s. Kürze ihn auf "
                     f"höchstens {int(HOOK_WINDOW * wps)} Wörter, sonst landet der Hook, "
                     "nachdem die Entscheidung gefallen ist.")
    if rows[0]["concrete"] == 0:
        notes.append("Takt 1 hat keine Zahl und keinen Namen. Hooks ohne etwas "
                     "Überprüfbares werden weggewischt.")

    for r in rows:
        if r["dur"] > MAX_BEAT:
            r["flags"].append(f"{r['dur']:.1f} s auf einem Takt")
    long_beats = [r["n"] for r in rows if r["dur"] > MAX_BEAT]
    if long_beats:
        which = (f"Takt {long_beats[0]} läuft" if len(long_beats) == 1 else
                 f"Takte {', '.join(map(str, long_beats))} laufen")
        notes.append(f"{which} über {MAX_BEAT:.0f} s. "
                     "Teil die Zeile oder wechsle innerhalb des Takts das Bild. "
                     "Ein starres Bild ist der Moment, in dem Leute gehen.")

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(f"Takte {start}-{r['n']} enthalten nichts Konkretes. "
                             "Bring in einen davon eine Zahl, einen Namen oder einen Preis.")
        else:
            run, start = 0, None

    # Führt der letzte Satz zurück zum ersten?
    loop = sorted(pretty(w) for w in loop_words(rows[0]["text"], rows[-1]["text"], lang))
    if loop:
        notes.append(f"Loop: Der letzte Takt wiederholt „{', '.join(loop[:3])}“ aus dem Hook. "
                     "Zweite Wiedergaben sind geschenkte Reichweite.")
    else:
        notes.append("Kein Loop. Der letzte Takt teilt kein Wort mit dem Hook, das Video "
                     "endet flach. Ein Wort aus Takt 1 zu wiederholen ist die billigste "
                     "Wiederholung, die du bekommst.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Länge passt ({total:.1f} s bei Ziel {target:g} s).")
        elif delta > 0:
            notes.append(f"{delta:.1f} s über dem Ziel. Streich etwa {int(delta * wps)} Wörter.")
        else:
            notes.append(f"{-delta:.1f} s unter dem Ziel. Entweder {int(-delta * wps)} Wörter "
                         "dazu oder kurz drehen. Kurz ist meistens richtig.")

    return {
        "lang": lang, "wpm": wpm, "target": target,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = (f"TAKTPLAN  ·  {a['total_words']} Wörter  ·  ~{a['total_seconds']:.1f} s "
            f"bei {a['wpm']:g} wpm" + (f"  ·  Ziel {a['target']:g} s" if a["target"] else "")
            + ("" if a["lang"] == "de" else f"  ·  Sprache {a['lang']}"))
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<8}" if r["label"] else " " * 8
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<8}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Macht aus einem Reel-Skript einen Taktplan.")
    ap.add_argument("input", nargs="?", default="-", help="Skript-Datei, oder - für stdin")
    ap.add_argument("--wpm", type=float, default=None,
                    help="Sprechtempo in Wörtern pro Minute (Standard 150)")
    ap.add_argument("--target", type=float, help="Ziellänge in Sekunden")
    ap.add_argument("--lang", default="de", choices=["de", "en", "auto"],
                    help="Sprache des Skripts (Standard: de)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.wpm, target=args.target, lang=args.lang)
    if not a:
        print("leeres Skript", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
