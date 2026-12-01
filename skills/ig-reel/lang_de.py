#!/usr/bin/env python3
"""
lang_de.py - die deutschen Wortlisten und Regeln für das ganze Paket:
hookscore.py, beats.py, ../ig-viral/swipe.py, ../ig-caption/caption.py und
../ig-human/detect.py lesen alle aus dieser Datei.

Alles Deutsche steht hier, damit du es erweitern kannst, ohne die
Bewertungslogik anzufassen. Alle Listen sind kleingeschrieben. Trag deine
eigenen Wörter ein (die Geldwörter deiner Nische, die Marken, die du nennst,
die Einstiege, bei denen du dich selbst ertappst), beim nächsten Lauf sind sie
aktiv.

Was für Deutsch anders ist, und warum:

- Umlaute und ß. Das englische Original zerlegte „fünf“ in „f“ und „nf“. Das
  Wortmuster hier kennt Unicode, ein deutsches Wort ist ein Wort.
- Großgeschriebene Substantive. Englisch zählt jedes großgeschriebene Wort
  mitten im Satz als Namen, also als etwas Konkretes. Deutsch schreibt jedes
  Substantiv groß, damit wäre jeder deutsche Satz „konkret“. Hier zählen nur
  echte Merkmale: Zahlen, Preise, Monate und Wochentage, Marken, Wörter mit
  Großbuchstaben in der Mitte (ChatGPT, LinkedIn) und @Handles.
- Wortlisten. Zahlwörter, Geldwörter, Spannungswörter, schwache Einstiege,
  Imperative und Ansprache, jeweils deutsch.
- Sprechtempo. Deutsche Wörter sind länger, es passen weniger in eine Sekunde.
  Standard sind 150 Wörter pro Minute. Das ist ein Startwert, keine Messung:
  Stopp die Zeit, während du ein Skript laut vorliest, und gib dein Tempo mit
  --wpm an.

Die Faustregeln wurden im Original an 74 englischen Hooks gemessen (siehe
hookscore.py). Diese Listen wenden dieselben Regeln auf Deutsch an und sind
nicht an deutschen Performance-Daten geprüft. Lies den Score als
Struktur-Check, nicht als Vorhersage.
"""

import re

# Ein Wort: Buchstaben (mit äöüß und anderen Akzenten), Ziffern, $, €, %,
# Apostrophe, Bindestriche. \w kennt in Python 3 Unicode.
WORD_RE = re.compile(r"[\w$€%'’-]+")

# Tausendertrenner: „18.000“ und „$18,000“ sind gesprochen eine Zahl.
THOUSANDS_RE = re.compile(r"(?<=\d)[.,](?=\d{3}\b)")


def words(text):
    return WORD_RE.findall(THOUSANDS_RE.sub("", text))


# ---------------------------------------------------------------- Spracherkennung

DE_MARKERS = {
    "ich", "du", "nicht", "und", "der", "die", "das", "ist", "mit", "ein",
    "eine", "einen", "dass", "wie", "auf", "für", "mir", "dir", "dich", "mich",
    "sich", "auch", "noch", "nur", "jetzt", "schon", "kein", "keine", "niemand",
    "keiner", "sagt", "hat", "habe", "hab", "hast", "bist", "sind", "war",
    "wird", "wenn", "aber", "oder", "zu", "von", "im", "den", "dem", "des",
    "es", "wir", "euch", "mein", "meine", "dein", "deine", "nie", "warum",
    "wieso", "weil", "heute", "früher", "deinen", "meinen", "nichts", "mal",
    "hier", "da", "doch", "statt", "ohne", "bei", "nach", "aus", "wer", "was",
    "stopp", "meiner", "meines", "meinem", "deiner", "deinem", "hatten",
    "hatte", "unter", "über", "wurde", "werden", "haben", "gibt", "kann",
    "muss", "soll", "macht", "mehr", "sehr", "immer", "alle", "jeder", "jede",
    "viele", "keinen", "bekommen", "gemacht", "lang", "gegen", "dafür",
}
EN_MARKERS = {
    "i", "you", "the", "and", "is", "not", "to", "of", "that", "this", "it",
    "my", "your", "for", "with", "are", "do", "don't", "dont", "nobody",
    "what", "how", "why", "never", "me", "we", "they", "have", "has", "had",
    "it's", "i'm", "you're", "can't", "here", "now", "used", "take", "takes",
    "just", "if", "but", "one", "every", "of", "on", "at", "from", "stop",
}
# „was“, „die“ und „war“ sind auch englische Wörter, in einem Hook aber viel
# öfter deutsch. „so“, „in“, „an“, „am“, „man“, „will“, „also“ sind
# mehrdeutig und stehen in keiner der beiden Listen.
EN_MARKERS -= {"was"}


