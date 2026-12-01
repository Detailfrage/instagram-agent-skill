#!/usr/bin/env python3
"""
hookscore.py - bewertet die erste Zeile eines Reels nach den fünf Dingen, die
starke Hooks gemeinsam haben, und ordnet mehrere Hooks gegeneinander.

Was das ist:  fünf lokale Faustregeln, berechnet auf deinem Rechner, nur aus
dem Text. Sie messen Eigenschaften, die Hooks mit hoher Haltequote meist
teilen: eine Länge, die man in rund drei Sekunden sagen kann, etwas Konkretes,
etwas, das auf dem Spiel steht, das Gewicht vorne statt hinten, und einen
Zuschauer, an den sich der Satz richtet.

Was das NICHT ist:  eine Views-Vorhersage. Der Autor des Originals hat die
Prüfungen an 74 echten englischen Hooks getestet (jeweils die ersten drei
Sekunden der besten und schlechtesten acht Videos von fünf Kanälen). Echte
Hooks von absichtlich schlechten unterscheiden sie gut (AUC 0,83). Die Hits
eines guten Creators von seinen Flops desselben Creators unterscheiden sie kaum
(AUC 0,56, Münzwurf wäre 0,50). Die deutschen Wortlisten wenden dieselben fünf
Prüfungen an, sind aber nicht an deutschen Performance-Daten gemessen.

Nutze es also für das, was es gut misst: Begrüßungen, Vorreden, Hooks ohne
etwas Konkretes und Hooks, die fünf Sekunden brauchen. Welcher von zwei
ordentlichen Hooks besser läuft, sagt es dir nicht, und kein Text-Werkzeug
kann das, weil das von deinem Gesicht, deinem Schnitt, deinem Ton und dem
Publikum abhängt, dem Instagram es zeigt. Die Retention-Kurve schlägt dieses
Skript.

Jede Prüfung liefert 0 bis 100. Höher ist besser.

Sprache: Deutsch ist Standard. Die deutschen Wortlisten stehen in lang_de.py
und lassen sich dort erweitern. --lang en bewertet englische Hooks mit den
Original-Listen, --lang auto erkennt die Sprache pro Hook.

Aufruf
  python3 hookscore.py hooks.txt              # ein Hook pro Zeile, sortiert
  python3 hookscore.py --hook "18.000 Euro hat mich eine Klausel gekostet."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:                  # lang_de.py auch unter python3 -I finden
    sys.path.insert(0, HERE)
import lang_de as DE                      # noqa: E402

WORD_RE = DE.WORD_RE                      # Umlaute zählen: „fünf“ ist ein Wort
NUMBER_RE = re.compile(
    r"[$€]\s?\d[\d,.]*"                              # Geld
    r"|\b\d[\d,.]*\s?"                               # eine Zahl, mit oder
    r"(?:%|€|k\b|x\b|hrs?\b|hours?\b|mins?\b|minutes?\b"  # ohne Einheit
    r"|days?\b|weeks?\b|months?\b|years?\b"
    r"|euro\b|std\b|stunden\b|min\b|minuten\b|sek\b|sekunden\b"
    r"|tage?n?\b|wochen?\b|monate?n?\b|jahre?n?\b|mio\b|tsd\b)?",
    re.IGNORECASE)

# ---------------------------------------------------------------- Englisch
# Nur für --lang en. Deutsch steht komplett in lang_de.py.

PROPER_RE = re.compile(r"(?<!^)\b[A-Z][a-z]{2,}\b")
SPOKEN_NUMBERS = {
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
}
MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
}
STAKES = {
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first",
    "banned", "illegal", "worst", "hate", "hated", "wasted", "waste", "scam",
    "lie", "lied", "lying", "truth", "secret", "hidden", "stole", "stolen",
    "before", "until", "instead", "but", "except", "unless", "problem",
    "risk", "danger", "warning", "regret", "wish", "should", "shouldn't",
    "still", "already", "only", "without", "versus", "vs", "actually",
}
WEAK_OPENERS = [
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
]
IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
}
DEALBREAKERS_EN = [
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll)"),
     "Startet mit „stop scrolling“. Wer um Aufmerksamkeit bittet, beweist, dass er sie nicht verdient hat."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how)\b"),
     "Video-Vorrede. Streichen und mit dem Ergebnis anfangen."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up |welcome )"),
     "Begrüßung. Niemand ist in den Feed gekommen, um begrüßt zu werden."),
    (re.compile(r"(?:^|\s)#\w+"),
     "Hashtag im Hook. Hashtags gehören, wenn überhaupt, ans Ende der Caption."),
    (re.compile(r"[\U0001F300-\U0001FAFF☀-➿]"),
     "Emoji im Hook. Bildschirmtext in Hook-Größe hat Platz für Wörter oder für ein Emoji, nicht für beides."),
]

# Pro Sprache: Wortfenster und Sprechtempo. Deutsche Wörter sind länger, also
# passen weniger in eine Sekunde und das Fenster ist kürzer.
LANGS = {
    "de": {"window": (4, 11), "wps": DE.DEFAULT_WPM / 60.0},
    "en": {"window": (5, 12), "wps": 165 / 60.0},
}


def is_spoken(token, lang):
    return DE.is_spoken_number(token) if lang == "de" else token in SPOKEN_NUMBERS


def is_money(token, lang):
    return token in (DE.MONEY_WORDS if lang == "de" else MONEY_WORDS)


def is_stake(token, lang):
    return DE.is_stake(token) if lang == "de" else token in STAKES


def propers(text, lang):
    # Deutsch schreibt jedes Substantiv groß, also heißt „großgeschrieben“
    # nicht „ein Name“. Siehe lang_de.proper_markers.
    return set(DE.proper_markers(text)) if lang == "de" else set(PROPER_RE.findall(text))


def is_proper(token, i, lang):
    if lang == "de":
        return bool(DE.proper_markers(token))
    return bool(i and PROPER_RE.match(token))


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # „18.000 €“ und „$18,000“ sind gesprochen ein Wort, hier also auch.
    return DE.words(text)


def check_length(text, lang="de"):
    """Ein Hook muss landen, bevor der Daumen weiterwischt. Etwa zwei Sekunden."""
    lo, hi = LANGS[lang]["window"]
    n = len(words(text))
    secs = n / LANGS[lang]["wps"]
    chars = len(text.strip())
    if lo <= n <= hi:
        score = 100.0
    elif n < lo:
        score = clamp(100 - (lo - n) * 20)
    else:
        score = clamp(100 - (n - hi) * 11)
    if chars > 60:                       # zwei Zeilen großer Bildschirmtext
        score -= 12
    return clamp(score), (f"{n} Wörter, {chars} Zeichen, ~{secs:.1f} s gesprochen "
                          f"(Ziel {lo}-{hi} Wörter)")


def check_specificity(text, lang="de"):
    """Eine konkrete Sache schlägt drei abstrakte."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    names = propers(text, lang)
    low = [w.lower().strip("'’") for w in words(text)]
    spoken = [w for w in low if is_spoken(w, lang) or is_money(w, lang)]
    hits = len(nums) + len(names) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(names)[:2] + spoken[:2])
    return score, (f"{hits} konkrete(s) Merkmal(e)" + (f": {found}" if found else
                   " - keine Zahl, kein Name, nichts Überprüfbares"))


