Last updated: 2026-12-08

# مكتبة hiten_apicore للغة APL

مكتبة apicore للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `apicore`.

## التثبيت

```
عمار مكتبة تحميل hiten_apicore
```

أو من داخل مشروعك:

```apl
استورد apicore
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `apicore`، فلازم تكون متسطبة:

```
pip install hiten-apicore
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ابيكور_أساس_سيرياليزير_أساس_سيرياليزير` | `apicore.base_serializer.BaseSerializer` | دالة |
| `ابيكور_أساس_سيرياليزير_أساس_سيرياليزير_إلى_ريبريسينتاتيون` | `apicore.base_serializer.BaseSerializer.to_representation` | دالة |
| `ابيكور_بيرميسيون_اقرأ_فقط` | `apicore.permission.ReadOnly` | دالة |
| `ابيكور_بيرميسيون_اقرأ_فقط_يملك_بيرميسيون` | `apicore.permission.ReadOnly.has_permission` | دالة |
| `ابيكور_بيرميسيون_هل_اكتيف_وسير` | `apicore.permission.IsActiveUser` | دالة |
| `ابيكور_بيرميسيون_هل_اكتيف_وسير_يملك_بيرميسيون` | `apicore.permission.IsActiveUser.has_permission` | دالة |
| `ابيكور_بيرميسيون_هل_ونير` | `apicore.permission.IsOwner` | دالة |
| `ابيكور_بيرميسيون_هل_ونير_يملك_وبجيكت_بيرميسيون` | `apicore.permission.IsOwner.has_object_permission` | دالة |
| `ابيكور_تراسينج_تراك_ريكويست` | `apicore.tracing.trace_request` | دالة |
| `ابيكور_ريسبونس_ابي_ريسبونس` | `apicore.response.ApiResponse` | دالة |
| `ابيكور_ريسبونس_ابي_ريسبونس_خطأ` | `apicore.response.ApiResponse.error` | دالة |
| `ابيكور_ريسبونس_ابي_ريسبونس_سوكسيس` | `apicore.response.ApiResponse.success` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور` | `apicore.validations.BaseValidator` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_اسم` | `apicore.validations.BaseValidator.validate_name` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_باست_تاريخ` | `apicore.validations.BaseValidator.validate_past_date` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_باسورد` | `apicore.validations.BaseValidator.validate_password` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_تاريخ_مدى` | `apicore.validations.BaseValidator.validate_date_range` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_فوتور_تاريخ` | `apicore.validations.BaseValidator.validate_future_date` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_فون_رقم` | `apicore.validations.BaseValidator.validate_phone_number` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_ملف_حجم` | `apicore.validations.BaseValidator.validate_file_size` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_ملف_يكستينسيون` | `apicore.validations.BaseValidator.validate_file_extension` | دالة |
| `ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_يميل` | `apicore.validations.BaseValidator.validate_email` | دالة |
| `ابيكور_ماناجيمينت_كوماندس_ينيتياليز_ديفاولتس_كوماند` | `apicore.management.commands.initialize_defaults.Command` | دالة |
| `ابيكور_ماناجيمينت_كوماندس_ينيتياليز_ديفاولتس_كوماند_أضف_ارجومينتس` | `apicore.management.commands.initialize_defaults.Command.add_arguments` | دالة |
| `ابيكور_ماناجيمينت_كوماندس_ينيتياليز_ديفاولتس_كوماند_هاندل` | `apicore.management.commands.initialize_defaults.Command.handle` | دالة |
| `ابيكور_يرورس_ابي_خطأ` | `apicore.errors.ApiError` | دالة |
| `ابيكور_يرورس_فاليداتيون_خطأ` | `apicore.errors.ValidationError` | دالة |
| `ابيكور_يرورس_فوربيدين_خطأ` | `apicore.errors.ForbiddenError` | دالة |
| `ابيكور_يرورس_نوت_فاوند_خطأ` | `apicore.errors.NotFoundError` | دالة |
| `ابيكور_يرورس_وناوثوريزيد_خطأ` | `apicore.errors.UnauthorizedError` | دالة |
| `ابيكور_ينيتياليز_ديفاولتس_افتراضي_بيانات_ينيتياليزير` | `apicore.initialize_defaults.DefaultDataInitializer` | دالة |
| `ابيكور_ينيتياليز_ديفاولتس_افتراضي_بيانات_ينيتياليزير_حمّل_بيانات` | `apicore.initialize_defaults.DefaultDataInitializer.load_data` | دالة |
| `ابيكور_ينيتياليز_ديفاولتس_افتراضي_بيانات_ينيتياليزير_ينيتياليز` | `apicore.initialize_defaults.DefaultDataInitializer.initialize` | دالة |
| `ابيكور_ينيتياليز_ديفاولتس_ينيتياليز_فروم_جسون` | `apicore.initialize_defaults.initialize_from_json` | دالة |
| `ابيكور_ينيتياليز_ديفاولتس_ينيتياليز_فروم_قاموس` | `apicore.initialize_defaults.initialize_from_dict` | دالة |
| `ابيكور_كونستانتس_MAX_PAGE_SIZE` | `apicore.constants.MAX_PAGE_SIZE` | ثابت |
| `ابيكور_كونستانتس_افتراضي_PAGE_SIZE` | `apicore.constants.DEFAULT_PAGE_SIZE` | ثابت |