def detect_lang(text, default="de"):
    """'de' oder 'en'. Bei Gleichstand gewinnt default (Deutsch)."""
    low = text.lower()
    toks = re.findall(r"[a-zäöüß'’]+", low)
    de = sum(t in DE_MARKERS for t in toks) + 2 * len(re.findall(r"[äöüß„]", low))
    # Deutsche Typografie: „80 %“ und „2.000 €“ setzen Leerzeichen bzw. Zeichen dahinter.
    de += 2 * len(re.findall(r"\d\s%|\d\s?€|\d\.\d{3}\b", text))
    en = sum(t in EN_MARKERS for t in toks)
    if de == en:
        return default
    return "de" if de > en else "en"


def resolve_lang(text, lang="auto"):
    return detect_lang(text) if lang in (None, "", "auto") else lang


# ---------------------------------------------------------------- Zahlen

# Zahlwörter zählen als konkret. „ein“, „eine“, „einmal“, „erste“ fehlen mit
# Absicht: Sie sind viel öfter Füllwort als Menge.
SPOKEN_NUMBERS = {
    "null", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun",
    "zehn", "elf", "zwölf", "zwanzig", "dreißig", "dreissig", "vierzig",
    "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig", "hundert",
    "tausend", "million", "millionen", "mio", "milliarde", "milliarden", "mrd",
    "tsd", "dutzend", "halb", "halbe", "halben", "hälfte", "doppelt",
    "doppelte", "doppelten", "verdoppelt", "verdreifacht", "dreifach",
    "zehnfach", "zweimal", "dreimal", "zehnmal", "hundertmal", "hunderte",
    "tausende", "zigtausend",
}
_NUM_STEM = (r"(?:ein|zwei|drei|vier|fünf|sech|sechs|sieb|sieben|acht|neun|"
             r"zehn|elf|zwölf|zwanzig|dreißig|dreissig|vierzig|fünfzig|"
             r"sechzig|siebzig|achtzig|neunzig|hundert|tausend|und)")
_COMPOUND_RE = re.compile(rf"^{_NUM_STEM}{{2,}}$")   # fünfundzwanzig, achtzehn


def is_spoken_number(token):
    t = token.lower()
    return t in SPOKEN_NUMBERS or bool(_COMPOUND_RE.match(t))


MONEY_WORDS = {
    "euro", "euros", "cent", "prozent", "umsatz", "umsätze", "gewinn",
    "gehalt", "miete", "honorar", "honorare", "rechnung", "budget", "preis",
    "preise", "stundensatz", "tagessatz", "verdient", "verdiene", "verdienst",
    "verdienen", "millionär", "millionärin", "brutto", "netto", "mrr",
    "dollar", "rendite", "provision", "angebotspreis",
}

# ---------------------------------------------------------------- Konkretheit

MONTHS_DAYS = {
    "januar", "jänner", "februar", "märz", "april", "mai", "juni", "juli",
    "august", "september", "oktober", "november", "dezember", "montag",
    "dienstag", "mittwoch", "donnerstag", "freitag", "samstag", "sonntag",
    "silvester", "weihnachten", "ostern",
}
BRANDS = {
    "instagram", "tiktok", "youtube", "linkedin", "facebook", "whatsapp",
    "google", "chatgpt", "openai", "claude", "gemini", "canva", "notion",
    "excel", "shopify", "amazon", "apple", "iphone", "meta", "netflix",
    "spotify", "capcut", "zoom", "slack", "teams", "midjourney", "perplexity",
}
_INNER_CAP_RE = re.compile(r"^[A-Za-zÄÖÜäöüß]*[a-zäöüß][A-ZÄÖÜ]")   # ChatGPT, iPhone
_ALNUM_RE = re.compile(r"^(?=.*[A-Za-zÄÖÜäöü])(?=.*\d)[\wÄÖÜäöüß-]+$")  # GPT-4, Q3