def check_stakes(text, lang="de"):
    """Spannung, Kosten, Verneinung. Etwas, das der Zuschauer verlieren könnte."""
    w = [x.lower().strip("'’") for x in words(text)]
    hits = [x for x in w if is_stake(x, lang)]
    if lang == "de":
        hits += [p for _, p in DE.stake_phrases(text)]
    markers = sorted(set(hits))
    if re.search(r"[$€]\s?\d|\d[\d.,]*\s?(?:€|euro\b)", text, re.IGNORECASE):
        markers.append("ein Preis")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} Spannungs-Merkmal(e)" + (f": {', '.join(markers[:4])}" if markers else
                                           " - in diesem Satz steht nichts auf dem Spiel")
    return clamp(score), detail


def check_frontload(text, lang="de"):
    """Das interessante Wort darf nicht an Position neun stehen."""
    w = words(text)
    if not w:
        return 0.0, "leer"
    low = [x.lower().strip("'’") for x in w]
    opener = " ".join(low[:2])
    penalty = 0
    hit_opener = None
    # Nur ganze Wörter: „so“ ist ein schwacher Einstieg, „Software“ nicht.
    for weak in (DE.WEAK_OPENERS if lang == "de" else WEAK_OPENERS):
        if opener == weak or opener.startswith(weak + " ") or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (is_stake(token, lang) or is_spoken(token, lang) or is_money(token, lang)
                or NUMBER_RE.match(w[i]) or is_proper(w[i], i, lang)):
            payload = i
            break
    if lang == "de":                     # „Hör auf, …“ trägt den Satz ab Wort 1
        starts = [i for i, _ in DE.stake_phrases(text)]
        if starts and (payload is None or min(starts) < payload):
            payload = min(starts)
    if payload is None:
        base = 30.0
        where = "nirgends ein Gewichts-Wort im Satz"
    elif payload <= 3:
        base = 100.0
        where = f"Gewicht bei Wort {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"Gewicht bei Wort {payload + 1}, könnte nach vorn"
    else:
        base = 40.0
        where = f"Gewicht bei Wort {payload + 1}, zu spät"
    detail = where + (f"; schwacher Einstieg „{hit_opener}“" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text, lang="de"):
    """An einen Zuschauer gerichtet oder ins Leere gesprochen."""
    w = [x.lower().strip("'’") for x in words(text)]
    if lang == "de":
        if DE.YOU_RE.search(text) or DE.YOU_FORMAL_RE.search(text):
            return 100.0, "spricht den Zuschauer an"
        if w and w[0] in DE.IMPERATIVES:
            return 90.0, f"Imperativ am Anfang („{w[0]}“)"
        if DE.ME_RE.search(text):
            return 70.0, "Ich-Perspektive, kein Zuschauer angesprochen"
        return 35.0, "dritte Person, niemand im Raum"
    low = text.lower()
    if re.search(r"\b(you|your|you're|youre|yourself)\b", low):
        return 100.0, "spricht den Zuschauer an"
    if w and w[0] in IMPERATIVES:
        return 90.0, f"Imperativ am Anfang („{w[0]}“)"
    if re.search(r"\b(i|my|me|we|our)\b", low):
        return 70.0, "Ich-Perspektive, kein Zuschauer angesprochen"
    return 35.0, "dritte Person, niemand im Raum"


