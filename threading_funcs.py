"""
APL - Threading Library
Full threading wrapper with Arabic keywords
"""

THREADING_FUNCS = {
    # إنشاء الكائنات
    "أنشئ_ثريد": "threading.Thread",
    "ثريد": "threading.Thread",
    "مهمة_خيوط": "threading.Thread",
    "أنشئ_قفل": "threading.Lock",
    "قفل_خيوط": "threading.Lock",
    "أنشئ_إشارة": "threading.Semaphore",
    "أنشئ_حدث": "threading.Event",
    "حدث_خيوط": "threading.Event",
    "أنشئ_مؤقت_خيوط": "threading.Timer",
    "مؤقت_خيوط": "threading.Timer",
    # معلومات عامة
    "ثريد_حالي": "threading.current_thread",
    "عداد_ثريدات": "threading.active_count",
    "نوم_خيوط": "time.sleep",
}

THREADING_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(THREADING_FUNCS.keys(), key=len, reverse=True)) + r")\s*\("

# دوال بتتنادى على الكائن بعد نقطة: ث.ابدأ_خيوط()
THREADING_METHODS = {
    "ابدأ_خيوط": "start",
    "انتظر_خيوط": "join",
    "ألغى_خيوط": "cancel",
    "نشط": "is_alive",
    "امتلك_خيوط": "acquire",
    "أطلق_خيوط": "release",
    "انتظر_حدث_خيوط": "wait",
    "أطلق_حدث_خيوط": "set",
    "امسح_حدث_خيوط": "clear",
}

THREADING_METHOD_PATTERN = r"\.(" + "|".join(sorted(THREADING_METHODS.keys(), key=len, reverse=True)) + r")\s*\("

# خصائص بعد نقطة بدون أقواس: ث.اسم
THREADING_PROPS = {
    "اسم": "name",
    "دايمون": "daemon",
}

THREADING_PROP_PATTERN = r"\.(" + "|".join(sorted(THREADING_PROPS.keys(), key=len, reverse=True)) + r")(?![\w\u0600-\u06FF])"

THREADING_HELP = [
    "# === إنشاء ===",
    "ثريد(target=دالة)          - إنشاء ثريد",
    "مهمة_خيوط(target=دالة)     - نفس ثريد",
    "أنشئ_ثريد(target=دالة)     - نفس ثريد",
    "أنشئ_قفل() / قفل_خيوط()    - قفل Lock",
    "أنشئ_إشارة(ن)              - Semaphore",
    "أنشئ_حدث() / حدث_خيوط()    - Event",
    "أنشئ_مؤقت_خيوط(ثوان, دالة) - Timer (ومعها مؤقت_خيوط)",
    "ثريد_حالي()                - الثريد الحالي",
    "عداد_ثريدات()              - عدد الثريدات النشطة",
    "نوم_خيوط(ثوان)             - time.sleep",
    "# === بعد نقطة على الكائن ===",
    "ث.ابدأ_خيوط()              - بدء الثريد",
    "ث.انتظر_خيوط()             - انتظار انتهاء الثريد",
    "ث.نشط()                    - هل الثريد نشط",
    "م.ألغى_خيوط()              - إلغاء المؤقت (Timer.cancel)",
    "ق.امتلك_خيوط()             - امتلاك القفل",
    "ق.أطلق_خيوط()              - إطلاق القفل",
    "ح.انتظر_حدث_خيوط()         - انتظار الحدث",
    "ح.أطلق_حدث_خيوط()          - تفعيل الحدث (set)",
    "ح.امسح_حدث_خيوط()          - مسح الحدث",
    "# === خصائص بدون أقواس ===",
    "ث.اسم                      - اسم الثريد",
    "ث.دايمون                   - ثريد خلفي؟",
]

IMPORT_NAME = "threading"
IMPORT_CHECK = r"threading\."
IMPORT_STATEMENT = "import threading"
