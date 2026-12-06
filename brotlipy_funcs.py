"""مولّد تلقائياً — مكتبة brotlipy لـ APL.

مكتبة brotlipy — مكتبة brotli للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية brotli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BROTLIPY_FUNCS = {
    "بروتلي_خطأ": "brotli.error",
    "بروتلي_ديكومبريسور": "brotli.Decompressor",
    "بروتلي_ديكومبريسور_بروسيس": "brotli.Decompressor.process",
    "بروتلي_ديكومبريسور_كان_اكسيبت_مور_بيانات": "brotli.Decompressor.can_accept_more_data",
    "بروتلي_ديكومبريسور_هل_فينيشيد": "brotli.Decompressor.is_finished",
    "بروتلي_كومبريس": "brotli.compress",
    "بروتلي_كومبريسور": "brotli.Compressor",
    "بروتلي_كومبريسور_بروسيس": "brotli.Compressor.process",
    "بروتلي_كومبريسور_فلوش": "brotli.Compressor.flush",
    "بروتلي_كومبريسور_فينيش": "brotli.Compressor.finish",
}

BROTLIPY_CONSTS = {
    "بروتلي_MODE_FONT": "brotli.MODE_FONT",
    "بروتلي_MODE_TEXT": "brotli.MODE_TEXT",
    "بروتلي_MODE_جينيريك": "brotli.MODE_GENERIC",
}

IMPORT_MODULES = ['brotli']
IMPORT_CHECK = r"(?<![\w.])(?:brotli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BROTLIPY_HELP = [
    "# brotlipy - مكتبة brotlipy — مكتبة brotli للغة APL للغة APL",
]

_BROTLIPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _brotlipy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BROTLIPY_CONSTS:
        return BROTLIPY_CONSTS[word]
    if word in BROTLIPY_FUNCS:
        return BROTLIPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BROTLIPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BROTLIPY_TOKEN.sub(_brotlipy_replace, text)
