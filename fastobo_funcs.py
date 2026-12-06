"""مولّد تلقائياً — مكتبة fastobo لـ APL.

مكتبة fastobo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastobo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTOBO_FUNCS = {
    "فاستوبو_فاستوبو_تكرار": "fastobo.fastobo.iter",
    "فاستوبو_فاستوبو_حمّل": "fastobo.fastobo.load",
    "فاستوبو_فاستوبو_حمّل_جراف": "fastobo.fastobo.load_graph",
    "فاستوبو_فاستوبو_فرّغ_جراف": "fastobo.fastobo.dump_graph",
    "فاستوبو_فاستوبو_فرّغ_ول": "fastobo.fastobo.dump_owl",
    "فاستوبو_فاستوبو_لودس": "fastobo.fastobo.loads",
}

FASTOBO_CONSTS = {
}

IMPORT_MODULES = ['fastobo', 'fastobo.fastobo']
IMPORT_CHECK = r"(?<![\w.])(?:fastobo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTOBO_HELP = [
    "# fastobo - مكتبة fastobo للغة APL",
]

_FASTOBO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastobo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTOBO_CONSTS:
        return FASTOBO_CONSTS[word]
    if word in FASTOBO_FUNCS:
        return FASTOBO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTOBO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTOBO_TOKEN.sub(_fastobo_replace, text)
