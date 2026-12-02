# مكتبة threading للغة APL

كلمات عربية إضافية للغة APL (threading).

## التثبيت

```
عمار مكتبة تحميل threading
```

أو من داخل مشروعك:

```apl
استورد threading
```

## الاستخدام

المكتبة مكتوبة بـ Python القياسي بس، مفيش أي حزمة خارجية.

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أنشئ_ثريد` | `threading.Thread` | دالة |
| `ابدأ_خيوط` | `thread.start` | دالة |
| `انتظر_خيوط` | `thread.join` | دالة |
| `ألغى_خيوط` | `thread.cancel` | دالة |
| `نشط` | `thread.is_alive` | دالة |
| `اسم` | `thread.name` | دالة |
| `دايمون` | `thread.daemon` | دالة |
| `أنشئ_قفل` | `threading.Lock` | دالة |
| `امتلك_خيوط` | `lock.acquire` | دالة |
| `أطلق_خيوط` | `lock.release` | دالة |
| `أنشئ_إشارة` | `threading.Semaphore` | دالة |
| `أنشئ_حدث` | `threading.Event` | دالة |
| `انتظر_حدث_خيوط` | `event.wait` | دالة |
| `أطلق_حدث_خيوط` | `event.set` | دالة |
| `امسح_حدث_خيوط` | `event.clear` | دالة |
| `أنشئ_مؤقت_خيوط` | `threading.Timer` | دالة |
| `ثريد_حالي` | `threading.current_thread` | دالة |
| `عداد_ثريدات` | `threading.active_count` | دالة |
| `نوم_خيوط` | `time.sleep` | دالة |
| `ثريد` | `threading.Thread` | دالة |
| `حدث_خيوط` | `threading.Event` | دالة |
| `قفل_خيوط` | `threading.Lock` | دالة |
| `مؤقت_خيوط` | `threading.Timer` | دالة |
| `مهمة_خيوط` | `threading.Thread` | دالة |

## الملفات

- `apl-library.json` — إعدادات المكتبة اللي مدير الحزم بيقراها.
- `threading_funcs.py` — كود المكتبة.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي وحدات من مكتبة Python القياسية، والحقوق هناك لمؤسسة Python وبرخصة PSF.
