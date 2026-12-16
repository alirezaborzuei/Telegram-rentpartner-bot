# راهنمای استقرار رایگان ربات تلگرام @Rentpartner_bot

## ✅ بهترین گزینه: Railway (پیشنهادی)

Railway بهترین گزینه برای ربات‌های Python با long-polling است:
- ✅ **رایگان برای همیشه** (500 ساعت اجرا در ماه، کافی برای 24/7)
- ✅ **حجم دیتابیس پایدار** (Volume برای SQLite)
- ✅ **خوب برای long-polling** (خواب نمی‌رود مثل Render)
- ✅ **استقرار مستقیم از GitHub**

---

## 🚀 مراحل استقرار در Railway

### 1. پیش‌نیازها
- اکانت GitHub
- اکانت Railway (با GitHub ثبت‌نام کنید)

### 2. پوش کردن کد به GitHub
```bash
cd "E:\Projects\bot telegram"
git init
git add .
git commit -m "Initial commit: RentPartner bot"
# در GitHub یک repository جدید بسازید (مثلاً rentpartner-bot)
git remote add origin https://github.com/YOUR_USERNAME/rentpartner-bot.git
git branch -M main
git push -u origin main
```

### 3. استقرار در Railway
1. به [railway.app](https://railway.app) بروید
2. **New Project** → **Deploy from GitHub repo**
3. مخزن `rentpartner-bot` را انتخاب کنید
4. Railway به صورت خودکار `Dockerfile` را تشخیص می‌دهد

### 4. تنظیم متغیرهای محیطی (مهم!)
در تب **Variables** پروژه Railway، موارد زیر را اضافه کنید:
| کلید | مقدار |
|------|-------|
| `BOT_TOKEN` | `9126783619:AAEDPDQMif-Qk109OPvuQVpBTz8DwOIlirI` |
| `BOT_ADMINS` | `YOUR_TELEGRAM_ID` (آیدی عددی خودتان) |

> **نکته:** آیدی عددی خودتان را از @userinfobot بگیرید.

### 5. ایجاد Volume برای دیتابیس (برای حفظ داده‌ها)
1. در تب **Settings** → **Volumes**
2. **New Volume** → نام: `bot_data` → Mount Path: `/app/bot_data`
3. این باعث می‌شود دیتابیس SQLite بعد از ریستارت حفظ شود

### 6. استقرار و اجرا
- Railway به صورت خودکار build و deploy می‌کند
- در تب **Deployments** لاگ‌ها را ببینید: `✅ Bot started successfully!`

---

## 🔧 گزینه‌های جایگزین رایگان

### 1. Koyeb (رایگان، مشابه Railway)
- [koyeb.com](https://koyeb.com) → Deploy from GitHub
- تنظیمات مشابه Railway
- Free tier: 512MB RAM، 1 vCPU

### 2. Fly.io (اعتبار رایگان $5/ماه)
```bash
flyctl launch --dockerfile Dockerfly.toml
flyctl secrets set BOT_TOKEN=... BOT_ADMINS=...
flyctl volumes create bot_data --size 1
flyctl deploy
```

### 3. Render (رایگان اما بعد از 15 دقیقه غیرفعال می‌شود)
- برای **webhook** مناسب است، برای **polling** نه
- اگر webhook می‌خواهید: `WEBHOOK_URL` تنظیم کنید

### 4. Replit (رایگان، محدودیت‌های بیشتر)
- مناسب برای تست، نه پروداکشن 24/7

---

## 🖼️ تنظیم عکس پروفایل ربات

عکس `bot_profile.png` در پوشه پروژه ساخته شده. در BotFather:

```
/setuserpic
@Rentpartner_bot
(فایل bot_profile.png را ارسال کنید)
```

یا از تلگرام دسکتاپ: 右 کلیک روی ربات → Edit Profile → Change Photo

---

## ✅ چک‌لیست نهایی

- [ ] کد در GitHub پوش شده
- [ ] پروژه در Railway ساخته شده
- [ ] متغیر `BOT_TOKEN` تنظیم شده
- [ ] متغیر `BOT_ADMINS` تنظیم شده (آیدی عددی شما)
- [ ] Volume `bot_data` ایجاد و mount شده
- [ ] Deploy موفق شده (لاگ: `✅ Bot started successfully!`)
- [ ] ربات در تلگرام کار می‌کند (`/start`)
- [ ] عکس پروفایل تنظیم شده

---

## 🐛 عیب‌یابی رایج

| مشکل | راه‌حل |
|-------|--------|
| `BOT_TOKEN environment variable is required!` | متغیر BOT_TOKEN در Railway Variables تنظیم نشده |
| ربات استارت می‌شود اما جواب نمی‌دهد | لاگ‌ها را چک کنید، احتمالاً ادمین آیدی اشتباه است |
| دیتابیس بعد از ریستارت پاک می‌شود | Volume ایجاد نشده یا mount path اشتباه است (`/app/bot_data`) |
| Build failed | `requirements.txt` و `Dockerfile` را چک کنید |

---

## 💡 نکات مهم

1. **امنیت**: توکن ربات را در کد هاردکد نکنید، فقط در Environment Variables
2. **بک‌آپ**: برای بک‌آپ دیتابیس، فایل `/app/bot_data/bot.db` را دانلود کنید
3. **مقیاس‌دهی**: Railway به صورت خودکار ریستارت می‌کند در صورت کرش
4. **لاگ‌ها**: در Railway تب Deployments → View Logs

---

## 📞 پشتیبانی

اگر مشکلی پیش آمد:
1. لاگ‌های Railway را چک کنید
2. مطمئن شوید BOT_TOKEN صحیح است
3. آیدی ادمین (BOT_ADMINS) عددی و صحیح باشد

ربات شما الان برای همیشه رایگان روی Railway اجرا می‌شود! 🎉