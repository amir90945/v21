# گزارش نهایی VordexFX PRO Bot v3.15.1

این نسخه خطای Railway با متن `ModuleNotFoundError: No module named 'core'` را رفع می‌کند. علت خطا ناقص‌بودن محتوای Repository و حذف پوشه‌های تو در تو هنگام آپلود وب GitHub بود، نه مشکل کلیدهای API یا Variables.

## راه‌حل فنی

- فایل `vordex_runtime.zip` در ریشه پروژه قرار دارد.
- بسته شامل فایل‌های اجرایی ضروری `core`، `modules`، `assets`، `webapp` و `scripts` است.
- Dockerfile پیش از ادامه Build کامل‌بودن پروژه را بررسی و فایل‌های مفقود را بازیابی می‌کند.
- `main.py` همین بررسی را دوباره در Startup انجام می‌دهد.
- استخراج فقط برای مسیرهای مجاز انجام می‌شود، CRC بسته بررسی می‌شود و فایل موجود بازنویسی نمی‌شود.
- `PYTHONPATH=/app` به Docker اضافه شده و import واقعی `core.db` و `modules.admin_access` در Build آزمایش می‌شود.

## فایل‌های ضروری ریشه GitHub

`main.py`، `bot.py`، `config.py`، `restore_runtime.py`، `vordex_runtime.zip`، `Dockerfile` و `requirements.txt` باید در ریشه Repository باشند.
