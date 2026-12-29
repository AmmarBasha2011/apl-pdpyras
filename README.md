Last updated: 2026-12-04

# مكتبة pdpyras للغة APL

مكتبة pdpyras للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdpyras`.

## التثبيت

```
عمار مكتبة تحميل pdpyras
```

أو من داخل مشروعك:

```apl
استورد pdpyras
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdpyras`، فلازم تكون متسطبة:

```
pip install pdpyras
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 59، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بدبيراس_API_سيسيون` | `pdpyras.APISession` | دالة |
| `بدبيراس_API_سيسيون_بريبار_هيديرس` | `pdpyras.APISession.prepare_headers` | دالة |
| `بدبيراس_API_سيسيون_بعد_ضبط_ابي_مفتاح` | `pdpyras.APISession.after_set_api_key` | دالة |
| `بدبيراس_API_سيسيون_بوستبروسيس` | `pdpyras.APISession.postprocess` | دالة |
| `بدبيراس_API_سيسيون_بيرسيست` | `pdpyras.APISession.persist` | دالة |
| `بدبيراس_API_سيسيون_تكرار_كل` | `pdpyras.APISession.iter_all` | دالة |
| `بدبيراس_API_سيسيون_تكرار_كورسور` | `pdpyras.APISession.iter_cursor` | دالة |
| `بدبيراس_API_سيسيون_جبوت` | `pdpyras.APISession.jput` | دالة |
| `بدبيراس_API_سيسيون_جبوست` | `pdpyras.APISession.jpost` | دالة |
| `بدبيراس_API_سيسيون_جد` | `pdpyras.APISession.find` | دالة |
| `بدبيراس_API_سيسيون_جيت` | `pdpyras.APISession.jget` | دالة |
| `بدبيراس_API_سيسيون_ربوت` | `pdpyras.APISession.rput` | دالة |
| `بدبيراس_API_سيسيون_ربوست` | `pdpyras.APISession.rpost` | دالة |
| `بدبيراس_API_سيسيون_رجيت` | `pdpyras.APISession.rget` | دالة |
| `بدبيراس_API_سيسيون_رديليت` | `pdpyras.APISession.rdelete` | دالة |
| `بدبيراس_API_سيسيون_قائمة_كل` | `pdpyras.APISession.list_all` | دالة |
| `بدبيراس_API_سيسيون_قاموس_كل` | `pdpyras.APISession.dict_all` | دالة |
| `بدبيراس_PD_سيرفير_خطأ` | `pdpyras.PDServerError` | دالة |
| `بدبيراس_PD_سيسيون` | `pdpyras.PDSession` | دالة |
| `بدبيراس_PD_سيسيون_بريبار_هيديرس` | `pdpyras.PDSession.prepare_headers` | دالة |
| `بدبيراس_PD_سيسيون_بعد_ضبط_ابي_مفتاح` | `pdpyras.PDSession.after_set_api_key` | دالة |
| `بدبيراس_PD_سيسيون_بوستبروسيس` | `pdpyras.PDSession.postprocess` | دالة |
| `بدبيراس_PD_سيسيون_ريكويست` | `pdpyras.PDSession.request` | دالة |
| `بدبيراس_PD_سيسيون_كولدون_عامل` | `pdpyras.PDSession.cooldown_factor` | دالة |
| `بدبيراس_PD_سيسيون_نورماليز_بارامس` | `pdpyras.PDSession.normalize_params` | دالة |
| `بدبيراس_PD_سيسيون_نورماليز_ورل` | `pdpyras.PDSession.normalize_url` | دالة |
| `بدبيراس_PD_كلينت_خطأ` | `pdpyras.PDClientError` | دالة |
| `بدبيراس_URL_خطأ` | `pdpyras.URLError` | دالة |
| `بدبيراس_آخر_4` | `pdpyras.last_4` | دالة |
| `بدبيراس_اوتو_جسون` | `pdpyras.auto_json` | دالة |
| `بدبيراس_بدهتب_خطأ` | `pdpyras.PDHTTPError` | دالة |
| `بدبيراس_بلورال_اسم` | `pdpyras.plural_name` | دالة |
| `بدبيراس_ترونكات_نص` | `pdpyras.truncate_text` | دالة |
| `بدبيراس_تري_ديكودينج` | `pdpyras.try_decoding` | دالة |
| `بدبيراس_تشانج_يفينتس_API_سيسيون` | `pdpyras.ChangeEventsAPISession` | دالة |
| `بدبيراس_تشانج_يفينتس_API_سيسيون_بريبار_هيديرس` | `pdpyras.ChangeEventsAPISession.prepare_headers` | دالة |
| `بدبيراس_تشانج_يفينتس_API_سيسيون_سوبميت` | `pdpyras.ChangeEventsAPISession.submit` | دالة |
| `بدبيراس_تشانج_يفينتس_API_سيسيون_سيند_تشانج_يفينت` | `pdpyras.ChangeEventsAPISession.send_change_event` | دالة |
| `بدبيراس_ديبريكاتيد_كوارج` | `pdpyras.deprecated_kwarg` | دالة |
| `بدبيراس_ريساورك_ورل` | `pdpyras.resource_url` | دالة |
| `بدبيراس_ريكويريس_سوكسيس` | `pdpyras.requires_success` | دالة |
| `بدبيراس_سوكسيسفول_ريسبونس` | `pdpyras.successful_response` | دالة |
| `بدبيراس_سينجولار_اسم` | `pdpyras.singular_name` | دالة |
| `بدبيراس_كانونيكال_مسار` | `pdpyras.canonical_path` | دالة |
| `بدبيراس_نورماليز_ورل` | `pdpyras.normalize_url` | دالة |
| `بدبيراس_هتب_خطأ_ميساج` | `pdpyras.http_error_message` | دالة |
| `بدبيراس_هل_مسار_بارام` | `pdpyras.is_path_param` | دالة |
| `بدبيراس_ورابيد_ينتيتيس` | `pdpyras.wrapped_entities` | دالة |
| `بدبيراس_ونوراب` | `pdpyras.unwrap` | دالة |
| `بدبيراس_يفينتس_API_سيسيون` | `pdpyras.EventsAPISession` | دالة |
| `بدبيراس_يفينتس_API_سيسيون_اكنوليدج` | `pdpyras.EventsAPISession.acknowledge` | دالة |
| `بدبيراس_يفينتس_API_سيسيون_بريبار_هيديرس` | `pdpyras.EventsAPISession.prepare_headers` | دالة |
| `بدبيراس_يفينتس_API_سيسيون_بوست` | `pdpyras.EventsAPISession.post` | دالة |
| `بدبيراس_يفينتس_API_سيسيون_تريجير` | `pdpyras.EventsAPISession.trigger` | دالة |
| `بدبيراس_يفينتس_API_سيسيون_ريسولف` | `pdpyras.EventsAPISession.resolve` | دالة |
| `بدبيراس_يفينتس_API_سيسيون_سيند_يفينت` | `pdpyras.EventsAPISession.send_event` | دالة |
| `بدبيراس_ينتيتي_ورابيرس` | `pdpyras.entity_wrappers` | دالة |
| `بدبيراس_يندبوينت_مطابقات` | `pdpyras.endpoint_matches` | دالة |
| `بدبيراس_ينفير_ينتيتي_غلاف` | `pdpyras.infer_entity_wrapper` | دالة |
| `بدبيراس_TEXT_LEN_LIMIT` | `pdpyras.TEXT_LEN_LIMIT` | ثابت |
| `بدبيراس_ريكويستس_فيرسيون` | `pdpyras.REQUESTS_VERSION` | ثابت |
| `بدبيراس_مهلة` | `pdpyras.TIMEOUT` | ثابت |
| `بدبيراس_يتيراتيون_LIMIT` | `pdpyras.ITERATION_LIMIT` | ثابت |
