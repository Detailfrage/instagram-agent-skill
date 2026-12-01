#!/usr/bin/env python3
"""
swipe.py - ordnet gesammelte Reels danach, wie weit sie ihren eigenen Account
übertroffen haben, benennt die Hook-Formel jedes Reels und schreibt die
Swipe-Datei.

Der Sinn dieses Skripts ist eine einzige Korrektur: Rohe Views sind kein
Beleg. Ein Account mit 2.000.000 Followern und 400.000 Views hatte einen
ruhigen Tag. Ein Account mit 4.000 Followern und 400.000 Views hat etwas
gefunden. Sortiert wird nach dem Vielfachen über der eigenen Basis des
Accounts, der einzigen Version von „viral gegangen“, aus der man etwas
übernehmen kann.

Eingabe ist eine tabulatorgetrennte Datei, die du beim Durchsehen ausfüllst,
ein Reel pro Zeile, mit einer Kopfzeile. Englische oder deutsche Spaltennamen:

    account   followers   median   views    hook
    @jemand   48000       11000    412000   Keiner sagt dir, dass deine ersten 30 floppen

`median` sind die typischen Views der letzten Reels dieses Accounts und die
bessere Basis. Hast du nur `followers`, lass median weg, das Skript sagt es dir.
`hook` ist die erste Zeile des Reels, gesprochen oder auf dem Bildschirm, in
ihren Worten.

Deutsche Hooks werden mit den deutschen Mustern aus ig-reel/hooks.json
benannt und mit den deutschen Wortlisten bewertet; englische Hooks aus
Nachbar-Nischen mit den englischen Originalen.

Aufruf
  python3 swipe.py gesammelt.tsv
  python3 swipe.py gesammelt.tsv --out ~/.claude/instagram/swipe.md
  python3 swipe.py gesammelt.tsv --json
"""

import argparse
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.join(HERE, "..", "ig-reel", "hooks.json")
WORD_RE = re.compile(r"[\w$€%'’-]+")              # Umlaute zählen mit

try:                                              # optional: Hooks auch bewerten
    sys.path.insert(0, os.path.join(HERE, "..", "ig-reel"))
    from hookscore import run as score_hook       # noqa: E402
except Exception:                                 # ig-viral allein kopiert
    score_hook = None

try:                                              # Sprache pro Hook erkennen
    from lang_de import detect_lang               # noqa: E402
except Exception:
    def detect_lang(text):
        return "de"

# Deutsche Spaltennamen sind erlaubt.
COLUMN_ALIASES = {"konto": "account", "follower": "followers", "aufrufe": "views",
                  "ansichten": "views", "views": "views", "median": "median"}


