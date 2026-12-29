Last updated: 2026-12-06

# مكتبة requests_ntlm2 للغة APL

مكتبة requests_ntlm2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `requests_ntlm2`.

## التثبيت

```
عمار مكتبة تحميل requests_ntlm2
```

أو من داخل مشروعك:

```apl
استورد requests_ntlm2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `requests_ntlm2`، فلازم تكون متسطبة:

```
pip install requests-ntlm2
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 29، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكويستس_نتلم_2_اوث_جلب_اوث_نوع_فروم_هيدير` | `requests_ntlm2.auth.get_auth_type_from_header` | دالة |
| `ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث` | `requests_ntlm2.auth.HttpNtlmAuth` | دالة |
| `ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث_إعادة_محاولة_وسينج_هتب_نتلم_اوث` | `requests_ntlm2.auth.HttpNtlmAuth.retry_using_http_ntlm_auth` | دالة |
| `ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث_ريسبونس_هوك` | `requests_ntlm2.auth.HttpNtlmAuth.response_hook` | دالة |
| `ريكويستس_نتلم_2_اوث_هتب_نتلم_اوث_يكستراكت_وسيرنام_اند_باسورد` | `requests_ntlm2.auth.HttpNtlmAuth.extract_username_and_password` | دالة |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_أساس_هتب_بروكسي_ادابتير` | `requests_ntlm2.proxy.adapters.base.HttpProxyAdapter` | دالة |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_أساس_هتب_بروكسي_ادابتير_أضف_هيديرس` | `requests_ntlm2.proxy.adapters.base.HttpProxyAdapter.add_headers` | دالة |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_أساس_هتب_بروكسي_ادابتير_بروكسي_هيديرس` | `requests_ntlm2.proxy.adapters.base.HttpProxyAdapter.proxy_headers` | دالة |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_هتب_نتلم_ادابتير` | `requests_ntlm2.proxy.adapters.ntlm.HttpNtlmAdapter` | دالة |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_هتب_نتلم_ادابتير_أغلق` | `requests_ntlm2.proxy.adapters.ntlm.HttpNtlmAdapter.close` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_HTTP_كونيكتيون` | `requests_ntlm2.proxy.connection.HTTPConnection` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون` | `requests_ntlm2.proxy.connection.VerifiedHTTPSConnection` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_امسح_نتلم_اوث_كريدينتيالس` | `requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.clear_ntlm_auth_credentials` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_امسح_هتب_فيرسيون` | `requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.clear_http_version` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_ضبط_نتلم_اوث_كريدينتيالس` | `requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.set_ntlm_auth_credentials` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_ضبط_هتب_فيرسيون` | `requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.set_http_version` | دالة |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_فيريفيد_HTTPS_كونيكتيون_هاندل_هتب_09_ريسبونس` | `requests_ntlm2.proxy.connection.VerifiedHTTPSConnection.handle_http09_response` | دالة |
| `ريكويستس_نتلم_2_دانك_جلب_نتلم_كريدينتيالس` | `requests_ntlm2.dance.get_ntlm_credentials` | دالة |
| `ريكويستس_نتلم_2_دانك_فيكس_تارجيت_معلومات` | `requests_ntlm2.dance.fix_target_info` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست` | `requests_ntlm2.dance.HttpNtlmContext` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_إنشاء_اوثينتيكات_ميساج` | `requests_ntlm2.dance.HttpNtlmContext.create_authenticate_message` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_إنشاء_نيجوتيات_ميساج` | `requests_ntlm2.dance.HttpNtlmContext.create_negotiate_message` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_بارس_تشالينج_ميساج` | `requests_ntlm2.dance.HttpNtlmContext.parse_challenge_message` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_جلب_اوثينتيكات_هيدير` | `requests_ntlm2.dance.HttpNtlmContext.get_authenticate_header` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_جلب_نيجوتيات_هيدير` | `requests_ntlm2.dance.HttpNtlmContext.get_negotiate_header` | دالة |
| `ريكويستس_نتلم_2_دانك_هتب_نتلم_كونتيكست_ضبط_تشالينج_فروم_هيدير` | `requests_ntlm2.dance.HttpNtlmContext.set_challenge_from_header` | دالة |
| `ريكويستس_نتلم_2_دانك_هل_تشالينج_ميساج` | `requests_ntlm2.dance.is_challenge_message` | دالة |
| `ريكويستس_نتلم_2_دانك_هل_تشالينج_ميساج_فاليد` | `requests_ntlm2.dance.is_challenge_message_valid` | دالة |
| `ريكويستس_نتلم_2_كونستانتس_نتلم_كومباتيبيليتي` | `requests_ntlm2.constants.NtlmCompatibility` | دالة |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_TYPE_تشيكينج` | `requests_ntlm2.proxy.adapters.ntlm.TYPE_CHECKING` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_ادابتيرس_نتلم_افتراضي_HTTP_فيرسيون` | `requests_ntlm2.proxy.adapters.ntlm.DEFAULT_HTTP_VERSION` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_HTTP_فيرسيون_10` | `requests_ntlm2.proxy.connection.HTTP_VERSION_10` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_HTTP_فيرسيون_11` | `requests_ntlm2.proxy.connection.HTTP_VERSION_11` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_IO_WAIT_مهلة` | `requests_ntlm2.proxy.connection.IO_WAIT_TIMEOUT` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_MAX_هيدير_LINE_طول` | `requests_ntlm2.proxy.connection.MAX_HEADER_LINE_LENGTH` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_PROXY_اوثينتيكاتيون_ريكويريد` | `requests_ntlm2.proxy.connection.PROXY_AUTHENTICATION_REQUIRED` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_TYPE_تشيكينج` | `requests_ntlm2.proxy.connection.TYPE_CHECKING` | ثابت |
| `ريكويستس_نتلم_2_بروكسي_كونيكتيون_افتراضي_HTTP_فيرسيون` | `requests_ntlm2.proxy.connection.DEFAULT_HTTP_VERSION` | ثابت |
| `ريكويستس_نتلم_2_كونستانتس_HTTP_فيرسيون_10` | `requests_ntlm2.constants.HTTP_VERSION_10` | ثابت |
| `ريكويستس_نتلم_2_كونستانتس_HTTP_فيرسيون_11` | `requests_ntlm2.constants.HTTP_VERSION_11` | ثابت |
| `ريكويستس_نتلم_2_كونستانتس_IO_WAIT_مهلة` | `requests_ntlm2.constants.IO_WAIT_TIMEOUT` | ثابت |
| `ريكويستس_نتلم_2_كونستانتس_MAX_هيدير_LINE_طول` | `requests_ntlm2.constants.MAX_HEADER_LINE_LENGTH` | ثابت |
| `ريكويستس_نتلم_2_كونستانتس_افتراضي_HTTP_فيرسيون` | `requests_ntlm2.constants.DEFAULT_HTTP_VERSION` | ثابت |
