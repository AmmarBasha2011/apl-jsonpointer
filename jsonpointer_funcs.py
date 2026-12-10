"""مولّد تلقائياً — مكتبة jsonpointer لـ APL.

مكتبة jsonpointer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonpointer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONPOINTER_FUNCS = {
    "جسونبوينتير_بيرويس": "jsonpointer.pairwise",
    "جسونبوينتير_جسون_بوينتير": "jsonpointer.JsonPointer",
    "جسونبوينتير_جسون_بوينتير_إلى_آخر": "jsonpointer.JsonPointer.to_last",
    "جسونبوينتير_جسون_بوينتير_اربط": "jsonpointer.JsonPointer.join",
    "جسونبوينتير_جسون_بوينتير_استثناء": "jsonpointer.JsonPointerException",
    "جسونبوينتير_جسون_بوينتير_جلب": "jsonpointer.JsonPointer.get",
    "جسونبوينتير_جسون_بوينتير_جلب_أجزاء": "jsonpointer.JsonPointer.get_parts",
    "جسونبوينتير_جسون_بوينتير_جلب_جزء": "jsonpointer.JsonPointer.get_part",
    "جسونبوينتير_جسون_بوينتير_ريسولف": "jsonpointer.JsonPointer.resolve",
    "جسونبوينتير_جسون_بوينتير_ضبط": "jsonpointer.JsonPointer.set",
    "جسونبوينتير_جسون_بوينتير_فروم_أجزاء": "jsonpointer.JsonPointer.from_parts",
    "جسونبوينتير_جسون_بوينتير_والك": "jsonpointer.JsonPointer.walk",
    "جسونبوينتير_جسون_بوينتير_يحتوي": "jsonpointer.JsonPointer.contains",
    "جسونبوينتير_ريسولف_بوينتير": "jsonpointer.resolve_pointer",
    "جسونبوينتير_ضبط_بوينتير": "jsonpointer.set_pointer",
    "جسونبوينتير_نهاية_من_قائمة": "jsonpointer.EndOfList",
    "جسونبوينتير_ونيسكاب": "jsonpointer.unescape",
    "جسونبوينتير_يسكاب": "jsonpointer.escape",
}

JSONPOINTER_CONSTS = {
    "جسونبوينتير_فيربوس_يكسيبتيونس": "jsonpointer.VERBOSE_EXCEPTIONS",
}

IMPORT_MODULES = ['jsonpointer']
IMPORT_CHECK = r"(?<![\w.])(?:jsonpointer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONPOINTER_HELP = [
    "# jsonpointer - مكتبة jsonpointer للغة APL",
]

_JSONPOINTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonpointer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONPOINTER_CONSTS:
        return JSONPOINTER_CONSTS[word]
    if word in JSONPOINTER_FUNCS:
        return JSONPOINTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONPOINTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONPOINTER_TOKEN.sub(_jsonpointer_replace, text)