def proper_markers(text):
    """Was im Deutschen überprüfbar ist, ohne jedes Substantiv zu zählen."""
    found = []
    for raw in re.findall(r"@?[\w-]+", text):
        t = raw.strip("-")
        low = t.lower()
        if not t:
            continue
        if (raw.startswith("@") or low in MONTHS_DAYS or low in BRANDS
                or _INNER_CAP_RE.match(t)
                or (_ALNUM_RE.match(t) and not t[0].isdigit())):
            found.append(t)
    return sorted(set(found))


# ---------------------------------------------------------------- Spannung

# Wörter, die etwas aufs Spiel setzen.
STAKES = {
    "nicht", "nichts", "nie", "niemals", "niemand", "keiner", "kein", "keine",
    "keinen", "keinem", "keines", "nein", "falsch", "fehler", "verloren",
    "kostet", "kosten", "gekostet", "pleite", "gescheitert", "gefeuert",
    "gekündigt", "gelöscht", "ersetzt", "gratis", "kostenlos", "umsonst",
    "bezahlt", "zahlt", "gespart", "spart", "erste", "ersten", "erstes",
    "erster", "verboten", "illegal", "schlimmste", "schlimmsten", "hasse",
    "hasst", "gehasst", "verschwendet", "betrug", "abzocke", "lüge", "gelogen",
    "lügen", "wahrheit", "geheimnis", "geheim", "versteckt", "geklaut",
    "gestohlen", "bevor", "bis", "statt", "stattdessen", "anstatt", "aber",
    "außer", "ohne", "problem", "risiko", "gefahr", "gefährlich", "warnung",
    "bereue", "bereut", "wünschte", "sollte", "solltest", "noch", "schon",
    "nur", "eigentlich", "gegen", "vs", "versus", "früher", "stopp", "stop",
    "aufhören", "flop", "flops", "gefloppt", "floppen", "abgelehnt",
    "durchgefallen", "schuld", "spät",
}
# Gebeugte Formen: Jedes Wort, das mit einem dieser Stämme beginnt, zählt auch.
STAKE_STEMS = (
    "verlier", "verschwend", "kündig", "scheiter", "bereu", "lösch", "ersetz",
    "fehler", "kostenlo", "betrog", "abzock", "verbot", "warn", "gefähr",
    "riskier", "flopp", "versag", "gelog", "geklau", "gestohl", "pleite",
)


def is_stake(token):
    t = token.lower().strip("'’")
    return t in STAKES or (len(t) >= 5 and t.startswith(STAKE_STEMS))


# Trennbare Verben: „Hör auf“ ist ein Spannungs-Merkmal, verteilt auf zwei Wörter.
STAKE_PHRASES = re.compile(r"\b(?:hör|hört|hören sie)\s+(?:endlich\s+|sofort\s+)?auf\b"
                           r"|\bzu spät\b|\bnicht mehr\b", re.IGNORECASE)


def stake_phrases(text):
    """[(Wortposition, an der die Wendung beginnt, Wendung)]."""
    return [(len(words(text[:m.start()])), m.group(0).lower())
            for m in STAKE_PHRASES.finditer(text)]


# ---------------------------------------------------------------- Einstiege

# Einstiege, die die erste Sekunde mit nichts verbringen. Verglichen als ganze
# Wörter mit den ersten ein bis zwei Wörtern des Hooks.
WEAK_OPENERS = [
    "also", "ok", "okay", "hey", "hi", "hallo", "servus", "moin", "leute",
    "yo", "na", "naja", "ja", "gut", "so", "heute", "ehrlich", "ähm", "äh",
    "einfach", "kurz", "lass", "lasst", "ich wollte", "ich will",
    "ich möchte", "ich zeige", "ich zeig", "eine der", "einer der",
    "hast du", "habt ihr", "kennst du", "kennt ihr", "weißt du", "wisst ihr",
    "bist du", "seid ihr", "in diesem", "im heutigen", "es gibt", "das ist",
    "dies ist", "es ist", "wenn es", "als", "willkommen", "herzlich",
    "mein name", "wie ihr", "wie du", "ihr lieben",
]

# Imperative, die den Platz ganz vorn verdienen.
IMPERATIVES = {
    "hör", "hört", "stopp", "stop", "klau", "klaut", "kopier", "kopiere",
    "lösch", "lösche", "probier", "probiere", "versuch", "schau", "schaut",
    "guck", "lies", "lest", "speicher", "speichere", "nutz", "nutze", "bau",
    "mach", "macht", "schreib", "schick", "nimm", "starte", "kündige",
    "vergiss", "vergesst", "spar", "frag", "rechne", "merk", "teste", "prüf",
    "tu", "sag", "poste", "nie", "niemals", "immer",
}

