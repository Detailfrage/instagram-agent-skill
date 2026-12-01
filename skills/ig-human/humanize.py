#!/usr/bin/env python3
"""
humanize.py - entfernt den Maschinen-Fingerabdruck aus einem Entwurf.

Drei Durchgänge, in dieser Reihenfolge:

  1. UNSICHTBAR    Zeichen löschen oder normalisieren, die eine Tastatur nie
                   erzeugt: Nullbreiten-Zeichen, Wortverbinder, weiche
                   Trennstriche, BOMs, Unicode-Tag-Zeichen, geschützte und
                   schmale Leerzeichen. Sie überleben Kopieren und Einfügen und
                   sind das mechanischste Merkmal generierter Texte.
  2. TYPOGRAFIE    Geviertstrich -> Komma, Halbgeviertstrich -> Bindestrich,
                   typografische Anführungszeichen (auch „deutsche“ und »diese«)
                   -> gerade, Auslassungszeichen -> drei Punkte, Aufzählungs-
                   punkt -> Bindestrich.
  3. FLOSKELN      Wörter und Wendungen aus slop.json durch schlichte Wörter
                   ersetzen, Groß-/Kleinschreibung erhalten, URLs unangetastet.
                   Adjektive mit "stem" nehmen ihre Endung mit: „nahtlosen“
                   wird „reibungslosen“.

Strukturelle Merkmale („nicht nur X, sondern auch Y“, Dreier-Aufzählungen,
Hashtag-Wände) werden GEMELDET, nie automatisch umgeschrieben. Einen Satz
umzubauen braucht Urteilsvermögen, und im Deutschen erst recht: Wer eine
Einleitung wie „Es ist wichtig zu beachten, dass“ einfach löscht, hinterlässt
einen Satz mit dem Verb am Ende. Das ist die Aufgabe des Modells, nicht die
eines regulären Ausdrucks.

Aufruf
  python3 humanize.py entwurf.txt
  python3 humanize.py entwurf.txt --report
  pbpaste | python3 humanize.py - --report
  python3 humanize.py entwurf.txt --json
  python3 humanize.py entwurf.txt -o sauber.txt
  python3 humanize.py draft.txt --lexicon slop_en.json    # englischer Text
"""

import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
ADJ_ENDINGS = r"(?P<suf>e|en|er|es|em)?"      # deutsche Adjektivendungen


def load_lexicon(path=LEX):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def entry_pattern(entry):
    """Muster für einen Eintrag. Mit "stem" darf eine Adjektivendung folgen."""
    body = re.escape(entry["find"]).replace(r"\ ", r"\s+")
    return re.compile(r"\b" + body + (ADJ_ENDINGS if entry.get("stem") else "") + r"\b",
                      re.IGNORECASE)


def _cp(spec):
    """'U+200B' -> 0x200b;  'U+E0000-U+E007F' -> (start, end)."""
    if "-" in spec:
        a, b = spec.split("-")
        return (int(a[2:], 16), int(b[2:], 16))
    return int(spec[2:], 16)


def protect_urls(text):
    """URLs durch Platzhalter ersetzen, damit kein Durchgang in einem Link umschreibt."""
    found = []

    def stash(m):
        found.append(m.group(0))
        return f"\x00URL{len(found) - 1}\x00"

    return URL_RE.sub(stash, text), found


def restore_urls(text, found):
    for i, url in enumerate(found):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def pass_invisible(text, lex):
    """Unsichtbare Zeichen löschen oder durch Leerzeichen ersetzen."""
    hits = []
    for entry in lex["invisible"]:
        cp = _cp(entry["cp"])
        if isinstance(cp, tuple):
            pattern = "[" + re.escape(chr(cp[0])) + "-" + re.escape(chr(cp[1])) + "]"
        else:
            pattern = re.escape(chr(cp))
        n = len(re.findall(pattern, text))
        if n:
            hits.append({"name": entry["cp"] + " " + entry["name"], "count": n,
                         "action": entry["action"]})
            text = re.sub(pattern, "" if entry["action"] == "delete" else " ", text)
    # Jedes übrige Cf-Zeichen (Formatzeichen) ist per Definition unsichtbar.
    stray = [c for c in text if unicodedata.category(c) == "Cf"]
    if stray:
        hits.append({"name": "weitere unsichtbare Formatzeichen", "count": len(stray),
                     "action": "delete"})
        text = "".join(c for c in text if unicodedata.category(c) != "Cf")
    return text, hits


