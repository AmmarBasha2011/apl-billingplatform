"""مولّد تلقائياً — مكتبة billingplatform لـ APL.

مكتبة billingplatform للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية billingplatform، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BILLINGPLATFORM_FUNCS = {
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم": "billingplatform.api.BillingPlatform",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_إنشاء": "billingplatform.api.BillingPlatform.create",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_احذف": "billingplatform.api.BillingPlatform.delete",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_باج_كويري": "billingplatform.api.BillingPlatform.page_query",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_بولك_ريتريف_ريكويست": "billingplatform.api.BillingPlatform.bulk_retrieve_request",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_بولك_كويري_ريكويست": "billingplatform.api.BillingPlatform.bulk_query_request",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_حدّث": "billingplatform.api.BillingPlatform.update",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_ريتريف_حسب_كويري": "billingplatform.api.BillingPlatform.retrieve_by_query",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_ريتريف_حسب_يد": "billingplatform.api.BillingPlatform.retrieve_by_id",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_كويري": "billingplatform.api.BillingPlatform.query",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_لوجاوت": "billingplatform.api.BillingPlatform.logout",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_وبسيرت": "billingplatform.api.BillingPlatform.upsert",
    "بيلينجبلاتفورم_ابي_بيلينج_بلاتفورم_ونديليت": "billingplatform.api.BillingPlatform.undelete",
    "بيلينجبلاتفورم_يكسيبتيونس_بيلينج_بلاتفورم_400_استثناء": "billingplatform.exceptions.BillingPlatform400Exception",
    "بيلينجبلاتفورم_يكسيبتيونس_بيلينج_بلاتفورم_401_استثناء": "billingplatform.exceptions.BillingPlatform401Exception",
    "بيلينجبلاتفورم_يكسيبتيونس_بيلينج_بلاتفورم_404_استثناء": "billingplatform.exceptions.BillingPlatform404Exception",
    "بيلينجبلاتفورم_يكسيبتيونس_بيلينج_بلاتفورم_429_استثناء": "billingplatform.exceptions.BillingPlatform429Exception",
    "بيلينجبلاتفورم_يكسيبتيونس_بيلينج_بلاتفورم_500_استثناء": "billingplatform.exceptions.BillingPlatform500Exception",
    "بيلينجبلاتفورم_يكسيبتيونس_بيلينج_بلاتفورم_استثناء": "billingplatform.exceptions.BillingPlatformException",
}

BILLINGPLATFORM_CONSTS = {
}

IMPORT_MODULES = ['billingplatform', 'billingplatform.api', 'billingplatform.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:billingplatform)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BILLINGPLATFORM_HELP = [
    "# billingplatform - مكتبة billingplatform للغة APL",
]

_BILLINGPLATFORM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _billingplatform_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BILLINGPLATFORM_CONSTS:
        return BILLINGPLATFORM_CONSTS[word]
    if word in BILLINGPLATFORM_FUNCS:
        return BILLINGPLATFORM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BILLINGPLATFORM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BILLINGPLATFORM_TOKEN.sub(_billingplatform_replace, text)