def load_formulas(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception:
        return None
    by_id = {h["id"]: h for h in d["hooks"]}
    order = d.get("classify_order") or sorted(by_id)
    out = []
    for i in order:
        if i not in by_id:
            continue
        h = by_id[i]
        de = re.compile(h["match"], re.IGNORECASE)
        en = re.compile(h["en"]["match"], re.IGNORECASE) if h.get("en") else de
        out.append((h["id"], h["name"], de, en))
    return out


def classify(hook, formulas):
    """classify_order durchlaufen, mit dem Muster für die Sprache des Hooks."""
    if not formulas:
        return None, "nicht zugeordnet"
    german = detect_lang(hook) == "de"
    for fid, name, de, en in formulas:
        if (de if german else en).search(hook):
            return fid, name
    return None, "nicht zugeordnet"


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [COLUMN_ALIASES.get(c.strip().lower(), c.strip().lower())
            for c in lines[0].split("\t")]
    if "views" in head and "hook" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["account", "followers", "views", "hook"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        try:
            r["views"] = int(re.sub(r"[^\d]", "", r.get("views", "")) or 0)
        except ValueError:
            continue
        for k in ("followers", "median"):
            digits = re.sub(r"[^\d]", "", r.get(k, "") or "")
            r[k] = int(digits) if digits else None
        if r["views"] and r.get("hook"):
            rows.append(r)
    return rows


def analyse(rows, formulas):
    used_median = any(r.get("median") for r in rows)
    for r in rows:
        base = r.get("median") or r.get("followers") or 0
        r["baseline"] = base
        r["outlier"] = round(r["views"] / base, 2) if base else None
        r["formula_id"], r["formula"] = classify(r["hook"], formulas)
        r["words"] = len(WORD_RE.findall(r["hook"]))
        if score_hook:
            _, overall, verdict, _ = score_hook(r["hook"], "auto")
            r["hook_score"], r["hook_verdict"] = round(overall, 1), verdict
        else:
            r["hook_score"], r["hook_verdict"] = None, None
    ranked = sorted(rows, key=lambda r: -(r["outlier"] or 0))
    third = max(1, len(ranked) // 3)
    top, bottom = ranked[:third], ranked[-third:]

    def med(items, key):
        vals = [i[key] for i in items if i.get(key) is not None]
        return round(statistics.median(vals), 1) if vals else None

    counts = {}
    for r in top:
        counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    return {
        "baseline": "Account-Median" if used_median else "Follower-Zahl",
        "n": len(ranked),
        "accounts": len({r.get("account", "") for r in ranked}),
        "reels": ranked,
        "top_formulas": sorted(counts.items(), key=lambda kv: -kv[1]),
        "top_hook_score": med(top, "hook_score"),
        "bottom_hook_score": med(bottom, "hook_score"),
        "top_words": med(top, "words"),
        "bottom_words": med(bottom, "words"),
        "unclassified": sum(1 for r in ranked if r["formula_id"] is None),
    }


def fmt(n):
    return f"{n:,}".replace(",", ".")


def render(a, out=sys.stdout):
    head = (f"SWIPE-DATEI  ·  {a['n']} Reels  ·  {a['accounts']} Accounts  ·  "
            f"Basis: {a['baseline']}")
    print("\n" + head, file=out)
    print("=" * max(len(head), 78), file=out)
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "   ?"
        score = f"{r['hook_score']:.0f}" if r["hook_score"] is not None else " -"
        fid = f"#{r['formula_id']:<2}" if r["formula_id"] else "-  "
        print(f"  {mult:>7}  Hook {score:>3}  {fid} {r['formula'][:24]:<24} "
              f"{r.get('account', '')[:16]:<16} {fmt(r['views']):>9}", file=out)
        print(f"           „{r['hook'][:96]}“", file=out)
    print("-" * max(len(head), 78), file=out)
    print("WAS IN DIESEM STAPEL FUNKTIONIERT", file=out)
    if a["top_formulas"]:
        print("  oberes Drittel:        "
              + ", ".join(f"{n} x{c}" for n, c in a["top_formulas"][:4]), file=out)
    if a["top_hook_score"] is not None:
        print(f"  Median Hook-Score:     oben {a['top_hook_score']:.0f}  "
              f"vs. unten {a['bottom_hook_score']:.0f}", file=out)
    print(f"  Median Hook-Länge:     oben {a['top_words']} Wörter  "
          f"vs. unten {a['bottom_words']} Wörter", file=out)
    print(f"  nicht zugeordnet:      {a['unclassified']} von {a['n']}. Lies die von Hand, "
          "dort versteckt sich eine Formel, die du noch nicht hast.", file=out)
    print("\n  Ein von Hand gesammelter Stapel ist ein Hinweis, kein Beweis. Zwölf Reels "
          "zeigen dir nichts;\n  vierzig über sechs Accounts zeigen dir etwas. Sammle mehr, "
          "bevor du es glaubst.\n", file=out)


def to_markdown(a):
    lines = ["# Swipe-Datei", "",
             f"{a['n']} Reels von {a['accounts']} Accounts. "
             f"Sortiert nach Vielfachem über {a['baseline']}.", ""]
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "?"
        fid = f"#{r['formula_id']} " if r["formula_id"] else ""
        lines += [f"## {mult}  {fid}{r['formula']}  ({r.get('account', '')})",
                  f"- Views: {fmt(r['views'])}  Basis: {fmt(r['baseline'])}",
                  f"- Hook-Score: {r['hook_score']}  Wörter: {r['words']}",
                  f"- Hook: „{r['hook']}“", ""]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Ordnet gesammelte Reels nach Ausreißer-Vielfachem.")
    ap.add_argument("input", nargs="?", default="-", help="TSV-Datei, oder - für stdin")
    ap.add_argument("--hooks", default=HOOKS, help="Pfad zu ig-reel/hooks.json")
    ap.add_argument("--out", help="die Swipe-Datei zusätzlich als Markdown hierhin schreiben")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = read_rows(args.input)
    if not rows:
        print("keine brauchbaren Zeilen. Nötig ist eine tabulatorgetrennte Datei mit "
              "mindestens views und hook.", file=sys.stderr)
        sys.exit(2)
    formulas = load_formulas(args.hooks)
    a = analyse(rows, formulas)
    if not formulas:
        print("Hinweis: hooks.json nicht gefunden, Formeln nicht benannt. --hooks angeben.",
              file=sys.stderr)
    if score_hook is None:
        print("Hinweis: hookscore.py nicht ladbar, Hook-Scores übersprungen.", file=sys.stderr)

    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    if args.out:
        path = os.path.expanduser(args.out)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(to_markdown(a))
        print(f"geschrieben: {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
