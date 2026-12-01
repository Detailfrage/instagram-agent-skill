#!/usr/bin/env python3
"""
detect.py - fünf Prüfungen, die bewerten, wie maschinell ein Entwurf wirkt.

Was das ist:  fünf lokale Faustregeln nach den Signalen, auf die öffentliche
KI-Detektoren tatsächlich schauen: Variation der Satzlänge, Konkretheit,
Floskel-Wortschatz, typografischer Fingerabdruck und Stimme. Jeder Wert wird
auf deinem Rechner aus dem Text allein berechnet. Nichts wird hochgeladen.

Was das NICHT ist:  GPTZero, Originality, Copyleaks, Winston oder Turnitin.
Es ruft deren Schnittstellen nicht auf und kann ihr Urteil nicht versprechen.
Es fängt die Dinge, auf die sie alle achten, und deshalb bewegt das Beheben
meist auch ihre Werte. Mehr lässt sich ehrlich nicht behaupten.

Deutsch ist Standard: deutsche Floskel-Liste (slop.json), Umgangssprache statt
englischer Verkürzungen als Stimm-Merkmal, und „konkret“ zählt Zahlen, Preise,
Monate, Marken und @Handles statt jedes großgeschriebenen Worts (siehe
../ig-reel/lang_de.py). --lang en nutzt die englischen Original-Regeln und
slop_en.json.

Jede Prüfung liefert einen MENSCH-Wert von 0 bis 100. Höher ist besser.

Aufruf
  python3 detect.py entwurf.txt
  pbpaste | python3 detect.py -
  python3 detect.py entwurf.txt --json
  python3 detect.py vorher.txt nachher.txt      # zwei Entwürfe vergleichen
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")
LEX_EN = os.path.join(HERE, "slop_en.json")

try:                                              # deutsche Regeln aus ig-reel
    sys.path.insert(0, os.path.join(HERE, "..", "ig-reel"))
    import lang_de as DE                          # noqa: E402
except Exception:                                 # ig-human allein kopiert
    DE = None

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)?")
NUMBERS = re.compile(r"\b\d[\d,.]*%?\b|[$€]\s?\d")

# Englisch (--lang en)
CONTRACTIONS_EN = re.compile(r"\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.IGNORECASE)
PRONOUNS_EN = re.compile(r"\b(i|me|my|mine|we|us|our|you|your)\b", re.IGNORECASE)
PROPER_EN = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)

# Deutsch, falls lang_de.py fehlt
COLLOQUIAL_FALLBACK = re.compile(r"\b\w+['’]s\b|\b(?:hab|nen|mal|halt|eh|echt|nix|grad)\b",
                                 re.IGNORECASE)
PRONOUNS_FALLBACK = re.compile(r"\b(?:ich|mich|mir|mein\w*|wir|uns|unser\w*|du|dich|dir|"
                               r"dein\w*|euch|euer|eure)\b", re.IGNORECASE)


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """value auf 0-100 abbilden: `human` -> 100, `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def entry_pattern(entry):
    body = re.escape(entry["find"]).replace(r"\ ", r"\s+")
    return re.compile(r"\b" + body + (r"(?:e|en|er|es|em)?" if entry.get("stem") else "") + r"\b",
                      re.IGNORECASE)


def check_burstiness(text, lang):
    """Menschen variieren die Satzlänge stark. Modelle schreiben gleichmäßig."""
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 4:
        return 50.0, "zu kurz zum Beurteilen"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"Variation {cv:.2f} über {len(lens)} Sätze (Ziel 0,55+)"


def concrete_markers(text, lang):
    if lang == "en" or DE is None:
        return len(NUMBERS.findall(text)) + len(set(PROPER_EN.findall(text)))
    spoken = [w for w in words(text) if DE.is_spoken_number(w) or w.lower() in DE.MONEY_WORDS]
    return len(NUMBERS.findall(text)) + len(spoken) + len(DE.proper_markers(text))


def check_specificity(text, lang):
    """Zahlen, Namen, konkrete Dinge. Floskeln sind abstrakt."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Beurteilen"
    hits = concrete_markers(text, lang)
    density = hits * 100 / len(w)
    score = scale(density, human=6.0, machine=0.5)
    return score, f"{hits} konkrete Merkmale, {density:.1f} pro 100 Wörter (Ziel 4+)"


def check_slop(text, lex):
    """Dichte des Floskel-Wortschatzes."""
    w = words(text)
    if not w:
        return 50.0, "leer"
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        n = len(entry_pattern(entry).findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} Floskeln, {density:.1f} pro 100 Wörter"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text, lang):
    """Zeichen, die eine Handy-Tastatur nicht erzeugt."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—")
    curly = sum(text.count(c) for c in "‘’“”„‚»«")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "   ")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} unsichtbar, {em} Geviertstrich, {curly} typogr. Anführungszeichen, "
              f"{ellip} Auslassungszeichen, {nbsp} geschütztes Leerzeichen")
    return score, detail


def check_voice(text, lex, lang):
    """Umgangssprache, Person und die Formen, zu denen Modelle greifen."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Beurteilen"
    per100 = 100 / len(w)
    if lang == "en":
        casual_re, pron_re, casual_human = CONTRACTIONS_EN, PRONOUNS_EN, 3.0
    else:
        casual_re = DE.COLLOQUIAL_RE if DE else COLLOQUIAL_FALLBACK
        pron_re = DE.PRONOUNS_RE if DE else PRONOUNS_FALLBACK
        casual_human = 2.5
    casual = len(casual_re.findall(text)) * per100
    person = len(pron_re.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(casual, human=casual_human, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("gleichförmige-liste")
    label = "Verkürzungen" if lang == "en" else "umgangssprachliche Wörter"
    detail = (f"{casual:.1f} {label}, {person:.1f} Personalpronomen "
              f"pro 100 Wörter, {tells} strukturelle(s) Merkmal(e)")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["RHYTHMUS", "KONKRETHEIT", "FLOSKELN", "FINGERABDRUCK", "STIMME"]


def run(text, lex, lang="de"):
    results = {}
    results["RHYTHMUS"] = check_burstiness(text, lang)
    results["KONKRETHEIT"] = check_specificity(text, lang)
    results["FLOSKELN"] = check_slop(text, lex)
    results["FINGERABDRUCK"] = check_fingerprint(text, lang)
    results["STIMME"] = check_voice(text, lex, lang)
    scores = [results[c][0] for c in CHECKS]
    # Die schwächste Prüfung zieht das Urteil: Ein Detektor braucht nur ein Signal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "BESTANDEN" if overall >= 70 and min(scores) >= 55 else (
        "PRÜFEN" if overall >= 50 else "AUFFÄLLIG")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "KI-ERKENNUNGS-PANEL" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'MENSCH-SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "BESTANDEN":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Schwächstes Signal: {weakest}. Das zuerst beheben.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Bewertet, wie maschinell ein Entwurf wirkt.")
    ap.add_argument("input", nargs="?", default="-", help="Datei, oder - für stdin")
    ap.add_argument("compare", nargs="?", help="zweite Datei, für vorher/nachher")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", default="de", choices=["de", "en"], help="Sprache (Standard: de)")
    ap.add_argument("--lexicon", default=None, help="Pfad zu einer anderen Floskel-Liste")
    args = ap.parse_args()

    lex_path = args.lexicon or (LEX_EN if args.lang == "en" else LEX)
    lex = json.load(open(lex_path, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex, args.lang)
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex, args.lang)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(f"  {a['human_score']:.1f} {a['verdict']}  ->  "
              f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["verdict"] == "BESTANDEN" else 1)


if __name__ == "__main__":
    main()
