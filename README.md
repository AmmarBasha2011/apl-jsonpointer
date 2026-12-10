# مكتبة jsonpointer للغة APL

مكتبة jsonpointer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonpointer`.

## التثبيت

```
عمار مكتبة تحميل jsonpointer
```

أو من داخل مشروعك:

```apl
استورد jsonpointer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonpointer`، فلازم تكون متسطبة:

```
pip install jsonpointer
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 18، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونبوينتير_بيرويس` | `jsonpointer.pairwise` | دالة |
| `جسونبوينتير_جسون_بوينتير` | `jsonpointer.JsonPointer` | دالة |
| `جسونبوينتير_جسون_بوينتير_إلى_آخر` | `jsonpointer.JsonPointer.to_last` | دالة |
| `جسونبوينتير_جسون_بوينتير_اربط` | `jsonpointer.JsonPointer.join` | دالة |
| `جسونبوينتير_جسون_بوينتير_استثناء` | `jsonpointer.JsonPointerException` | دالة |
| `جسونبوينتير_جسون_بوينتير_جلب` | `jsonpointer.JsonPointer.get` | دالة |
| `جسونبوينتير_جسون_بوينتير_جلب_أجزاء` | `jsonpointer.JsonPointer.get_parts` | دالة |
| `جسونبوينتير_جسون_بوينتير_جلب_جزء` | `jsonpointer.JsonPointer.get_part` | دالة |
| `جسونبوينتير_جسون_بوينتير_ريسولف` | `jsonpointer.JsonPointer.resolve` | دالة |
| `جسونبوينتير_جسون_بوينتير_ضبط` | `jsonpointer.JsonPointer.set` | دالة |
| `جسونبوينتير_جسون_بوينتير_فروم_أجزاء` | `jsonpointer.JsonPointer.from_parts` | دالة |
| `جسونبوينتير_جسون_بوينتير_والك` | `jsonpointer.JsonPointer.walk` | دالة |
| `جسونبوينتير_جسون_بوينتير_يحتوي` | `jsonpointer.JsonPointer.contains` | دالة |
| `جسونبوينتير_ريسولف_بوينتير` | `jsonpointer.resolve_pointer` | دالة |
| `جسونبوينتير_ضبط_بوينتير` | `jsonpointer.set_pointer` | دالة |
| `جسونبوينتير_نهاية_من_قائمة` | `jsonpointer.EndOfList` | دالة |
| `جسونبوينتير_ونيسكاب` | `jsonpointer.unescape` | دالة |
| `جسونبوينتير_يسكاب` | `jsonpointer.escape` | دالة |
| `جسونبوينتير_فيربوس_يكسيبتيونس` | `jsonpointer.VERBOSE_EXCEPTIONS` | ثابت |
