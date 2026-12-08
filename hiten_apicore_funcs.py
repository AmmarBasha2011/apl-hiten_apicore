"""مولّد تلقائياً — مكتبة hiten_apicore لـ APL.

مكتبة apicore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apicore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HITEN_APICORE_FUNCS = {
    "ابيكور_أساس_سيرياليزير_أساس_سيرياليزير": "apicore.base_serializer.BaseSerializer",
    "ابيكور_أساس_سيرياليزير_أساس_سيرياليزير_إلى_ريبريسينتاتيون": "apicore.base_serializer.BaseSerializer.to_representation",
    "ابيكور_بيرميسيون_اقرأ_فقط": "apicore.permission.ReadOnly",
    "ابيكور_بيرميسيون_اقرأ_فقط_يملك_بيرميسيون": "apicore.permission.ReadOnly.has_permission",
    "ابيكور_بيرميسيون_هل_اكتيف_وسير": "apicore.permission.IsActiveUser",
    "ابيكور_بيرميسيون_هل_اكتيف_وسير_يملك_بيرميسيون": "apicore.permission.IsActiveUser.has_permission",
    "ابيكور_بيرميسيون_هل_ونير": "apicore.permission.IsOwner",
    "ابيكور_بيرميسيون_هل_ونير_يملك_وبجيكت_بيرميسيون": "apicore.permission.IsOwner.has_object_permission",
    "ابيكور_تراسينج_تراك_ريكويست": "apicore.tracing.trace_request",
    "ابيكور_ريسبونس_ابي_ريسبونس": "apicore.response.ApiResponse",
    "ابيكور_ريسبونس_ابي_ريسبونس_خطأ": "apicore.response.ApiResponse.error",
    "ابيكور_ريسبونس_ابي_ريسبونس_سوكسيس": "apicore.response.ApiResponse.success",
    "ابيكور_فاليداتيونس_أساس_فاليداتور": "apicore.validations.BaseValidator",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_اسم": "apicore.validations.BaseValidator.validate_name",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_باست_تاريخ": "apicore.validations.BaseValidator.validate_past_date",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_باسورد": "apicore.validations.BaseValidator.validate_password",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_تاريخ_مدى": "apicore.validations.BaseValidator.validate_date_range",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_فوتور_تاريخ": "apicore.validations.BaseValidator.validate_future_date",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_فون_رقم": "apicore.validations.BaseValidator.validate_phone_number",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_ملف_حجم": "apicore.validations.BaseValidator.validate_file_size",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_ملف_يكستينسيون": "apicore.validations.BaseValidator.validate_file_extension",
    "ابيكور_فاليداتيونس_أساس_فاليداتور_فاليدات_يميل": "apicore.validations.BaseValidator.validate_email",
    "ابيكور_ماناجيمينت_كوماندس_ينيتياليز_ديفاولتس_كوماند": "apicore.management.commands.initialize_defaults.Command",
    "ابيكور_ماناجيمينت_كوماندس_ينيتياليز_ديفاولتس_كوماند_أضف_ارجومينتس": "apicore.management.commands.initialize_defaults.Command.add_arguments",
    "ابيكور_ماناجيمينت_كوماندس_ينيتياليز_ديفاولتس_كوماند_هاندل": "apicore.management.commands.initialize_defaults.Command.handle",
    "ابيكور_يرورس_ابي_خطأ": "apicore.errors.ApiError",
    "ابيكور_يرورس_فاليداتيون_خطأ": "apicore.errors.ValidationError",
    "ابيكور_يرورس_فوربيدين_خطأ": "apicore.errors.ForbiddenError",
    "ابيكور_يرورس_نوت_فاوند_خطأ": "apicore.errors.NotFoundError",
    "ابيكور_يرورس_وناوثوريزيد_خطأ": "apicore.errors.UnauthorizedError",
    "ابيكور_ينيتياليز_ديفاولتس_افتراضي_بيانات_ينيتياليزير": "apicore.initialize_defaults.DefaultDataInitializer",
    "ابيكور_ينيتياليز_ديفاولتس_افتراضي_بيانات_ينيتياليزير_حمّل_بيانات": "apicore.initialize_defaults.DefaultDataInitializer.load_data",
    "ابيكور_ينيتياليز_ديفاولتس_افتراضي_بيانات_ينيتياليزير_ينيتياليز": "apicore.initialize_defaults.DefaultDataInitializer.initialize",
    "ابيكور_ينيتياليز_ديفاولتس_ينيتياليز_فروم_جسون": "apicore.initialize_defaults.initialize_from_json",
    "ابيكور_ينيتياليز_ديفاولتس_ينيتياليز_فروم_قاموس": "apicore.initialize_defaults.initialize_from_dict",
}

HITEN_APICORE_CONSTS = {
    "ابيكور_كونستانتس_MAX_PAGE_SIZE": "apicore.constants.MAX_PAGE_SIZE",
    "ابيكور_كونستانتس_افتراضي_PAGE_SIZE": "apicore.constants.DEFAULT_PAGE_SIZE",
}

IMPORT_MODULES = ['apicore', 'apicore.base_serializer', 'apicore.constants', 'apicore.errors', 'apicore.initialize_defaults', 'apicore.management.commands.initialize_defaults', 'apicore.permission', 'apicore.response', 'apicore.tracing', 'apicore.validations']
IMPORT_CHECK = r"(?<![\w.])(?:apicore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HITEN_APICORE_HELP = [
    "# hiten_apicore - مكتبة apicore للغة APL",
]

_HITEN_APICORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hiten_apicore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HITEN_APICORE_CONSTS:
        return HITEN_APICORE_CONSTS[word]
    if word in HITEN_APICORE_FUNCS:
        return HITEN_APICORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HITEN_APICORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HITEN_APICORE_TOKEN.sub(_hiten_apicore_replace, text)
