"""مولّد تلقائياً — مكتبة pdpyras لـ APL.

مكتبة pdpyras للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdpyras، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDPYRAS_FUNCS = {
    "بدبيراس_API_سيسيون": "pdpyras.APISession",
    "بدبيراس_API_سيسيون_بريبار_هيديرس": "pdpyras.APISession.prepare_headers",
    "بدبيراس_API_سيسيون_بعد_ضبط_ابي_مفتاح": "pdpyras.APISession.after_set_api_key",
    "بدبيراس_API_سيسيون_بوستبروسيس": "pdpyras.APISession.postprocess",
    "بدبيراس_API_سيسيون_بيرسيست": "pdpyras.APISession.persist",
    "بدبيراس_API_سيسيون_تكرار_كل": "pdpyras.APISession.iter_all",
    "بدبيراس_API_سيسيون_تكرار_كورسور": "pdpyras.APISession.iter_cursor",
    "بدبيراس_API_سيسيون_جبوت": "pdpyras.APISession.jput",
    "بدبيراس_API_سيسيون_جبوست": "pdpyras.APISession.jpost",
    "بدبيراس_API_سيسيون_جد": "pdpyras.APISession.find",
    "بدبيراس_API_سيسيون_جيت": "pdpyras.APISession.jget",
    "بدبيراس_API_سيسيون_ربوت": "pdpyras.APISession.rput",
    "بدبيراس_API_سيسيون_ربوست": "pdpyras.APISession.rpost",
    "بدبيراس_API_سيسيون_رجيت": "pdpyras.APISession.rget",
    "بدبيراس_API_سيسيون_رديليت": "pdpyras.APISession.rdelete",
    "بدبيراس_API_سيسيون_قائمة_كل": "pdpyras.APISession.list_all",
    "بدبيراس_API_سيسيون_قاموس_كل": "pdpyras.APISession.dict_all",
    "بدبيراس_PD_سيرفير_خطأ": "pdpyras.PDServerError",
    "بدبيراس_PD_سيسيون": "pdpyras.PDSession",
    "بدبيراس_PD_سيسيون_بريبار_هيديرس": "pdpyras.PDSession.prepare_headers",
    "بدبيراس_PD_سيسيون_بعد_ضبط_ابي_مفتاح": "pdpyras.PDSession.after_set_api_key",
    "بدبيراس_PD_سيسيون_بوستبروسيس": "pdpyras.PDSession.postprocess",
    "بدبيراس_PD_سيسيون_ريكويست": "pdpyras.PDSession.request",
    "بدبيراس_PD_سيسيون_كولدون_عامل": "pdpyras.PDSession.cooldown_factor",
    "بدبيراس_PD_سيسيون_نورماليز_بارامس": "pdpyras.PDSession.normalize_params",
    "بدبيراس_PD_سيسيون_نورماليز_ورل": "pdpyras.PDSession.normalize_url",
    "بدبيراس_PD_كلينت_خطأ": "pdpyras.PDClientError",
    "بدبيراس_URL_خطأ": "pdpyras.URLError",
    "بدبيراس_آخر_4": "pdpyras.last_4",
    "بدبيراس_اوتو_جسون": "pdpyras.auto_json",
    "بدبيراس_بدهتب_خطأ": "pdpyras.PDHTTPError",
    "بدبيراس_بلورال_اسم": "pdpyras.plural_name",
    "بدبيراس_ترونكات_نص": "pdpyras.truncate_text",
    "بدبيراس_تري_ديكودينج": "pdpyras.try_decoding",
    "بدبيراس_تشانج_يفينتس_API_سيسيون": "pdpyras.ChangeEventsAPISession",
    "بدبيراس_تشانج_يفينتس_API_سيسيون_بريبار_هيديرس": "pdpyras.ChangeEventsAPISession.prepare_headers",
    "بدبيراس_تشانج_يفينتس_API_سيسيون_سوبميت": "pdpyras.ChangeEventsAPISession.submit",
    "بدبيراس_تشانج_يفينتس_API_سيسيون_سيند_تشانج_يفينت": "pdpyras.ChangeEventsAPISession.send_change_event",
    "بدبيراس_ديبريكاتيد_كوارج": "pdpyras.deprecated_kwarg",
    "بدبيراس_ريساورك_ورل": "pdpyras.resource_url",
    "بدبيراس_ريكويريس_سوكسيس": "pdpyras.requires_success",
    "بدبيراس_سوكسيسفول_ريسبونس": "pdpyras.successful_response",
    "بدبيراس_سينجولار_اسم": "pdpyras.singular_name",
    "بدبيراس_كانونيكال_مسار": "pdpyras.canonical_path",
    "بدبيراس_نورماليز_ورل": "pdpyras.normalize_url",
    "بدبيراس_هتب_خطأ_ميساج": "pdpyras.http_error_message",
    "بدبيراس_هل_مسار_بارام": "pdpyras.is_path_param",
    "بدبيراس_ورابيد_ينتيتيس": "pdpyras.wrapped_entities",
    "بدبيراس_ونوراب": "pdpyras.unwrap",
    "بدبيراس_يفينتس_API_سيسيون": "pdpyras.EventsAPISession",
    "بدبيراس_يفينتس_API_سيسيون_اكنوليدج": "pdpyras.EventsAPISession.acknowledge",
    "بدبيراس_يفينتس_API_سيسيون_بريبار_هيديرس": "pdpyras.EventsAPISession.prepare_headers",
    "بدبيراس_يفينتس_API_سيسيون_بوست": "pdpyras.EventsAPISession.post",
    "بدبيراس_يفينتس_API_سيسيون_تريجير": "pdpyras.EventsAPISession.trigger",
    "بدبيراس_يفينتس_API_سيسيون_ريسولف": "pdpyras.EventsAPISession.resolve",
    "بدبيراس_يفينتس_API_سيسيون_سيند_يفينت": "pdpyras.EventsAPISession.send_event",
    "بدبيراس_ينتيتي_ورابيرس": "pdpyras.entity_wrappers",
    "بدبيراس_يندبوينت_مطابقات": "pdpyras.endpoint_matches",
    "بدبيراس_ينفير_ينتيتي_غلاف": "pdpyras.infer_entity_wrapper",
}

PDPYRAS_CONSTS = {
    "بدبيراس_TEXT_LEN_LIMIT": "pdpyras.TEXT_LEN_LIMIT",
    "بدبيراس_ريكويستس_فيرسيون": "pdpyras.REQUESTS_VERSION",
    "بدبيراس_مهلة": "pdpyras.TIMEOUT",
    "بدبيراس_يتيراتيون_LIMIT": "pdpyras.ITERATION_LIMIT",
}

IMPORT_MODULES = ['pdpyras']
IMPORT_CHECK = r"(?<![\w.])(?:pdpyras)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDPYRAS_HELP = [
    "# pdpyras - مكتبة pdpyras للغة APL",
]

_PDPYRAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdpyras_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDPYRAS_CONSTS:
        return PDPYRAS_CONSTS[word]
    if word in PDPYRAS_FUNCS:
        return PDPYRAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDPYRAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDPYRAS_TOKEN.sub(_pdpyras_replace, text)
