"""مولّد تلقائياً — مكتبة smsutil لـ APL.

مكتبة smsutil للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smsutil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMSUTIL_FUNCS = {
    "سمسوتيل_جزء": "smsutil.Part",
    "سمسوتيل_جسم_قسّم": "smsutil.gsm_split",
    "سمسوتيل_ديكود": "smsutil.decode",
    "سمسوتيل_قسّم": "smsutil.split",
    "سمسوتيل_قسّم_نتيجة": "smsutil.SplitResult",
    "سمسوتيل_كوديكس_GSM_0338_تدفق_ريدير": "smsutil.codecs.GSM0338StreamReader",
    "سمسوتيل_كوديكس_GSM_0338_تدفق_وريتير": "smsutil.codecs.GSM0338StreamWriter",
    "سمسوتيل_كوديكس_GSM_0338_كوديك": "smsutil.codecs.GSM0338Codec",
    "سمسوتيل_كوديكس_GSM_0338_كوديك_ديكود": "smsutil.codecs.GSM0338Codec.decode",
    "سمسوتيل_كوديكس_GSM_0338_كوديك_ينكود": "smsutil.codecs.GSM0338Codec.encode",
    "سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ديكودير": "smsutil.codecs.GSM0338IncrementalDecoder",
    "سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ديكودير_ديكود": "smsutil.codecs.GSM0338IncrementalDecoder.decode",
    "سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ينكودير": "smsutil.codecs.GSM0338IncrementalEncoder",
    "سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ينكودير_ينكود": "smsutil.codecs.GSM0338IncrementalEncoder.encode",
    "سمسوتيل_كوديكس_ديكود_جسم_0338": "smsutil.codecs.decode_gsm0338",
    "سمسوتيل_كوديكس_سيرتش_جسم_0338": "smsutil.codecs.search_gsm0338",
    "سمسوتيل_كوديكس_هل_فاليد_جسم": "smsutil.codecs.is_valid_gsm",
    "سمسوتيل_ونيكود_قسّم": "smsutil.unicode_split",
    "سمسوتيل_ينكود": "smsutil.encode",
}

SMSUTIL_CONSTS = {
    "سمسوتيل_GSM_EXT_تشارسيت": "smsutil.GSM_EXT_CHARSET",
    "سمسوتيل_GSM_MULTI_PART_BYTES": "smsutil.GSM_MULTI_PART_BYTES",
    "سمسوتيل_GSM_سينجل_PART_BYTES": "smsutil.GSM_SINGLE_PART_BYTES",
    "سمسوتيل_كوديكس_GSM_BASIC_تشارسيت": "smsutil.codecs.GSM_BASIC_CHARSET",
    "سمسوتيل_كوديكس_GSM_EXT_تشارسيت": "smsutil.codecs.GSM_EXT_CHARSET",
    "سمسوتيل_كوديكس_GSM_تشارسيت": "smsutil.codecs.GSM_CHARSET",
    "سمسوتيل_ونيكود_MULTI_PART_BYTES": "smsutil.UNICODE_MULTI_PART_BYTES",
    "سمسوتيل_ونيكود_سينجل_PART_BYTES": "smsutil.UNICODE_SINGLE_PART_BYTES",
}

IMPORT_MODULES = ['smsutil', 'smsutil.codecs']
IMPORT_CHECK = r"(?<![\w.])(?:smsutil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMSUTIL_HELP = [
    "# smsutil - مكتبة smsutil للغة APL",
]

_SMSUTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smsutil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMSUTIL_CONSTS:
        return SMSUTIL_CONSTS[word]
    if word in SMSUTIL_FUNCS:
        return SMSUTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMSUTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMSUTIL_TOKEN.sub(_smsutil_replace, text)