CHECKS = ["LÄNGE", "KONKRETHEIT", "SPANNUNG", "GEWICHT VORN", "ANSPRACHE"]
VERDICT_STRONG, VERDICT_OK, VERDICT_WEAK = "STARK", "OK", "SCHWACH"


def run(text, lang="de"):
    """Bewertet einen Hook. lang: "de" (Standard), "en" oder "auto"."""
    lang = DE.resolve_lang(text, lang)
    results = {
        "LÄNGE": check_length(text, lang),
        "KONKRETHEIT": check_specificity(text, lang),
        "SPANNUNG": check_stakes(text, lang),
        "GEWICHT VORN": check_frontload(text, lang),
        "ANSPRACHE": check_address(text, lang),
    }
    breakers = DE.DEALBREAKERS if lang == "de" else DEALBREAKERS_EN
    flags = list(dict.fromkeys(msg for pattern, msg in breakers if pattern.search(text)))
    scores = [results[c][0] for c in CHECKS]
    # Die schwächste Eigenschaft deckelt den Hook: Eine schlechte reicht, damit
    # der Daumen weiterwischt.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = VERDICT_STRONG if overall >= 70 and min(scores) >= 55 and not flags else (
        VERDICT_OK if overall >= 50 else VERDICT_WEAK)
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout, lang="de"):
    print("\nHOOK-SCORE" + ("" if lang == "de" else f"  ·  Sprache {lang}"), file=out)
    print("=" * 62, file=out)
    print(f"  „{text.strip()}“\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'HOOK-SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  K.-O.-GRUND  {f}", file=out)
    if verdict != VERDICT_STRONG:
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Schwächste Eigenschaft: {weakest}. Die zuerst reparieren, dann neu bewerten.",
              file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nHOOK-RANKING\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 60 else r["hook"][:57] + "..."
        tag = "" if r["lang"] == "de" else f"[{r['lang']}] "
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<8} {tag}{hook}", file=out)
        print(f"        schwächste: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})",
              file=out)
        for f in r["flags"]:
            print(f"        K.-o.-Grund: {f}", file=out)
    print("\nDreh den obersten. Liegt der oberste unter 50, ist keiner davon der Hook.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Bewertet einen Reel-Hook nach fünf Eigenschaften.")
    ap.add_argument("input", nargs="?", default="-", help="Datei mit einem Hook pro Zeile, oder -")
    ap.add_argument("--hook", help="einen einzelnen Hook direkt bewerten")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", default="de", choices=["de", "en", "auto"],
                    help="Sprache der Hooks (Standard: de)")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("nichts zu bewerten", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        lang = DE.resolve_lang(line, args.lang)
        results, overall, verdict, flags = run(line, lang)
        payload.append({
            "hook": line,
            "lang": lang,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        lang = payload[0]["lang"]
        results, overall, verdict, flags = run(lines[0], lang)
        render_one(lines[0], results, overall, verdict, flags, lang=lang)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
