#!/usr/bin/env python3
"""
caption.py - prüft eine Instagram-Caption und zeigt genau das, was der Feed vor
dem „… mehr“ anzeigt.

Instagram zeigt im Feed etwa 125 Zeichen einer Caption und versteckt den Rest
hinter einem Tippen. Fast jede Caption, die scheitert, scheitert dort: Der Hook
steht in Satz drei, die erste Zeile ist eine Begrüßung, oder das Ganze beginnt
mit einem Hashtag. Das Skript zeigt das sichtbare Fenster als Kasten, damit du
es liest wie ein fremder Mensch beim Scrollen, und prüft dann die Punkte, die
sich zu prüfen lohnen. Dazu für deutsche Accounts: die Werbekennzeichnung.

Der Schnitt bei 125 Zeichen ist eine Näherung. Der echte Wert hängt vom Gerät,
der Schriftgröße und den Zeilenumbrüchen ab, und genau deshalb willst du
Puffer statt einer Caption, die exakt bei 125 endet. Mit --truncate kannst du
einen engeren Wert testen.

Aufruf
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "Angebotsvorlage,KI im Mittelstand"
  python3 caption.py caption.txt --werbung     # bezahlte Kooperation
  pbpaste | python3 caption.py -
  python3 caption.py caption.txt --json
"""

import argparse
import json
import os
import re
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
try:                                              # deutsche Konkretheits-Regel
    sys.path.insert(0, os.path.join(HERE, "..", "ig-reel"))
    import lang_de as DE                          # noqa: E402
except Exception:                                 # ig-caption allein kopiert
    DE = None

LIMIT = 2200             # harte Grenze für Captions bei Instagram.
TRUNCATE = 125           # ungefähr dort schneidet der Feed auf „… mehr“.
HASHTAG_LIMIT = 5        # Instagrams Obergrenze pro Beitrag und Reel seit
                         # Dezember 2025, vorher 30. Instagram dazu: weniger
                         # (bis zu 5), gezieltere Hashtags statt vieler
                         # allgemeiner verbessern Performance und Erlebnis.

