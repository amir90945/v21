# بسته کامل VordexFX PRO Bot v3.15.1

این ZIP شامل تمام فایل‌های لازم برای توسعه، تست و استقرار ربات است.

## فایل‌های اجرایی اصلی
- `main.py`
- `bot.py`
- `config.py`
- `Dockerfile`
- `railway.toml`
- `requirements.txt`
- `Procfile`

## بازیابی خودکار Runtime
- `restore_runtime.py`
- `vordex_runtime.zip`

در صورت حذف تصادفی پوشه‌های داخلی هنگام انتقال به GitHub، این فایل‌ها اجزای اجرایی پروژه را بازیابی می‌کنند.

## سورس کامل
- پوشه `core/`
- پوشه `modules/`
- پوشه `scripts/`
- پوشه `webapp/`
- پوشه `assets/`
- پوشه `nginx/`
- پوشه `systemd/`

## رابط کاربری و تصاویر
- والپیپر اختصاصی VordexFX
- رابط Mini App بدون استیکر و با آیکن‌های SVG
- تصاویر نمونه سیگنال خرید و فروش

## دیتابیس و تنظیمات نمونه
- `data/database.json`
- `.env.example`
- `docker-compose.yml`

## تست‌ها
پوشه `tests/` شامل تست‌های ربات، CRM، تقویم اقتصادی، سیگنال، رابط کاربری، استقرار و بازیابی Runtime است.

## مستندات و گزارش‌ها
- `README.md`
- `CHANGELOG.md`
- `FINAL_RELEASE_REPORT_FA.md`
- `RELEASE_CHECKS.txt`
- گزارش ویژگی‌ها و اصلاحات نسخه‌های قبلی

## روش استقرار در GitHub و Railway
1. ZIP را Extract کنید.
2. همه فایل‌ها و پوشه‌های داخل آن را در ریشه Repository آپلود کنید.
3. مطمئن شوید `main.py`، `Dockerfile`، `restore_runtime.py` و `vordex_runtime.zip` در صفحه اصلی Repository دیده می‌شوند.
4. تغییرات را Commit کنید.
5. در Railway گزینه Redeploy را بزنید.
6. Variables را فقط در بخش Variables Railway قرار دهید و داخل سورس ذخیره نکنید.
