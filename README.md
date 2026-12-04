# مكتبة coreapi للغة APL

مكتبة coreapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `coreapi`.

## التثبيت

```
عمار مكتبة تحميل coreapi
```

أو من داخل مشروعك:

```apl
استورد coreapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `coreapi`، فلازم تكون متسطبة:

```
pip install coreapi
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 76، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوريبي_اوث_باسيك_اوثينتيكاتيون` | `coreapi.auth.BasicAuthentication` | دالة |
| `كوريبي_اوث_توكين_اوثينتيكاتيون` | `coreapi.auth.TokenAuthentication` | دالة |
| `كوريبي_اوث_سيسيون_اوثينتيكاتيون` | `coreapi.auth.SessionAuthentication` | دالة |
| `كوريبي_اوث_سيسيون_اوثينتيكاتيون_ستور_كسرف_توكين` | `coreapi.auth.SessionAuthentication.store_csrf_token` | دالة |
| `كوريبي_ترانسبورتس_أساس_أساس_ترانسبورت` | `coreapi.transports.base.BaseTransport` | دالة |
| `كوريبي_ترانسبورتس_أساس_أساس_ترانسبورت_ترانسيتيون` | `coreapi.transports.base.BaseTransport.transition` | دالة |
| `كوريبي_ترانسبورتس_هتب_HTTP_ترانسبورت` | `coreapi.transports.http.HTTPTransport` | دالة |
| `كوريبي_ترانسبورتس_هتب_HTTP_ترانسبورت_ترانسيتيون` | `coreapi.transports.http.HTTPTransport.transition` | دالة |
| `كوريبي_ترانسبورتس_هتب_بارامس` | `coreapi.transports.http.Params` | دالة |
| `كوريبي_ترانسبورتس_هتب_بلوك_كل` | `coreapi.transports.http.BlockAll` | دالة |
| `كوريبي_ترانسبورتس_هتب_بلوك_كل_دومين_ريتورن_وك` | `coreapi.transports.http.BlockAll.domain_return_ok` | دالة |
| `كوريبي_ترانسبورتس_هتب_بلوك_كل_ريتورن_وك` | `coreapi.transports.http.BlockAll.return_ok` | دالة |
| `كوريبي_ترانسبورتس_هتب_بلوك_كل_ضبط_وك` | `coreapi.transports.http.BlockAll.set_ok` | دالة |
| `كوريبي_ترانسبورتس_هتب_بلوك_كل_مسار_ريتورن_وك` | `coreapi.transports.http.BlockAll.path_return_ok` | دالة |
| `كوريبي_ترانسبورتس_هتب_دومين_كريدينتيالس` | `coreapi.transports.http.DomainCredentials` | دالة |
| `كوريبي_ترانسبورتس_هتب_رد_نداء_ادابتير` | `coreapi.transports.http.CallbackAdapter` | دالة |
| `كوريبي_ترانسبورتس_هتب_رد_نداء_ادابتير_سيند` | `coreapi.transports.http.CallbackAdapter.send` | دالة |
| `كوريبي_ترانسبورتس_هتب_فورك_مولتي_جزء_قاموس` | `coreapi.transports.http.ForceMultiPartDict` | دالة |
| `كوريبي_دوكومينت_اري` | `coreapi.document.Array` | دالة |
| `كوريبي_دوكومينت_خطأ` | `coreapi.document.Error` | دالة |
| `كوريبي_دوكومينت_خطأ_جلب_ميساجيس` | `coreapi.document.Error.get_messages` | دالة |
| `كوريبي_دوكومينت_دوكومينت` | `coreapi.document.Document` | دالة |
| `كوريبي_دوكومينت_دوكومينت_كلون` | `coreapi.document.Document.clone` | دالة |
| `كوريبي_دوكومينت_فيلد` | `coreapi.document.Field` | دالة |
| `كوريبي_دوكومينت_لينك` | `coreapi.document.Link` | دالة |
| `كوريبي_دوكومينت_وبجيكت` | `coreapi.document.Object` | دالة |
| `كوريبي_كلينت_جلب_افتراضي_ترانسبورتس` | `coreapi.client.get_default_transports` | دالة |
| `كوريبي_كلينت_جلب_افتراضي_ديكوديرس` | `coreapi.client.get_default_decoders` | دالة |
| `كوريبي_كلينت_كلينت` | `coreapi.client.Client` | دالة |
| `كوريبي_كلينت_كلينت_اكتيون` | `coreapi.client.Client.action` | دالة |
| `كوريبي_كلينت_كلينت_جلب` | `coreapi.client.Client.get` | دالة |
| `كوريبي_كلينت_كلينت_ريلود` | `coreapi.client.Client.reload` | دالة |
| `كوريبي_كلينت_لينك_انسيستور` | `coreapi.client.LinkAncestor` | دالة |
| `كوريبي_كوديكس_أساس_أساس_كوديك` | `coreapi.codecs.base.BaseCodec` | دالة |
| `كوريبي_كوديكس_أساس_أساس_كوديك_جلب_ميديا_أنواع` | `coreapi.codecs.base.BaseCodec.get_media_types` | دالة |
| `كوريبي_كوديكس_أساس_أساس_كوديك_حمّل` | `coreapi.codecs.base.BaseCodec.load` | دالة |
| `كوريبي_كوديكس_أساس_أساس_كوديك_فرّغ` | `coreapi.codecs.base.BaseCodec.dump` | دالة |
| `كوريبي_كوديكس_بيثون_بيثون_كوديك` | `coreapi.codecs.python.PythonCodec` | دالة |
| `كوريبي_كوديكس_بيثون_بيثون_كوديك_ينكود` | `coreapi.codecs.python.PythonCodec.encode` | دالة |
| `كوريبي_كوديكس_جسونداتا_JSON_كوديك` | `coreapi.codecs.jsondata.JSONCodec` | دالة |
| `كوريبي_كوديكس_جسونداتا_JSON_كوديك_ديكود` | `coreapi.codecs.jsondata.JSONCodec.decode` | دالة |
| `كوريبي_كوديكس_دونلود_دونلود_كوديك` | `coreapi.codecs.download.DownloadCodec` | دالة |
| `كوريبي_كوديكس_دونلود_دونلود_كوديك_ديكود` | `coreapi.codecs.download.DownloadCodec.decode` | دالة |
| `كوريبي_كوديكس_ديسبلي_ديسبلي_كوديك` | `coreapi.codecs.display.DisplayCodec` | دالة |
| `كوريبي_كوديكس_ديسبلي_ديسبلي_كوديك_ينكود` | `coreapi.codecs.display.DisplayCodec.encode` | دالة |
| `كوريبي_كوديكس_كوريجسون_ديكود_ستشيما_فروم_كوريجسون` | `coreapi.codecs.corejson.decode_schema_from_corejson` | دالة |
| `كوريبي_كوديكس_كوريجسون_كور_JSON_كوديك` | `coreapi.codecs.corejson.CoreJSONCodec` | دالة |
| `كوريبي_كوديكس_كوريجسون_كور_JSON_كوديك_ديكود` | `coreapi.codecs.corejson.CoreJSONCodec.decode` | دالة |
| `كوريبي_كوديكس_كوريجسون_كور_JSON_كوديك_ينكود` | `coreapi.codecs.corejson.CoreJSONCodec.encode` | دالة |
| `كوريبي_كوديكس_كوريجسون_ينكود_ستشيما_إلى_كوريجسون` | `coreapi.codecs.corejson.encode_schema_to_corejson` | دالة |
| `كوريبي_كوديكس_نص_نص_كوديك` | `coreapi.codecs.text.TextCodec` | دالة |
| `كوريبي_كوديكس_نص_نص_كوديك_ديكود` | `coreapi.codecs.text.TextCodec.decode` | دالة |
| `كوريبي_كومبات_ب_64_ينكود` | `coreapi.compat.b64encode` | دالة |
| `كوريبي_كومبات_فورك_بايتات` | `coreapi.compat.force_bytes` | دالة |
| `كوريبي_كومبات_فورك_نص` | `coreapi.compat.force_text` | دالة |
| `كوريبي_وتيلس_جلب_ينستاليد_كوديكس` | `coreapi.utils.get_installed_codecs` | دالة |
| `كوريبي_وتيلس_جويس_فيلينام` | `coreapi.utils.guess_filename` | دالة |
| `كوريبي_وتيلس_جويس_يكستينسيون` | `coreapi.utils.guess_extension` | دالة |
| `كوريبي_وتيلس_دومين_مطابقات` | `coreapi.utils.domain_matches` | دالة |
| `كوريبي_وتيلس_دونلوديد_ملف` | `coreapi.utils.DownloadedFile` | دالة |
| `كوريبي_وتيلس_ديتيرمين_ترانسبورت` | `coreapi.utils.determine_transport` | دالة |
| `كوريبي_وتيلس_فاليدات_بودي_بارام` | `coreapi.utils.validate_body_param` | دالة |
| `كوريبي_وتيلس_فاليدات_فورم_بارام` | `coreapi.utils.validate_form_param` | دالة |
| `كوريبي_وتيلس_فاليدات_كويري_بارام` | `coreapi.utils.validate_query_param` | دالة |
| `كوريبي_وتيلس_فاليدات_مسار_بارام` | `coreapi.utils.validate_path_param` | دالة |
| `كوريبي_وتيلس_ملف` | `coreapi.utils.File` | دالة |
| `كوريبي_وتيلس_نيجوتيات_ديكودير` | `coreapi.utils.negotiate_decoder` | دالة |
| `كوريبي_وتيلس_نيجوتيات_ينكودير` | `coreapi.utils.negotiate_encoder` | دالة |
| `كوريبي_وتيلس_هل_ملف` | `coreapi.utils.is_file` | دالة |
| `كوريبي_يكسيبتيونس_باراميتير_خطأ` | `coreapi.exceptions.ParameterError` | دالة |
| `كوريبي_يكسيبتيونس_بارس_خطأ` | `coreapi.exceptions.ParseError` | دالة |
| `كوريبي_يكسيبتيونس_خطأ_ميساج` | `coreapi.exceptions.ErrorMessage` | دالة |
| `كوريبي_يكسيبتيونس_كور_API_استثناء` | `coreapi.exceptions.CoreAPIException` | دالة |
| `كوريبي_يكسيبتيونس_لينك_لوكوب_خطأ` | `coreapi.exceptions.LinkLookupError` | دالة |
| `كوريبي_يكسيبتيونس_نو_كوديك_افيلابل` | `coreapi.exceptions.NoCodecAvailable` | دالة |
| `كوريبي_يكسيبتيونس_نيتورك_خطأ` | `coreapi.exceptions.NetworkError` | دالة |
