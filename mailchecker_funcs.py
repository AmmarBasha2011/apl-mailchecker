"""مولّد تلقائياً — مكتبة mailchecker لـ APL.

مكتبة MailChecker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية MailChecker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILCHECKER_FUNCS = {
    "ميل_تشيكير_ميل_تشيكير": "MailChecker.MailChecker",
    "ميل_تشيكير_ميل_تشيكير_أضف_كوستوم_دومينس": "MailChecker.MailChecker.add_custom_domains",
    "ميل_تشيكير_ميل_تشيكير_كل_دومين_سوفيكسيس": "MailChecker.MailChecker.all_domain_suffixes",
    "ميل_تشيكير_ميل_تشيكير_هل_بلاكليستيد": "MailChecker.MailChecker.is_blacklisted",
    "ميل_تشيكير_ميل_تشيكير_هل_فاليد": "MailChecker.MailChecker.is_valid",
    "ميل_تشيكير_ميل_تشيكير_هل_فاليد_يميل_فورمات": "MailChecker.MailChecker.is_valid_email_format",
}

MAILCHECKER_CONSTS = {
}

IMPORT_MODULES = ['MailChecker']
IMPORT_CHECK = r"(?<![\w.])(?:MailChecker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILCHECKER_HELP = [
    "# mailchecker - مكتبة MailChecker للغة APL",
]

_MAILCHECKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailchecker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILCHECKER_CONSTS:
        return MAILCHECKER_CONSTS[word]
    if word in MAILCHECKER_FUNCS:
        return MAILCHECKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILCHECKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILCHECKER_TOKEN.sub(_mailchecker_replace, text)
