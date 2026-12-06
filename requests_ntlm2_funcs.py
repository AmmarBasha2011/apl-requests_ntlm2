"""مولّد تلقائياً — مكتبة requests_ntlm2 لـ APL.

مكتبة requests_ntlm2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_ntlm2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_NTLM2_FUNCS = {
    "ريكويستس_نتلم_2_اوث_جلب_اوث_نوع_فروم_هيدير": "requests_ntlm2.auth.get_auth_type_from_header",
    "ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث": "requests_ntlm2.auth.HttpNtlmAuth",
    "ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث_إعادة_محاولة_وسينج_هتب_نتلم_اوث": "requests_ntlm2.auth.HttpNtlmAuth.retry_using_http_ntlm_auth",
    "ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث_ريسبونس_هوك": "requests_ntlm2.auth.HttpNtlmAuth.response_hook",
    "ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث_يكستراكت_وسيرنام_اند_باسورد": "requests_ntlm2.auth.HttpNtlmAuth.extract_username_and_password",
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_أساس_هتب_بروكسي_ادابتير": "requests_ntlm2.proxy.adapters.base.HttpProxyAdapter",
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_أساس_هتب_بروكسي_ادابتير_أضف_هيديرس": "requests_ntlm2.proxy.adapters.base.HttpProxyAdapter.add_headers",
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_أساس_هتب_بروكسي_ادابتير_بروكسي_هيديرس": "requests_ntlm2.proxy.adapters.base.HttpProxyAdapter.proxy_headers",
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_هتب_نتلم_ادابتير": "requests_ntlm2.proxy.adapters.ntlm.HttpNtlmAdapter",
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_هتب_نتلم_ادابتير_أغلق": "requests_ntlm2.proxy.adapters.ntlm.HttpNtlmAdapter.close",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_HTTP_كونيكتيون": "requests_ntlm2.proxy.connection.HTTPConnection",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون": "requests_ntlm2.proxy.connection.VerifiedHTTPSConnection",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_امسح_نتلم_اوث_كريدينتيالس": "requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.clear_ntlm_auth_credentials",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_امسح_هتب_فيرسيون": "requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.clear_http_version",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_ضبط_نتلم_اوث_كريدينتيالس": "requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.set_ntlm_auth_credentials",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_ضبط_هتب_فيرسيون": "requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.set_http_version",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_هاندل_هتب_09_ريسبونس": "requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.handle_http09_response",
    "ريكويستس_نتلم_2_دانك_جلب_نتلم_كريدينتيالس": "requests_ntlm2.dance.get_ntlm_credentials",
    "ريكويستس_نتلم_2_دانك_فيكس_تارجيت_معلومات": "requests_ntlm2.dance.fix_target_info",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست": "requests_ntlm2.dance.HttpNtlmContext",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_إنشاء_اوثينتيكات_ميساج": "requests_ntlm2.dance.HttpNtlmContext.create_authenticate_message",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_إنشاء_نيجوتيات_ميساج": "requests_ntlm2.dance.HttpNtlmContext.create_negotiate_message",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_بارس_تشالينج_ميساج": "requests_ntlm2.dance.HttpNtlmContext.parse_challenge_message",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_جلب_اوثينتيكات_هيدير": "requests_ntlm2.dance.HttpNtlmContext.get_authenticate_header",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_جلب_نيجوتيات_هيدير": "requests_ntlm2.dance.HttpNtlmContext.get_negotiate_header",
    "ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_ضبط_تشالينج_فروم_هيدير": "requests_ntlm2.dance.HttpNtlmContext.set_challenge_from_header",
    "ريكويستس_نتلم_2_دانك_هل_تشالينج_ميساج": "requests_ntlm2.dance.is_challenge_message",
    "ريكويستس_نتلم_2_دانك_هل_تشالينج_ميساج_فاليد": "requests_ntlm2.dance.is_challenge_message_valid",
    "ريكويستس_نتلم_2_كونستانتس_نتلم_كومباتيبيليتي": "requests_ntlm2.constants.NtlmCompatibility",
}

REQUESTS_NTLM2_CONSTS = {
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_TYPE_تشيكينج": "requests_ntlm2.proxy.adapters.ntlm.TYPE_CHECKING",
    "ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_افتراضي_HTTP_فيرسيون": "requests_ntlm2.proxy.adapters.ntlm.DEFAULT_HTTP_VERSION",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_HTTP_فيرسيون_10": "requests_ntlm2.proxy.connection.HTTP_VERSION_10",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_HTTP_فيرسيون_11": "requests_ntlm2.proxy.connection.HTTP_VERSION_11",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_IO_WAIT_مهلة": "requests_ntlm2.proxy.connection.IO_WAIT_TIMEOUT",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_MAX_هيدير_LINE_طول": "requests_ntlm2.proxy.connection.MAX_HEADER_LINE_LENGTH",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_PROXY_اوثينتيكاتيون_ريكويريد": "requests_ntlm2.proxy.connection.PROXY_AUTHENTICATION_REQUIRED",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_TYPE_تشيكينج": "requests_ntlm2.proxy.connection.TYPE_CHECKING",
    "ريكويستس_نتلم_2_بروكسي_كونيكتيون_افتراضي_HTTP_فيرسيون": "requests_ntlm2.proxy.connection.DEFAULT_HTTP_VERSION",
    "ريكويستس_نتلم_2_كونستانتس_HTTP_فيرسيون_10": "requests_ntlm2.constants.HTTP_VERSION_10",
    "ريكويستس_نتلم_2_كونستانتس_HTTP_فيرسيون_11": "requests_ntlm2.constants.HTTP_VERSION_11",
    "ريكويستس_نتلم_2_كونستانتس_IO_WAIT_مهلة": "requests_ntlm2.constants.IO_WAIT_TIMEOUT",
    "ريكويستس_نتلم_2_كونستانتس_MAX_هيدير_LINE_طول": "requests_ntlm2.constants.MAX_HEADER_LINE_LENGTH",
    "ريكويستس_نتلم_2_كونستانتس_افتراضي_HTTP_فيرسيون": "requests_ntlm2.constants.DEFAULT_HTTP_VERSION",
}

IMPORT_MODULES = ['requests_ntlm2', 'requests_ntlm2.auth', 'requests_ntlm2.constants', 'requests_ntlm2.dance', 'requests_ntlm2.proxy.adapters.base', 'requests_ntlm2.proxy.adapters.ntlm', 'requests_ntlm2.proxy.connection']
IMPORT_CHECK = r"(?<![\w.])(?:requests_ntlm2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_NTLM2_HELP = [
    "# requests_ntlm2 - مكتبة requests_ntlm2 للغة APL",
]

_REQUESTS_NTLM2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_ntlm2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_NTLM2_CONSTS:
        return REQUESTS_NTLM2_CONSTS[word]
    if word in REQUESTS_NTLM2_FUNCS:
        return REQUESTS_NTLM2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_NTLM2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_NTLM2_TOKEN.sub(_requests_ntlm2_replace, text)
