"""مولّد تلقائياً — مكتبة brotlipy لـ APL.

مكتبة brotli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية brotli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BROTLIPY_FUNCS = {
    "بروتلي_بروتلي_بروتلي_ينكودير_نمط": "brotli.brotli.BrotliEncoderMode",
    "بروتلي_بروتلي_خطأ": "brotli.brotli.Error",
    "بروتلي_بروتلي_ديكومبريس": "brotli.brotli.decompress",
    "بروتلي_بروتلي_ديكومبريسور": "brotli.brotli.Decompressor",
    "بروتلي_بروتلي_ديكومبريسور_ديكومبريس": "brotli.brotli.Decompressor.decompress",
    "بروتلي_بروتلي_ديكومبريسور_فلوش": "brotli.brotli.Decompressor.flush",
    "بروتلي_بروتلي_ديكومبريسور_فينيش": "brotli.brotli.Decompressor.finish",
    "بروتلي_بروتلي_كومبريس": "brotli.brotli.compress",
    "بروتلي_بروتلي_كومبريسور": "brotli.brotli.Compressor",
    "بروتلي_بروتلي_كومبريسور_فلوش": "brotli.brotli.Compressor.flush",
    "بروتلي_بروتلي_كومبريسور_فينيش": "brotli.brotli.Compressor.finish",
    "بروتلي_بروتلي_كومبريسور_كومبريس": "brotli.brotli.Compressor.compress",
}

BROTLIPY_CONSTS = {
    "بروتلي_MODE_FONT": "brotli.MODE_FONT",
    "بروتلي_MODE_TEXT": "brotli.MODE_TEXT",
    "بروتلي_MODE_جينيريك": "brotli.MODE_GENERIC",
    "بروتلي_افتراضي_MODE": "brotli.DEFAULT_MODE",
    "بروتلي_بروتلي_MODE_FONT": "brotli.brotli.MODE_FONT",
    "بروتلي_بروتلي_MODE_TEXT": "brotli.brotli.MODE_TEXT",
    "بروتلي_بروتلي_MODE_جينيريك": "brotli.brotli.MODE_GENERIC",
    "بروتلي_بروتلي_افتراضي_MODE": "brotli.brotli.DEFAULT_MODE",
    "بروتلي_بروتلي_بروتلي_ينكودير_نمط_FONT": "brotli.brotli.BrotliEncoderMode.FONT",
    "بروتلي_بروتلي_بروتلي_ينكودير_نمط_TEXT": "brotli.brotli.BrotliEncoderMode.TEXT",
    "بروتلي_بروتلي_بروتلي_ينكودير_نمط_جينيريك": "brotli.brotli.BrotliEncoderMode.GENERIC",
}

IMPORT_MODULES = ['brotli', 'brotli.brotli']
IMPORT_CHECK = r"(?<![\w.])(?:brotli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BROTLIPY_HELP = [
    "# brotlipy - مكتبة brotli للغة APL",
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
