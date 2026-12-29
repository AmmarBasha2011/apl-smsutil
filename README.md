Last updated: 2026-12-06

# مكتبة smsutil للغة APL

مكتبة smsutil للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `smsutil`.

## التثبيت

```
عمار مكتبة تحميل smsutil
```

أو من داخل مشروعك:

```apl
استورد smsutil
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `smsutil`، فلازم تكون متسطبة:

```
pip install smsutil
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 19، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سمسوتيل_جزء` | `smsutil.Part` | دالة |
| `سمسوتيل_جسم_قسّم` | `smsutil.gsm_split` | دالة |
| `سمسوتيل_ديكود` | `smsutil.decode` | دالة |
| `سمسوتيل_قسّم` | `smsutil.split` | دالة |
| `سمسوتيل_قسّم_نتيجة` | `smsutil.SplitResult` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_تدفق_ريدير` | `smsutil.codecs.GSM0338StreamReader` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_تدفق_وريتير` | `smsutil.codecs.GSM0338StreamWriter` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_كوديك` | `smsutil.codecs.GSM0338Codec` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_كوديك_ديكود` | `smsutil.codecs.GSM0338Codec.decode` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_كوديك_ينكود` | `smsutil.codecs.GSM0338Codec.encode` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ديكودير` | `smsutil.codecs.GSM0338IncrementalDecoder` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ديكودير_ديكود` | `smsutil.codecs.GSM0338IncrementalDecoder.decode` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ينكودير` | `smsutil.codecs.GSM0338IncrementalEncoder` | دالة |
| `سمسوتيل_كوديكس_GSM_0338_ينكريمينتال_ينكودير_ينكود` | `smsutil.codecs.GSM0338IncrementalEncoder.encode` | دالة |
| `سمسوتيل_كوديكس_ديكود_جسم_0338` | `smsutil.codecs.decode_gsm0338` | دالة |
| `سمسوتيل_كوديكس_سيرتش_جسم_0338` | `smsutil.codecs.search_gsm0338` | دالة |
| `سمسوتيل_كوديكس_هل_فاليد_جسم` | `smsutil.codecs.is_valid_gsm` | دالة |
| `سمسوتيل_ونيكود_قسّم` | `smsutil.unicode_split` | دالة |
| `سمسوتيل_ينكود` | `smsutil.encode` | دالة |
| `سمسوتيل_GSM_EXT_تشارسيت` | `smsutil.GSM_EXT_CHARSET` | ثابت |
| `سمسوتيل_GSM_MULTI_PART_BYTES` | `smsutil.GSM_MULTI_PART_BYTES` | ثابت |
| `سمسوتيل_GSM_سينجل_PART_BYTES` | `smsutil.GSM_SINGLE_PART_BYTES` | ثابت |
| `سمسوتيل_كوديكس_GSM_BASIC_تشارسيت` | `smsutil.codecs.GSM_BASIC_CHARSET` | ثابت |
| `سمسوتيل_كوديكس_GSM_EXT_تشارسيت` | `smsutil.codecs.GSM_EXT_CHARSET` | ثابت |
| `سمسوتيل_كوديكس_GSM_تشارسيت` | `smsutil.codecs.GSM_CHARSET` | ثابت |
| `سمسوتيل_ونيكود_MULTI_PART_BYTES` | `smsutil.UNICODE_MULTI_PART_BYTES` | ثابت |
| `سمسوتيل_ونيكود_سينجل_PART_BYTES` | `smsutil.UNICODE_SINGLE_PART_BYTES` | ثابت |
