# Mini Task Tracker — Django

سامانه ثبت و پیگیری فعالیت‌ها مطابق دستورالعمل پروژه عملی Django.

## امکانات
- فهرست و جزئیات فعالیت‌ها
- ثبت و ویرایش با `ModelForm` و اعتبارسنجی
- حذف فقط با درخواست `POST` و صفحه تأیید
- تغییر وضعیت با `POST` و CSRF
- پنل Django Admin
- قالب مشترک با Template Inheritance و فایل CSS
- پایگاه داده SQLite و Migration اولیه
- آزمون‌های خودکار برای عملکردهای اصلی

## اجرای آنلاین با GitHub Codespaces

1. فایل ZIP را از حالت فشرده خارج کن.
2. وارد GitHub شو و یک مخزن جدید (Repository) بساز.
3. فایل‌های داخل پوشه `mini_task_tracker` را در مخزن بارگذاری کن (Upload files) و Commit کن.
4. در مخزن، دکمه **Code** را بزن و زبانه **Codespaces** را انتخاب کن؛ سپس **Create codespace on main** را بزن.
5. پس از باز شدن محیط VS Code آنلاین، در Terminal دستورات زیر را اجرا کن:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

6. Codespaces معمولاً پنجره‌ای برای باز کردن پورت 8000 نشان می‌دهد. در زبانه **Ports**، پورت 8000 را روی **Public** نگذار؛ حالت Private کافی است. روی آیکون Open in Browser کلیک کن.
7. برای پنل مدیریت به `/admin/` در همان آدرس Codespaces برو.

> اگر ترمینال Codespaces از قبل محیط مجازی یا Python آماده دارد، باز هم مراحل نصب وابستگی‌ها را انجام بده. اطلاعات ورود مدیر را خودت بساز و در اختیار دیگران قرار نده.

## اجرای محلی (اختیاری)

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

سپس `http://127.0.0.1:8000/` را باز کن.

## آزمایش

```bash
python manage.py check
python manage.py test
```

## نکته تحویل
پروژه را اجرا کن و از صفحات واقعی برنامه (فهرست، ثبت، جزئیات، ویرایش، تأیید حذف، تغییر وضعیت و Admin) تصویر بگیر. تصاویر واقعی را در PDF مستند تحویل قرار بده. این ZIP شامل تصویر ساختگی یا اطلاعات ورود از پیش تعیین‌شده نیست.

## ساختار اصلی

```text
mini_task_tracker/
├── config/
├── tasks/
│   ├── migrations/
│   ├── static/tasks/style.css
│   └── templates/tasks/
├── manage.py
├── requirements.txt
└── README.md
```
