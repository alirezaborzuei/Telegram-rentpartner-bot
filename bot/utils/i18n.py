"""
پلتفرم رایگان اجاره همسفر/همراه
ترجمه فارسی/انگلیسی
"""

TEXTS = {
    "fa": {
        # پیام اصلی
        "welcome": (
            "👋 سلام به پلتفرم اجاره همسفر/همراه خوش اومدی!\n\n"
            "✅ کاملا رایگان\n✅ بدون هیچ درصدی\n✅ ثبت آگهی رایگانه\n\n"
            "هر کس می‌تونه خودش قیمت بذاره و دو طرف توافق کنن.\n\n"
            "برای شروع، اطلاعات پروفایلت رو وارد کن."
        ),
        
        # ثبت‌نام
        "reg_gender": "🌈 جنسیتت رو انتخاب کن:",
        "reg_age": "🎂 سنتم چند ساله؟\n\nمثلا: 25",
        "reg_age_invalid": "❌ سن باید عدد باشه (18-60)",
        "reg_height": "📏 قدت چند سانتی‌متره؟\n\nمثلا: 175",
        "reg_height_invalid": "❌ قد باید عدد باشه (140-220)",
        "reg_weight": "⚖️ وزنت چند کیلوئه؟ (اختیاری)\n\nمثلا: 70",
        "reg_city": "📍 توی کدوم شهری؟\n\nمثلا: تهران، اصفهان، شیراز",
        "reg_bio": "✍️ یه بیو بنویس (حداکثر 200 کاراکتر)\n\nمثلا: دنبال کار هستم، مسئولیت‌پذیر و ...",
        "reg_phone": "📞 شماره تماس (اختیاری)\n\nاگه می‌خوای برای تماس بگیری بنویس",
        "reg_complete": (
            "🎉 ثبت‌نام کامل شد!\n\n"
            "حالا می‌تونی:\n"
            "• آگهی ثبت کنی و قیمت بذاری\n"
            "• آگهی‌های دیگران رو ببینی\n"
            "• مستقیم تماس بگیری\n\n"
            "از منوی اصلی شروع کن."
        ),
        
        # آگهی‌ها
        "my_ads": "📋 آگهی‌های من:\n\n",
        "no_ads": "📭 هنوز آگهی ثبت نکردی.\n\n➕ از منوی اصلی آگهی ثبت کن.",
        "ad_detail": (
            "📋 {title}\n\n"
            "💰 {price} تومان/ساعت\n"
            "⏱ حداقل: {min_hours} ساعت\n"
            "📍 شهر: {city}\n"
            "🏢 محل قرار: {meeting_place}\n\n"
            "{description}\n\n"
            "👁 بازدید: {views}\n"
            "📞 تماس: {contacts}"
        ),
        "no_ads_shown": "😔 آگهی‌ای پیدا نشد.",
        
        # ثبت آگهی
        "new_ad_title": "➕ ثبت آگهی جدید\n\n📝 عنوان آگهی رو بنویس",
        "new_ad_services": "🎯 نوع خدمات رو انتخاب کن (می‌تونی چندتا بزنی):\n\n"
                          "بعد از انتخاب، ✅ تایید رو بزن.",
        "new_ad_price": "💰 قیمت به ازای هر ساعت رو بنویس (تومان)\n\nمثلا: 500000",
        "new_ad_price_invalid": "❌ قیمت باید عدد باشه و بیشتر از صفر",
        "new_ad_min_hours": "⏱ حداقل ساعت چقدره؟\n\nمثلا: 2",
        "new_ad_meeting": "🏢 محل قرار کجاست؟\n\nمثلا: خانه خودم، محل کارم، هتل",
        "new_ad_desc": "📝 توضیحات آگهی رو بنویس (حداکثر 500 کاراکتر)\n\n"
                      "هر چیز مهمی که می‌خوای مشتری بدونه.",
        "ad_created": (
            "✅ آگهی با موفقیت ثبت شد!\n\n"
            "حالا می‌تونی آگهی‌های دیگران رو ببینی.\n"
            "از منوی اصلی شروع کن."
        ),
        
        # جستجو
        "search_results": "🔍 نتایج جستجو:\n\n{results}\n\n"
                         "برای مشاهده جزئیات، آگهی مورد نظر رو انتخاب کن.",
        "search_city_input": "📍 شهر مورد نظر رو بنویس:\n\nمثلا: تهران، اصفهان",
        "search_price_input": "💰 حداکثر قیمت (تومان/ساعت) رو بنویس:",
        
        # پروفایل
        "my_profile": (
            "👤 پروفایل من:\n\n"
            "🆔 آیدی: @{username}\n"
            "🌈 جنسیت: {gender}\n"
            "🎂 سن: {age}\n"
            "📏 قد: {height}cm\n"
            "⚖️ وزن: {weight}kg\n"
            "📍 شهر: {city}\n\n"
            "{bio}"
        ),
        "edit_profile": (
            "✏️ ویرایش پروفایل\n\n"
            "کدوم قسمت رو می‌خوای تغییر بدی؟\n\n"
            "1️⃣ بایو\n"
            "2️⃣ شماره تماس\n"
            "3️⃣ عکس پروفایل"
        ),
        
        # تماس
        "contact_info": (
            "📞 اطلاعات تماس آگهی‌دهنده:\n\n"
            "👤 {name}\n"
            "📍 شهر: {city}\n\n"
            "از روش‌های زیر برای تماس استفاده کن."
        ),
        
        # گزارش
        "report_title": "🚩 گزارش تخلف\n\n"
                       "دلیل گزارش رو بنویس (حداکثر 200 کاراکتر)",
        "report_sent": "✅ گزارش شما ثبت شد.\n\n"
                      "تیم ما بررسی خواهد کرد.",
        
        # تنظیمات
        "settings": "⚙️ تنظیمات",
        "settings_rules": (
            "📖 قوانین پلتفرم:\n\n"
            "1️⃣ این پلتفرم کاملا رایگانه\n"
            "2️⃣ هیچ درصدی از تراکنش‌ها گرفته نمی‌شه\n"
            "3️⃣ قیمت‌گذاری کاملاً آزاد\n"
            "4️⃣ دو طرف توافق می‌کنن\n"
            "5️⃣ مسئولیت توافق و معامله با خود کاربرانه\n"
            "6️⃣ گزارش تخلفات پذیرفته شده\n"
            "7️⃣ محتوای غیرقانونی ممنوع\n\n"
            "⚠️ تخلف از قوانین = مسدود شدن"
        ),
        "support": (
            "💎 حمایت از پلتفرم\n\n"
            "این پلتفرم کاملاً رایگانه و هیچ درصدی از معاملات شما گرفته نمی‌شه. "
            "اگه براتون مفید بوده و دوست دارید به پشتیبانی، نگهداری و بهتر شدنش کمک کنید، "
            "می‌تونید با ارسال استارز تلگرام از ما حمایت کنید:\n\n"
            "👉 آیدی دریافت استارز: @pedropedris\n\n"
            "🛒 اگه استارز ندارید، می‌تونید از ربات زیر تهیه کنید:\n"
            "👉 @starsboxSup\n\n"
            "ممنون که کنارمایید ❤️"
        ),
        
        # ادمین
        "admin_welcome": (
            "👑 پنل مدیریت\n\n"
            "کدوم بخش رو می‌خوای مشاهده کنی؟"
        ),
        "admin_stats": (
            "📊 آمار کلی پلتفرم:\n\n"
            "👥 کل کاربران: {users}\n"
            "📋 کل آگهی‌ها: {ads}\n"
            "✅ آگهی فعال: {active_ads}\n"
            "🚩 گزارشات حل نشده: {reports}\n"
            "💰 میانگین قیمت: {avg_price} تومان/ساعت"
        ),
        
        # خطاها
        "error": "❌ خطایی رخ داد. لطفاً دوباره تلاش کن.",
        "invalid_input": "❌ ورودی نامعتبر.",
        "unauthorized": "❌ دسترسی نداری.",
    },
    "en": {
        "welcome": (
            "👋 Welcome to the Free Companion Rental Platform!\n\n"
            "✅ Completely free\n✅ No commissions\n✅ Free listing\n\n"
            "Everyone can set their own price and both parties agree.\n\n"
            "To start, enter your profile information."
        ),
        "reg_gender": "🌈 Choose your gender:",
        "reg_age": "🎂 How old are you?\n\nExample: 25",
        "reg_age_invalid": "❌ Age must be a number (18-60)",
        "reg_height": "📏 How tall are you in cm?\n\nExample: 175",
        "reg_height_invalid": "❌ Height must be a number (140-220)",
        "reg_weight": "⚖️ What's your weight in kg? (Optional)\n\nExample: 70",
        "reg_city": "📍 Which city are you in?\n\nExample: Tehran, Isfahan, Shiraz",
        "reg_bio": "✍️ Write a bio (max 200 chars)\n\nExample: Responsible worker, looking for...",
        "reg_phone": "📞 Phone number (Optional)\n\nIf you want people to call you",
        "reg_complete": (
            "🎉 Registration complete!\n\n"
            "Now you can:\n"
            "• Create a listing and set your price\n"
            "• View others' listings\n"
            "• Contact directly\n\n"
            "Start from the main menu."
        ),
        "my_ads": "📋 My Listings:\n\n",
        "no_ads": "📭 You haven't created any listings yet.\n\n➕ Create one from the main menu.",
        "ad_detail": (
            "📋 {title}\n\n"
            "💰 {price} tomans/hour\n"
            "⏱ Minimum: {min_hours} hours\n"
            "📍 City: {city}\n"
            "🏢 Meeting place: {meeting_place}\n\n"
            "{description}\n\n"
            "👁 Views: {views}\n"
            "📞 Contacts: {contacts}"
        ),
        "no_ads_shown": "😔 No listings found.",
        "new_ad_title": "➕ Create New Listing\n\n📝 Write the listing title",
        "new_ad_services": "🎯 Select service type(s):\n\n"
                          "After selection, press ✅ Confirm.",
        "new_ad_price": "💰 Price per hour in tomans:\n\nExample: 500000",
        "new_ad_price_invalid": "❌ Price must be a number greater than zero",
        "new_ad_min_hours": "⏱ Minimum hours?\n\nExample: 2",
        "new_ad_meeting": "🏢 Where's the meeting place?\n\nExample: My place, Work, Hotel",
        "new_ad_desc": "📝 Listing description (max 500 chars)\n\n"
                      "Any important info you want clients to know.",
        "ad_created": (
            "✅ Listing created successfully!\n\n"
            "Now you can view others' listings.\n"
            "Start from the main menu."
        ),
        "search_results": "🔍 Search Results:\n\n{results}\n\n"
                         "Select a listing to see details.",
        "search_city_input": "📍 Enter city name:\n\nExample: Tehran, Isfahan",
        "search_price_input": "💰 Maximum price (tomans/hour):",
        "my_profile": (
            "👤 My Profile:\n\n"
            "🆔 ID: @{username}\n"
            "🌈 Gender: {gender}\n"
            "🎂 Age: {age}\n"
            "📏 Height: {height}cm\n"
            "⚖️ Weight: {weight}kg\n"
            "📍 City: {city}\n\n"
            "{bio}"
        ),
        "edit_profile": (
            "✏️ Edit Profile\n\n"
            "Which part do you want to change?\n\n"
            "1️⃣ Bio\n"
            "2️⃣ Phone\n"
            "3️⃣ Profile Photo"
        ),
        "contact_info": (
            "📞 Listing owner contact info:\n\n"
            "👤 {name}\n"
            "📍 City: {city}\n\n"
            "Use one of the methods below to contact."
        ),
        "report_title": "🚩 Report Violation\n\n"
                       "Write the reason (max 200 chars)",
        "report_sent": "✅ Your report was submitted.\n\n"
                      "Our team will review it.",
        "settings": "⚙️ Settings",
        "settings_rules": (
            "📖 Platform Rules:\n\n"
            "1️⃣ This platform is completely free\n"
            "2️⃣ No commissions taken from transactions\n"
            "3️⃣ Pricing is completely free\n"
            "4️⃣ Both parties agree on terms\n"
            "5️⃣ Transaction responsibility is on the user\n"
            "6️⃣ Violation reports accepted\n"
            "7️⃣ Illegal content prohibited\n\n"
            "⚠️ Violation = Ban"
        ),
        "support": (
            "💎 Support the Platform\n\n"
            "This platform is completely free and takes no commission from your deals. "
            "If it has been useful and you'd like to help with support, maintenance and improvement, "
            "you can support us by sending Telegram Stars:\n\n"
            "👉 Stars recipient: @pedropedris\n\n"
            "🛒 Don't have Stars? Buy them from this bot:\n"
            "👉 @starsboxSup\n\n"
            "Thanks for being with us ❤️"
        ),
        "admin_welcome": (
            "👑 Admin Panel\n\n"
            "Which section do you want to view?"
        ),
        "admin_stats": (
            "📊 Platform Statistics:\n\n"
            "👥 Total Users: {users}\n"
            "📋 Total Listings: {ads}\n"
            "✅ Active Listings: {active_ads}\n"
            "🚩 Unresolved Reports: {reports}\n"
            "💰 Average Price: {avg_price} tomans/hour"
        ),
        "error": "❌ An error occurred. Please try again.",
        "invalid_input": "❌ Invalid input.",
        "unauthorized": "❌ Unauthorized.",
    }
}


def get_text(lang: str, key: str, **kwargs) -> str:
    """دریافت متن با جایگذاری متغیرها"""
    default_lang = "fa"  # Persian is default
    lang_texts = TEXTS.get(lang, TEXTS.get(default_lang, TEXTS["fa"]))
    text = lang_texts.get(key, key)
    
    # جایگذاری متغیرها
    if kwargs:
        for k, v in kwargs.items():
            text = text.replace(f"{{{k}}}", str(v))
    
    return text


def get_default_lang() -> str:
    """زبان پیش‌فرض"""
    return "fa"
