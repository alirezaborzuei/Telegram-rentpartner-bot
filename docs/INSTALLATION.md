# راهنمای نصب و راه‌اندازی

## پیشنیازها
- Python 3.10+
- Bot Token از @BotFather

## مراحل نصب

### ۱. کلون پروژه
```bash
git clone <repo-url>
cd telegram-adjareh-bot
```

### ۲. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### ۳. تنظیم متغیر محیطی
```bash
# فایل .env رو ویرایش کنید
BOT_TOKEN="YOUR_BOT_TOKEN_HERE"
BOT_ADMINS="YOUR_TELEGRAM_ID"
```

### ۴. اجرا
```bash
python main.py
# یا
python -m bot
```

## گرفتن Bot Token

1. تلگرام رو باز کنید
2. @BotFather رو سرچ کنید
3. /newbot رو بفرستید
4. نام و Username رو انتخاب کنید
5. توکن رو کپی کنید

## دستورات بات

| دستور | توضیح |
|-------|-------|
| /start | شروع ربات |
| /help | راهنما |
| /rules | قوانین |
| /myprofile | پروفایل من |
| /edit | ویرایش پروفایل |
| /newad | ثبت آگهی جدید |
| /myads | آگهی‌های من |
| /search | جستجو |
| /random | آگهی تصادفی |
| /settings | تنظیمات |
| /support | حمایت از پلتفرم (استارز) |
| /admin | دستورات ادمین |

## ساختار فایل‌ها

```
telegram-adjareh-bot/
├── bot/
│   ├── __init__.py
│   ├── __main__.py
│   ├── bot.py              # تنظیمات بات
│   ├── main.py             # نقطه ورود
│   ├── models.py           # مدل‌های دیتابیس
│   ├── database.py         # عملیات CRUD
│   ├── handlers.py         # هندلرها
│   ├── keyboards.py        # کیبوردها
│   ├── states.py           # وضعیت‌ها
│   └── utils/
│       ├── __init__.py
│       ├── i18n.py         # ترجمه
│       ├── filters.py      # فیلترها
│       └── middlewares.py  # میان‌افزارها
├── static/
├── docs/
├── requirements.txt
├── .env
├── .env.example
└── README.md
```
