"""مولّد تلقائياً — مكتبة coreapi لـ APL.

مكتبة coreapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coreapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COREAPI_FUNCS = {
    "كوريبي_اوث_باسيك_اوثينتيكاتيون": "coreapi.auth.BasicAuthentication",
    "كوريبي_اوث_توكين_اوثينتيكاتيون": "coreapi.auth.TokenAuthentication",
    "كوريبي_اوث_سيسيون_اوثينتيكاتيون": "coreapi.auth.SessionAuthentication",
    "كوريبي_اوث_سيسيون_اوثينتيكاتيون_ستور_كسرف_توكين": "coreapi.auth.SessionAuthentication.store_csrf_token",
    "كوريبي_ترانسبورتس_أساس_أساس_ترانسبورت": "coreapi.transports.base.BaseTransport",
    "كوريبي_ترانسبورتس_أساس_أساس_ترانسبورت_ترانسيتيون": "coreapi.transports.base.BaseTransport.transition",
    "كوريبي_ترانسبورتس_هتب_HTTP_ترانسبورت": "coreapi.transports.http.HTTPTransport",
    "كوريبي_ترانسبورتس_هتب_HTTP_ترانسبورت_ترانسيتيون": "coreapi.transports.http.HTTPTransport.transition",
    "كوريبي_ترانسبورتس_هتب_بارامس": "coreapi.transports.http.Params",
    "كوريبي_ترانسبورتس_هتب_بلوك_كل": "coreapi.transports.http.BlockAll",
    "كوريبي_ترانسبورتس_هتب_بلوك_كل_دومين_ريتورن_وك": "coreapi.transports.http.BlockAll.domain_return_ok",
    "كوريبي_ترانسبورتس_هتب_بلوك_كل_ريتورن_وك": "coreapi.transports.http.BlockAll.return_ok",
    "كوريبي_ترانسبورتس_هتب_بلوك_كل_ضبط_وك": "coreapi.transports.http.BlockAll.set_ok",
    "كوريبي_ترانسبورتس_هتب_بلوك_كل_مسار_ريتورن_وك": "coreapi.transports.http.BlockAll.path_return_ok",
    "كوريبي_ترانسبورتس_هتب_دومين_كريدينتيالس": "coreapi.transports.http.DomainCredentials",
    "كوريبي_ترانسبورتس_هتب_رد_نداء_ادابتير": "coreapi.transports.http.CallbackAdapter",
    "كوريبي_ترانسبورتس_هتب_رد_نداء_ادابتير_سيند": "coreapi.transports.http.CallbackAdapter.send",
    "كوريبي_ترانسبورتس_هتب_فورك_مولتي_جزء_قاموس": "coreapi.transports.http.ForceMultiPartDict",
    "كوريبي_دوكومينت_اري": "coreapi.document.Array",
    "كوريبي_دوكومينت_خطأ": "coreapi.document.Error",
    "كوريبي_دوكومينت_خطأ_جلب_ميساجيس": "coreapi.document.Error.get_messages",
    "كوريبي_دوكومينت_دوكومينت": "coreapi.document.Document",
    "كوريبي_دوكومينت_دوكومينت_كلون": "coreapi.document.Document.clone",
    "كوريبي_دوكومينت_فيلد": "coreapi.document.Field",
    "كوريبي_دوكومينت_لينك": "coreapi.document.Link",
    "كوريبي_دوكومينت_وبجيكت": "coreapi.document.Object",
    "كوريبي_كلينت_جلب_افتراضي_ترانسبورتس": "coreapi.client.get_default_transports",
    "كوريبي_كلينت_جلب_افتراضي_ديكوديرس": "coreapi.client.get_default_decoders",
    "كوريبي_كلينت_كلينت": "coreapi.client.Client",
    "كوريبي_كلينت_كلينت_اكتيون": "coreapi.client.Client.action",
    "كوريبي_كلينت_كلينت_جلب": "coreapi.client.Client.get",
    "كوريبي_كلينت_كلينت_ريلود": "coreapi.client.Client.reload",
    "كوريبي_كلينت_لينك_انسيستور": "coreapi.client.LinkAncestor",
    "كوريبي_كوديكس_أساس_أساس_كوديك": "coreapi.codecs.base.BaseCodec",
    "كوريبي_كوديكس_أساس_أساس_كوديك_جلب_ميديا_أنواع": "coreapi.codecs.base.BaseCodec.get_media_types",
    "كوريبي_كوديكس_أساس_أساس_كوديك_حمّل": "coreapi.codecs.base.BaseCodec.load",
    "كوريبي_كوديكس_أساس_أساس_كوديك_فرّغ": "coreapi.codecs.base.BaseCodec.dump",
    "كوريبي_كوديكس_بيثون_بيثون_كوديك": "coreapi.codecs.python.PythonCodec",
    "كوريبي_كوديكس_بيثون_بيثون_كوديك_ينكود": "coreapi.codecs.python.PythonCodec.encode",
    "كوريبي_كوديكس_جسونداتا_JSON_كوديك": "coreapi.codecs.jsondata.JSONCodec",
    "كوريبي_كوديكس_جسونداتا_JSON_كوديك_ديكود": "coreapi.codecs.jsondata.JSONCodec.decode",
    "كوريبي_كوديكس_دونلود_دونلود_كوديك": "coreapi.codecs.download.DownloadCodec",
    "كوريبي_كوديكس_دونلود_دونلود_كوديك_ديكود": "coreapi.codecs.download.DownloadCodec.decode",
    "كوريبي_كوديكس_ديسبلي_ديسبلي_كوديك": "coreapi.codecs.display.DisplayCodec",
    "كوريبي_كوديكس_ديسبلي_ديسبلي_كوديك_ينكود": "coreapi.codecs.display.DisplayCodec.encode",
    "كوريبي_كوديكس_كوريجسون_ديكود_ستشيما_فروم_كوريجسون": "coreapi.codecs.corejson.decode_schema_from_corejson",
    "كوريبي_كوديكس_كوريجسون_كور_JSON_كوديك": "coreapi.codecs.corejson.CoreJSONCodec",
    "كوريبي_كوديكس_كوريجسون_كور_JSON_كوديك_ديكود": "coreapi.codecs.corejson.CoreJSONCodec.decode",
    "كوريبي_كوديكس_كوريجسون_كور_JSON_كوديك_ينكود": "coreapi.codecs.corejson.CoreJSONCodec.encode",
    "كوريبي_كوديكس_كوريجسون_ينكود_ستشيما_إلى_كوريجسون": "coreapi.codecs.corejson.encode_schema_to_corejson",
    "كوريبي_كوديكس_نص_نص_كوديك": "coreapi.codecs.text.TextCodec",
    "كوريبي_كوديكس_نص_نص_كوديك_ديكود": "coreapi.codecs.text.TextCodec.decode",
    "كوريبي_كومبات_ب_64_ينكود": "coreapi.compat.b64encode",
    "كوريبي_كومبات_فورك_بايتات": "coreapi.compat.force_bytes",
    "كوريبي_كومبات_فورك_نص": "coreapi.compat.force_text",
    "كوريبي_وتيلس_جلب_ينستاليد_كوديكس": "coreapi.utils.get_installed_codecs",
    "كوريبي_وتيلس_جويس_فيلينام": "coreapi.utils.guess_filename",
    "كوريبي_وتيلس_جويس_يكستينسيون": "coreapi.utils.guess_extension",
    "كوريبي_وتيلس_دومين_مطابقات": "coreapi.utils.domain_matches",
    "كوريبي_وتيلس_دونلوديد_ملف": "coreapi.utils.DownloadedFile",
    "كوريبي_وتيلس_ديتيرمين_ترانسبورت": "coreapi.utils.determine_transport",
    "كوريبي_وتيلس_فاليدات_بودي_بارام": "coreapi.utils.validate_body_param",
    "كوريبي_وتيلس_فاليدات_فورم_بارام": "coreapi.utils.validate_form_param",
    "كوريبي_وتيلس_فاليدات_كويري_بارام": "coreapi.utils.validate_query_param",
    "كوريبي_وتيلس_فاليدات_مسار_بارام": "coreapi.utils.validate_path_param",
    "كوريبي_وتيلس_ملف": "coreapi.utils.File",
    "كوريبي_وتيلس_نيجوتيات_ديكودير": "coreapi.utils.negotiate_decoder",
    "كوريبي_وتيلس_نيجوتيات_ينكودير": "coreapi.utils.negotiate_encoder",
    "كوريبي_وتيلس_هل_ملف": "coreapi.utils.is_file",
    "كوريبي_يكسيبتيونس_باراميتير_خطأ": "coreapi.exceptions.ParameterError",
    "كوريبي_يكسيبتيونس_بارس_خطأ": "coreapi.exceptions.ParseError",
    "كوريبي_يكسيبتيونس_خطأ_ميساج": "coreapi.exceptions.ErrorMessage",
    "كوريبي_يكسيبتيونس_كور_API_استثناء": "coreapi.exceptions.CoreAPIException",
    "كوريبي_يكسيبتيونس_لينك_لوكوب_خطأ": "coreapi.exceptions.LinkLookupError",
    "كوريبي_يكسيبتيونس_نو_كوديك_افيلابل": "coreapi.exceptions.NoCodecAvailable",
    "كوريبي_يكسيبتيونس_نيتورك_خطأ": "coreapi.exceptions.NetworkError",
}

COREAPI_CONSTS = {
}

IMPORT_MODULES = ['coreapi', 'coreapi.auth', 'coreapi.client', 'coreapi.codecs.base', 'coreapi.codecs.corejson', 'coreapi.codecs.display', 'coreapi.codecs.download', 'coreapi.codecs.jsondata', 'coreapi.codecs.python', 'coreapi.codecs.text', 'coreapi.compat', 'coreapi.document', 'coreapi.exceptions', 'coreapi.transports.base', 'coreapi.transports.http', 'coreapi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:coreapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COREAPI_HELP = [
    "# coreapi - مكتبة coreapi للغة APL",
]

_COREAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coreapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COREAPI_CONSTS:
        return COREAPI_CONSTS[word]
    if word in COREAPI_FUNCS:
        return COREAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COREAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COREAPI_TOKEN.sub(_coreapi_replace, text)
