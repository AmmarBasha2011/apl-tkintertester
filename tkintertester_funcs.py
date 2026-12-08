"""مولّد تلقائياً — مكتبة tkintertester لـ APL.

مكتبة tkintertester للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tkintertester، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TKINTERTESTER_FUNCS = {
    "تكينتيرتيستير_جلب_روت": "tkintertester.get_root",
    "تكينتيرتيستير_هارنيس_أضف_تيست": "tkintertester.harness.add_test",
    "تكينتيرتيستير_هارنيس_اتاتش_هارنيس": "tkintertester.harness.attach_harness",
    "تكينتيرتيستير_هارنيس_اكتب_ريسولتس": "tkintertester.harness.write_results",
    "تكينتيرتيستير_هارنيس_برينت_ريسولتس": "tkintertester.harness.print_results",
    "تكينتيرتيستير_هارنيس_جلب_ريسولتس": "tkintertester.harness.get_results",
    "تكينتيرتيستير_هارنيس_شغّل_هوست": "tkintertester.harness.run_host",
    "تكينتيرتيستير_هارنيس_شو_ريسولتس": "tkintertester.harness.show_results",
    "تكينتيرتيستير_هارنيس_ضبط_ريسيتفن": "tkintertester.harness.set_resetfn",
    "تكينتيرتيستير_هارنيس_ضبط_مهلة": "tkintertester.harness.set_timeout",
    "تكينتيرتيستير_هارنيس_كويت": "tkintertester.harness.quit",
}

TKINTERTESTER_CONSTS = {
}

IMPORT_MODULES = ['tkintertester', 'tkintertester.harness']
IMPORT_CHECK = r"(?<![\w.])(?:tkintertester)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TKINTERTESTER_HELP = [
    "# tkintertester - مكتبة tkintertester للغة APL",
]

_TKINTERTESTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tkintertester_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TKINTERTESTER_CONSTS:
        return TKINTERTESTER_CONSTS[word]
    if word in TKINTERTESTER_FUNCS:
        return TKINTERTESTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TKINTERTESTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TKINTERTESTER_TOKEN.sub(_tkintertester_replace, text)