YOU_RE = re.compile(r"\b(?:du|dir|dich|dein|deine|deinen|deinem|deiner|deines|"
                    r"euch|euer|eure|euren|eurem|eurer|ihr)\b", re.IGNORECASE)
YOU_FORMAL_RE = re.compile(r"(?<=\w )\b(?:Sie|Ihnen|Ihr|Ihre|Ihren|Ihrem|Ihrer)\b")
ME_RE = re.compile(r"\b(?:ich|mein|meine|meinen|meinem|meiner|meines|mir|mich|"
                   r"wir|uns|unser|unsere|unseren|unserem)\b", re.IGNORECASE)

# ---------------------------------------------------------------- K.-o.-Gründe

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:stopp?\b,?\s*(?:nicht\s+)?(?:weiter)?scroll|hör auf zu scrollen|"
                r"nicht (?:weiter)?scrollen|scroll nicht weiter)"),
     "Startet mit „hör auf zu scrollen“. Wer um Aufmerksamkeit bittet, beweist, dass er sie nicht verdient hat."),
    (re.compile(r"(?i)\b(?:in diesem (?:video|reel|beitrag|post)|im heutigen (?:video|reel)|"
                r"in dem heutigen video|heute zeig(?:e)? ich (?:dir|euch)|"
                r"ich zeig(?:e)? (?:dir|euch) heute|ich zeig(?:e)? (?:dir|euch),? wie)\b"),
     "Video-Vorrede. Streichen und mit dem Ergebnis anfangen."),
    (re.compile(r"(?i)^\s*(?:hallo|hallöchen|servus|moin|hey leute|hi leute|"
                r"herzlich willkommen|willkommen)\b"),
     "Begrüßung. Niemand ist in den Feed gekommen, um begrüßt zu werden."),
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll)"),
     "Startet mit „stop scrolling“. Wer um Aufmerksamkeit bittet, beweist, dass er sie nicht verdient hat."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how)\b"),
     "Video-Vorrede (englisch). Streichen und mit dem Ergebnis anfangen."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up )"),
     "Begrüßung. Niemand ist in den Feed gekommen, um begrüßt zu werden."),
    (re.compile(r"(?:^|\s)#[\wäöüß]+"),
     "Hashtag im Hook. Hashtags gehören, wenn überhaupt, ans Ende der Caption."),
    (re.compile(r"[\U0001F300-\U0001FAFF☀-➿]"),
     "Emoji im Hook. Bildschirmtext in Hook-Größe hat Platz für Wörter oder für ein Emoji, nicht für beides."),
]

# ---------------------------------------------------------------- detect.py

# Umgangssprache, die ein Mensch beim Tippen nutzt und ein Modell selten:
# Verkürzungen (gibt's, hab), Füllpartikel (halt, eh, mal).
COLLOQUIAL_RE = re.compile(
    r"\b\w+['’]s\b|\b(?:hab|habs|nen|'nen|ne|nix|nich|grad|halt|eh|mal|echt|ach|"
    r"tja|naja|krass|quasi|irgendwie|ziemlich|okay|ok|klar|jo|jep|nö|na)\b",
    re.IGNORECASE)
PRONOUNS_RE = re.compile(
    r"\b(?:ich|mich|mir|mein|meine|meinen|meinem|meiner|wir|uns|unser|unsere|"
    r"du|dich|dir|dein|deine|deinen|deinem|deiner|euch|euer|eure)\b", re.IGNORECASE)

# ---------------------------------------------------------------- beats.py

STOPWORDS = {
    "der", "die", "das", "den", "dem", "des", "ein", "eine", "einen", "einem",
    "einer", "eines", "und", "oder", "aber", "wenn", "dass", "zu", "von",
    "mit", "für", "auf", "in", "im", "an", "am", "ist", "sind", "war", "hat",
    "habe", "hab", "hast", "ich", "du", "er", "sie", "es", "wir", "ihr",
    "mir", "dir", "mich", "dich", "mein", "meine", "dein", "deine", "uns",
    "so", "nur", "nicht", "kein", "keine", "ja", "nein", "auch", "noch",
    "schon", "jetzt", "hier", "da", "was", "wie", "bei", "aus", "nach", "um",
    "mal", "doch", "dann", "denn", "weil", "als", "man", "sich", "es",
}

DEFAULT_WPM = 150
