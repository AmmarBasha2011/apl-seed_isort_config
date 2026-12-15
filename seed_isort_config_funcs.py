"""مولّد تلقائياً — مكتبة seed_isort_config لـ APL.

مكتبة seed_isort_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seed_isort_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEED_ISORT_CONFIG_FUNCS = {
    "سيد_يسورت_إعداد_تومل_حمّل": "seed_isort_config.toml_load",
    "سيد_يسورت_إعداد_تومل_فرّغ": "seed_isort_config.toml_dump",
    "سيد_يسورت_إعداد_ثيرد_بارتي_يمبورتس": "seed_isort_config.third_party_imports",
    "سيد_يسورت_إعداد_فيسيتور": "seed_isort_config.Visitor",
    "سيد_يسورت_إعداد_فيسيتور_فيسيت_يمبورت": "seed_isort_config.Visitor.visit_Import",
    "سيد_يسورت_إعداد_فيسيتور_فيسيت_يمبورت_فروم": "seed_isort_config.Visitor.visit_ImportFrom",
    "سيد_يسورت_إعداد_مين": "seed_isort_config.main",
    "سيد_يسورت_إعداد_يني_حمّل": "seed_isort_config.ini_load",
    "سيد_يسورت_إعداد_يني_فرّغ": "seed_isort_config.ini_dump",
}

SEED_ISORT_CONFIG_CONSTS = {
}

IMPORT_MODULES = ['seed_isort_config']
IMPORT_CHECK = r"(?<![\w.])(?:seed_isort_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEED_ISORT_CONFIG_HELP = [
    "# seed_isort_config - مكتبة seed_isort_config للغة APL",
]

_SEED_ISORT_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seed_isort_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEED_ISORT_CONFIG_CONSTS:
        return SEED_ISORT_CONFIG_CONSTS[word]
    if word in SEED_ISORT_CONFIG_FUNCS:
        return SEED_ISORT_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEED_ISORT_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEED_ISORT_CONFIG_TOKEN.sub(_seed_isort_config_replace, text)
