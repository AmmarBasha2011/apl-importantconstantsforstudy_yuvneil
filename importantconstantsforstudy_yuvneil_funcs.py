"""مولّد تلقائياً — مكتبة importantconstantsforstudy_yuvneil لـ APL.

مكتبة constants للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية constants، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_FUNCS = {
    "كونستانتس_فونكتيونس_اوت": "constants.functions.out",
    "كونستانتس_فونكتيونس_جيتين": "constants.functions.getin",
    "كونستانتس_قيم_اري": "constants.values.area",
    "كونستانتس_قيم_سجل": "constants.values.log",
    "كونستانتس_قيم_يكسب": "constants.values.exp",
}

IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_CONSTS = {
    "كونستانتس_قيم_G": "constants.values.G",
}

IMPORT_MODULES = ['constants', 'constants.functions', 'constants.values']
IMPORT_CHECK = r"(?<![\w.])(?:constants)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_HELP = [
    "# importantconstantsforstudy_yuvneil - مكتبة constants للغة APL",
]

_IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _importantconstantsforstudy_yuvneil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_CONSTS:
        return IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_CONSTS[word]
    if word in IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_FUNCS:
        return IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMPORTANTCONSTANTSFORSTUDY_YUVNEIL_TOKEN.sub(_importantconstantsforstudy_yuvneil_replace, text)