def pass_typographic(text, lex):
    hits = []
    for entry in lex["typographic"]:
        ch = entry["from"]
        n = text.count(ch)
        if not n:
            continue
        hits.append({"name": f"{ch} {entry['name']}", "count": n, "to": entry["to"].strip() or "(Leerzeichen)"})
        if ch == "—":
            # „Wort — Wort“ und „Wort—Wort“ werden beide zu Komma + Leerzeichen.
            text = re.sub(r"\s*—\s*", ", ", text)
        elif ch == "–":
            text = re.sub(r"\s*–\s*(?=\d)", "-", text)      # 5–10  -> 5-10
            text = re.sub(r"\s+–\s+", ", ", text)            # als Gedankenstrich
            text = text.replace("–", "-")
        else:
            text = text.replace(ch, entry["to"])
    # Ein eingefügtes Komma vor vorhandener Zeichensetzung liest sich falsch.
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*\n", "\n", text)
    return text, hits


def _match_case(src, repl):
    if not repl:
        return repl
    if src.isupper() and len(src) > 1:
        return repl.upper()
    if src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def pass_lexical(text, lex):
    """Floskeln ersetzen. Längste zuerst, damit Wendungen vor Einzelwörtern greifen."""
    hits = []
    entries = sorted(lex["phrases"] + lex["words"],
                     key=lambda e: len(e["find"]), reverse=True)
    for entry in entries:
        pattern = entry_pattern(entry)
        found = [m.group(0) for m in pattern.finditer(text)]
        if not found:
            continue
        hits.append({"find": entry["find"], "replace": entry["replace"] or "(gelöscht)",
                     "count": len(found), "family": entry["family"]})

        def repl(m, entry=entry):
            suffix = (m.groupdict().get("suf") or "") if entry.get("stem") else ""
            base = m.group(0)[:len(m.group(0)) - len(suffix)] if suffix else m.group(0)
            return _match_case(base, entry["replace"]) + suffix

        text = pattern.sub(repl, text)
    # Aufräumen nach Löschungen: verwaiste Satzzeichen und doppelte Leerzeichen.
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"(?m)^[ \t]*(?:[,.;:]+[ \t]*)+", "", text)
    text = re.sub(r"(?m)^[ \t](?=\S)", "", text)       # ein Leerzeichen nach einer Löschung.
                                                      # Tiefere Einrückung ist Absicht.
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    text = text.replace("...", "\x00ELL\x00")          # echte Auslassungspunkte schützen
    text = re.sub(r"\.\s*\.+", ".", text)
    text = re.sub(r"([!?])\s*\.", r"\1", text)
    text = text.replace("\x00ELL\x00", "...")
    text = re.sub(r"(?m)^[ \t]+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text, hits


def scan_structures(text, lex):
    flags = []
    for s in lex["structures"]:
        try:
            pattern = re.compile(s["regex"], re.MULTILINE)
        except re.error:
            continue
        found = pattern.findall(text)
        if found:
            flags.append({"name": s["name"], "count": len(found), "fix": s["fix"]})
    # Gleich lange Sätze sind auch ein strukturelles Merkmal.
    lens = [len(s.split()) for s in SENT_RE.findall(text) if len(s.split()) > 2]
    if len(lens) >= 4:
        mean = sum(lens) / len(lens)
        var = sum((n - mean) ** 2 for n in lens) / len(lens)
        cv = (var ** 0.5) / mean if mean else 0
        if cv < 0.35:
            flags.append({
                "name": f"Gleich lange Sätze (Variation {cv:.2f})",
                "count": len(lens),
                "fix": "Einen Satz halbieren, einen anderen lang laufen lassen. Maschinen schreiben gleichmäßig.",
            })
    return flags


def restore_capitals(original, text):
    """Nach einer Löschung steht das nächste Wort klein am Satzanfang.

    Nur korrigieren, wenn der Text Satzanfänge großschreibt: Eine bewusst
    kleingeschriebene Stimme ist Stil, kein Artefakt.
    """
    starts = re.findall(r"(?:^|[.!?]\s+|\n)\s*([A-Za-zÄÖÜäöü])", original)
    if not starts or sum(1 for c in starts if c.isupper()) * 2 < len(starts):
        return text
    return re.sub(r"(?:^|(?<=[.!?] )|(?<=[.!?]\n)|(?<=\n))\s*([a-zäöü])",
                  lambda m: m.group(0)[:-1] + m.group(1).upper(), text)


def humanize(text, lex):
    raw_for_case = text
    text, urls = protect_urls(text)
    text, inv = pass_invisible(text, lex)
    text, typo = pass_typographic(text, lex)
    text, lexi = pass_lexical(text, lex)
    text = restore_capitals(raw_for_case, text)
    text = restore_urls(text, urls)
    return text.strip() + "\n", {
        "invisible": inv,
        "typographic": typo,
        "lexical": lexi,
        "structures": scan_structures(text, lex),
    }


def render_report(report, out=sys.stderr):
    def head(title):
        print(f"\n{title}\n" + "-" * len(title), file=out)

    total = sum(h["count"] for h in report["invisible"]) \
        + sum(h["count"] for h in report["typographic"]) \
        + sum(h["count"] for h in report["lexical"])

    head("HUMANIZE-BERICHT")
    print(f"{total} Maschinen-Artefakte entfernt, "
          f"{len(report['structures'])} strukturelle Merkmale zum Umschreiben markiert", file=out)

    if report["invisible"]:
        head("1. UNSICHTBARE ZEICHEN")
        for h in report["invisible"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['action']}", file=out)
    if report["typographic"]:
        head("2. TYPOGRAFIE")
        for h in report["typographic"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['to']}", file=out)
    if report["lexical"]:
        head("3. FLOSKELN")
        for h in report["lexical"]:
            print(f"  {h['count']:>3}x  {h['find']}  -> {h['replace']}   [{h['family']}]", file=out)
    if report["structures"]:
        head("4. STRUKTURELLE MERKMALE  (nicht automatisch behoben - selbst umschreiben)")
        for h in report["structures"]:
            print(f"  {h['count']:>3}x  {h['name']}\n        {h['fix']}", file=out)
    if not any(report.values()):
        head("SAUBER")
        print("  Nichts zu entfernen.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Entfernt den Maschinen-Fingerabdruck aus einem Entwurf.")
    ap.add_argument("input", nargs="?", default="-", help="Datei, oder - für stdin")
    ap.add_argument("-o", "--out", help="bereinigten Text hierhin schreiben statt auf stdout")
    ap.add_argument("--report", action="store_true", help="zeigen, was sich geändert hat (stderr)")
    ap.add_argument("--json", action="store_true", help="{text, report} als JSON ausgeben")
    ap.add_argument("--lexicon", default=LEX, help="Pfad zu slop.json (englisch: slop_en.json)")
    args = ap.parse_args()

    lexicon = args.lexicon
    if not os.path.isabs(lexicon) and not os.path.exists(lexicon):
        lexicon = os.path.join(HERE, lexicon)
    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    lex = load_lexicon(lexicon)
    clean, report = humanize(raw, lex)

    if args.json:
        print(json.dumps({"text": clean, "report": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(clean)
        print(f"geschrieben: {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(clean)
    if args.report:
        render_report(report)


if __name__ == "__main__":
    main()