HASHTAG_RE = re.compile(r"(?:^|\s)(#[\w]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[\w.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app|de|at|ch|eu)/\S*",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
DIGITS_RE = re.compile(r"[$€]\s?\d|\b\d[\d,.]*\b")

ASKS = [
    (re.compile(r"(?i:kommentier\w*|schreib\w*)\s+(?:(?i:das wort|mit|einfach)\s+)?[„\"]?[A-ZÄÖÜ0-9]{3,}\b"
                r"|(?i:\bcomment (?:the word |\")?)[A-Z0-9]{2,}\b"),
     "Keyword kommentieren"),
    (re.compile(r"(?i)\b(?:schreib|schick)(?:e|t)? mir (?:eine |'ne |ne )?(?:dm|nachricht|pn)\b"
                r"|\bper dm\b|\bin die dms?\b|\b(?:dm|message) me\b"), "DM schreiben"),
    (re.compile(r"(?i)\bspeicher(?:e|t|n)?\b(?: dir| euch)? (?:das|den|diesen|dieses|ihn|es)\b"
                r"|\bsave (?:this|it)\b"), "speichern"),
    (re.compile(r"(?i)\b(?:teil|teile|teilt)\b(?: das| den beitrag| es| ihn)? (?:mit|an)\b"
                r"|\bschick(?:e)? (?:das|den beitrag|es|ihn) (?:an|jemandem)\b|\bshare (?:this|it)\b"),
     "teilen"),
    (re.compile(r"(?i)\bfolg(?:e|t)? (?:mir|uns|für)\b|\bfollow (?:me|for)\b"), "folgen"),
    (re.compile(r"(?i)\blink (?:in|in der|in meiner) bio\b"), "Link in Bio"),
    (re.compile(r"(?i)\b(?:wisch|swipe|tipp|klick)(?:e|t)?\b[^.!?\n]{0,15}\b(?:durch|weiter|nach links|"
                r"nach rechts|hier)\b|\b(?:swipe|tap) (?:through|left|right|for|to)\b"),
     "wischen oder tippen"),
    (re.compile(r"(?i)\b(?:sag mir|erzähl mir|schreib mir,? (?:was|wie|welche)|was würdest du|"
                r"welche[nrs]? (?:davon|nimmst|würdest)|was meinst du|wie siehst du das|"
                r"tell me|what would you|which one)\b"), "Frage beantworten"),
]

FILLER_TAGS = {"#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
               "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
               "#reelsinstagram", "#viralreels", "#instadaily", "#trend", "#fürdich",
               "#fuerdich", "#instagramdeutschland", "#reelsdeutschland", "#deutschland",
               "#viraldeutschland", "#explorepagedeutschland"}

GREETING_RE = re.compile(r"(?i)^\s*(?:hallo|hallöchen|hey|hi|servus|moin|na ihr|"
                         r"guten (?:morgen|tag|abend)|ihr lieben|liebe community|"
                         r"(?:herzlich )?willkommen|hello|welcome)\b")

AD_LABEL_RE = re.compile(r"(?i)\b(?:werbung|anzeige)\b")
AD_HINT_RE = re.compile(r"(?i)#(?:ad|sponsored|sponsoring|partner|kooperation|collab)\b"
                        r"|\bbezahlte partnerschaft\b|\bin (?:zusammenarbeit|kooperation) mit\b"
                        r"|\brabattcode\b|\bgutscheincode\b|\baffiliate\b")


def concrete_count(text):
    if DE is None:
        return len(DIGITS_RE.findall(text))
    spoken = [w for w in DE.words(text) if DE.is_spoken_number(w) or w.lower() in DE.MONEY_WORDS]
    return len(DIGITS_RE.findall(text)) + len(spoken) + len(DE.proper_markers(text))


def visible_window(text, cut):
    """Was der Feed zeigt. Instagram schneidet mitten im Wort, das hier auch."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  DAS ZEIGT DER FEED", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "… mehr" if truncated else "(ganze Caption passt)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None, werbung=False):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LÄNGE", "FEHLER" if chars > LIMIT else "OK",
        f"{chars} / {LIMIT} Zeichen" + (f", {chars - LIMIT} über der Grenze"
                                        if chars > LIMIT else ""))

    if not first_line:
        add("ERSTE ZEILE", "FEHLER", "die Caption beginnt mit einer Leerzeile")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("ERSTE ZEILE", "FEHLER",
            "beginnt mit Hashtag oder Erwähnung, an der einen Stelle, die einen Satz wert ist")
    elif GREETING_RE.search(first_line):
        add("ERSTE ZEILE", "FEHLER",
            "beginnt mit einer Begrüßung. Die 125 sichtbaren Zeichen sind für den Hook da")
    elif len(first_line) > cut:
        add("ERSTE ZEILE", "WARNUNG",
            f"{len(first_line)} Zeichen, wird also bei {cut} mitten im Gedanken abgeschnitten. "
            "Gut, wenn der Schnitt ein Cliffhanger ist, schlecht, wenn es ein Nebensatz ist")
    else:
        add("ERSTE ZEILE", "OK", f"{len(first_line)} Zeichen, kommt vollständig an")

    n_concrete = concrete_count(window)
    add("HOOK KONKRET", "OK" if n_concrete else "WARNUNG",
        f"{n_concrete} Zahl(en) oder Name(n) im sichtbaren Fenster"
        + ("" if n_concrete else " - nichts Überprüfbares vor dem Tippen"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FEHLER", f"{len(tags)} Tags, über Instagrams Grenze von {HASHTAG_LIMIT}. "
                                  "Alles nach dem fünften zählt nicht und der Block wirkt veraltet")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "WARNUNG", f"{len(tags)} Tags, an der Grenze, und "
                                   f"{len(filler)} davon allgemein. Gib die fünf für Themen aus")
    elif filler:
        add("HASHTAGS", "WARNUNG", f"{len(tags)} Tags, {len(filler)} davon allgemein "
                                   f"({', '.join(filler[:3])}). Die beschreiben nichts")
    else:
        add("HASHTAGS", "OK", f"{len(tags)} Tag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("HASHTAG-ORT", "OK", "keine Tags zu platzieren")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("HASHTAG-ORT", "WARNUNG", "ein Hashtag steht im sichtbaren Fenster und "
                                      "verbraucht Feed-Platz für ein Etikett")
    else:
        add("HASHTAG-ORT", "OK", "Tags stehen unterhalb des Schnitts")

    add("LINKS", "WARNUNG" if links else "OK",
        f"{len(links)} Link(s) in der Caption, und Captions sind nicht klickbar. "
        f"Ab in die Bio oder in die DM" if links else "keine toten Links im Text")

    if len(asks) == 1:
        add("EIN AUFRUF", "OK", f"ein Aufruf: {asks[0]}")
    elif not asks:
        add("EIN AUFRUF", "WARNUNG", "kein Aufruf. Entscheide, wofür dieser Beitrag da ist")
    else:
        add("EIN AUFRUF", "WARNUNG", f"{len(asks)} Aufrufe ({', '.join(asks)}). "
                                     "Zwei Aufrufe sind so gut wie keiner")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "WARNUNG" if density > 4 else "OK",
        f"{len(emoji)} Emoji, {density:.1f} pro 100 Zeichen"
        + (" - wirkt wie Deko" if density > 4 else ""))

    labelled = bool(AD_LABEL_RE.search(window[:60]))
    if werbung:
        add("WERBUNG", "OK" if labelled else "FEHLER",
            "„Werbung“/„Anzeige“ steht am Anfang" if labelled else
            "bezahlte Kooperation: „Werbung“ oder „Anzeige“ muss ganz an den Anfang, "
            "#ad oder #sponsored reicht nicht")
    elif AD_HINT_RE.search(stripped) and not AD_LABEL_RE.search(stripped):
        add("WERBUNG", "WARNUNG",
            "sieht nach Kooperation aus (Code, #ad, Partnerschaft). Gab es eine Gegenleistung, "
            "gehört „Werbung“ oder „Anzeige“ an den Anfang")

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "OK" if not missing else ("WARNUNG" if found else "FEHLER")
        add("SUCHBEGRIFFE", status,
            f"{len(found)}/{len(keywords)} vorhanden"
            + (f", {len(in_window)} im sichtbaren Fenster" if found else "")
            + (f". Fehlt: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FEHLER")
    warns = sum(1 for c in checks if c["status"] == "WARNUNG")
    verdict = "KORRIGIEREN" if fails else ("PRÜFEN" if warns else "BEREIT")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"CAPTION-PRÜFUNG  ·  {a['characters']} / {a['limit']} Zeichen  ·  "
            f"{len(a['hashtags'])} Hashtags  ·  {len(a['asks'])} Aufruf(e)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<7} {c['check']:<13} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  ERGEBNIS  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Prüft eine Instagram-Caption.")
    ap.add_argument("input", nargs="?", default="-", help="Caption-Datei, oder - für stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"Zeichen vor „… mehr“ (Standard {TRUNCATE})")
    ap.add_argument("--keywords", default="", help="kommagetrennte Begriffe, unter denen du "
                                                   "gefunden werden willst")
    ap.add_argument("--werbung", action="store_true",
                    help="bezahlte Kooperation oder Gegenleistung: Kennzeichnung prüfen")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","), werbung=args.werbung)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "BEREIT" else 1)


if __name__ == "__main__":
    main()
