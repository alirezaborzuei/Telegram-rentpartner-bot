"""
پلتفرم رایگان اجاره همسفر/همراه - کیبوردهای اینلاین
"""
from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton,
)


IRANIAN_PROVINCES = [
    "تهران", "اصفهان", "فارس", "خوزستان", "آذربایجان شرقی", "آذربایجان غربی",
    "كرمان", "خراسان رضوی", "گلستان", "اردبیل", "مازندران", "گیلان",
    "لرستان", "همدان", "يزد", "كرمانشاه", "قم", "قزوین",
    "سمنان", "زنجان", "کهگیلویه و بویراحمد", "بوشهر", "هرمزگان",
    "سیستان و بلوچستان", "چهارمحال و بختیاری", "کردستان", "گیلان",
    "آیل", "مشهد", " شیراز",
]
# Remove duplicates while preserving order
_IRANIAN_PROVINCES_CLEAN = []
for p in IRANIAN_PROVINCES:
    p = p.strip()
    if p and p not in _IRANIAN_PROVINCES_CLEAN:
        _IRANIAN_PROVINCES_CLEAN.append(p)
IRANIAN_PROVINCES = _IRANIAN_PROVINCES_CLEAN


def is_valid_phone(phone: str) -> bool:
    """اعتبارسنجی شماره تماس برای tel: URL"""
    if not phone:
        return False
    cleaned = phone.strip()
    if not cleaned:
        return False
    if not any(c.isdigit() for c in cleaned):
        return False
    return True


def format_price(price) -> str:
    """Format price with thousand separators"""
    try:
        price = int(price)
    except (TypeError, ValueError):
        return str(price)
    return f"{price:,}"


def get_main_keyboard() -> ReplyKeyboardMarkup:
    """کیبورد اصلی"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📋 آگهی‌ها"),
                KeyboardButton(text="➕ ثبت آگهی"),
            ],
            [
                KeyboardButton(text="📝 ثبت‌نام"),
                KeyboardButton(text="📄 آگهی‌های من"),
            ],
            [
                KeyboardButton(text="👤 پروفایل من"),
                KeyboardButton(text="⚙️ تنظیمات"),
            ],
            [
                KeyboardButton(text="📖 قوانین"),
                KeyboardButton(text="💎 حمایت از پلتفرم"),
            ],
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )


def get_support_keyboard() -> InlineKeyboardMarkup:
    """کیبورد حمایت از پلتفرم (استارز)"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💎 ارسال استارز به @pedropedris",
                    url="https://t.me/pedropedris"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🛒 خرید استارز از @starsBoxApp",
                    url="https://t.me/starsBoxApp"
                ),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_stars_keyboard(bot_username: str = "Rentpartner_bot") -> InlineKeyboardMarkup:
    """کیبورد حمایت با استارز"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💎 ارسال استارز به @pedropedris",
                    url="https://t.me/pedropedris"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🛒 خرید استارز از @starsBoxApp",
                    url="https://t.me/starsBoxApp"
                ),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_ad_keyboard(ad_id: int, bot_username: str = "Rentpartner_bot") -> InlineKeyboardMarkup:
    """کیبورد نمایش آگهی - یک آیتم با دکمه‌های زیر"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="📞 تماس", callback_data=f"contact:{ad_id}"),
                InlineKeyboardButton(text="💬 پیام", callback_data=f"message:{ad_id}"),
            ],
            [
                InlineKeyboardButton(text="🔗 لینک اشتراک", url=f"https://t.me/{bot_username}?start=ad_{ad_id}"),
                InlineKeyboardButton(text="🚩 گزارش", callback_data=f"report:{ad_id}"),
            ],
        ]
    )


def get_my_ads_keyboard(ads: list) -> InlineKeyboardMarkup:
    """کیبورد آگهی‌های من"""
    buttons = []
    for ad in ads:
        status = "✅ فعال" if ad.is_active else "❌ غیرفعال"
        buttons.append([
            InlineKeyboardButton(
                text=f"#{ad.id} - {status} - {ad.title or 'بدون عنوان'}",
                callback_data=f"view_my_ad:{ad.id}"
            )
        ])
    buttons.append([
        InlineKeyboardButton(text="↩️ بازگشت", callback_data="back")
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_ad_view_keyboard(ad_id: int, bot_username: str = "Rentpartner_bot") -> InlineKeyboardMarkup:
    """کیبورد مدیریت آگهی (مالک)"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✏️ ویرایش", callback_data=f"edit_ad:{ad_id}"),
                InlineKeyboardButton(text="🚫 غیرفعال", callback_data=f"deactivate_ad:{ad_id}"),
            ],
            [
                InlineKeyboardButton(text="🗑️ حذف", callback_data=f"delete_ad:{ad_id}"),
                InlineKeyboardButton(text="🔗 لینک اشتراک", url=f"https://t.me/{bot_username}?start=ad_{ad_id}"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_city_keyboard(selected: str = None, page: int = 0) -> InlineKeyboardMarkup:
    """کیبورد انتخاب شهر/استان از استان‌های ایران"""
    per_page = 8
    total_pages = (len(IRANIAN_PROVINCES) + per_page - 1) // per_page
    start = page * per_page
    end = start + per_page
    cities_page = IRANIAN_PROVINCES[start:end]

    buttons = []
    for i in range(0, len(cities_page), 2):
        row = []
        for city in cities_page[i:i+2]:
            mark = "✅ " if selected == city else ""
            row.append(InlineKeyboardButton(
                text=f"{mark}{city}",
                callback_data=f"city:{city}"
            ))
        buttons.append(row)

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️ قبلی", callback_data=f"citypage:{page-1}"))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text="بعدی ➡️", callback_data=f"citypage:{page+1}"))
    if nav:
        buttons.append(nav)

    buttons.append([
        InlineKeyboardButton(text="✅ تایید", callback_data="city_confirm"),
        InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_city_filter_keyboard(page: int = 0) -> InlineKeyboardMarkup:
    """کیبورد انتخاب شهر برای فیلتر آگهی‌ها"""
    per_page = 8
    total_pages = (len(IRANIAN_PROVINCES) + per_page - 1) // per_page
    start = page * per_page
    end = start + per_page
    cities_page = IRANIAN_PROVINCES[start:end]

    buttons = []
    for i in range(0, len(cities_page), 2):
        row = []
        for city in cities_page[i:i+2]:
            row.append(InlineKeyboardButton(
                text=city,
                callback_data=f"cityfilter:{city}"
            ))
        buttons.append(row)

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️ قبلی", callback_data=f"cityfilterpage:{page-1}"))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text="بعدی ➡️", callback_data=f"cityfilterpage:{page+1}"))
    if nav:
        buttons.append(nav)

    buttons.append([
        InlineKeyboardButton(text="❌ حذف فیلتر", callback_data="cityfilter:none"),
        InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_service_types_keyboard(services: list, selected: list = None) -> InlineKeyboardMarkup:
    """کیبورد انتخاب نوع خدمات"""
    selected = selected or []
    buttons = []
    for svc in services:
        mark = "✅ " if svc.id in selected else ""
        buttons.append([
            InlineKeyboardButton(
                text=f"{mark}{svc.name_fa}",
                callback_data=f"service:{svc.id}"
            )
        ])
    buttons.append([
        InlineKeyboardButton(text="✅ تایید", callback_data="confirm_services"),
        InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_settings_keyboard() -> InlineKeyboardMarkup:
    """کیبورد تنظیمات"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="📞 شماره تماس", callback_data="settings_phone"),
                InlineKeyboardButton(text="📸 تغییر عکس", callback_data="settings_photo"),
            ],
            [
                InlineKeyboardButton(text="🌐 زبان", callback_data="settings_language"),
                InlineKeyboardButton(text="📍 شهر", callback_data="settings_city"),
            ],
            [
                InlineKeyboardButton(text="📖 قوانین", callback_data="settings_rules"),
                InlineKeyboardButton(text="💎 حمایت", callback_data="support"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_back_keyboard() -> InlineKeyboardMarkup:
    """دکمه بازگشت"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="↩️ بازگشت", callback_data="back")],
        ]
    )


def get_gender_keyboard() -> InlineKeyboardMarkup:
    """کیبورد انتخاب جنسیت"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="👦 مرد", callback_data="gender:male"),
                InlineKeyboardButton(text="👧 زن", callback_data="gender:female"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_phone_skip_keyboard() -> InlineKeyboardMarkup:
    """کیبورد شماره تماس با دکمه رد کن"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⏭ رد کردن", callback_data="phone:skip"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_admin_keyboard() -> InlineKeyboardMarkup:
    """کیبورد ادمین"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="👥 کاربران", callback_data="admin_users"),
                InlineKeyboardButton(text="📋 آگهی‌ها", callback_data="admin_ads"),
            ],
            [
                InlineKeyboardButton(text="🚩 گزارشات", callback_data="admin_reports"),
                InlineKeyboardButton(text="📊 آمار", callback_data="admin_stats"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_contact_keyboard(user: dict) -> InlineKeyboardMarkup:
    """کیبورد نمایش اطلاعات تماس - فقط دکمه‌های معتبر"""
    buttons = []
    phone = user.get("phone")
    if phone and is_valid_phone(phone):
        buttons.append([
            InlineKeyboardButton(text="📞 شماره تماس", url=f"tel:{phone}")
        ])
    if user.get("username"):
        buttons.append([
            InlineKeyboardButton(text="💬 تلگرام", url=f"https://t.me/{user['username']}")
        ])
    buttons.append([
        InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_language_keyboard() -> InlineKeyboardMarkup:
    """کیبورد انتخاب زبان"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇮🇷 فارسی", callback_data="lang:fa"),
                InlineKeyboardButton(text="🇺🇸 English", callback_data="lang:en"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_sort_keyboard() -> InlineKeyboardMarkup:
    """کیبورد مرتب‌سازی آگهی‌ها"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🆕 جدیدترین", callback_data="sort:newest"),
                InlineKeyboardButton(text="💰 ارزان‌ترین", callback_data="sort:cheapest"),
            ],
            [
                InlineKeyboardButton(text="💎 گران‌ترین", callback_data="sort:most_expensive"),
                InlineKeyboardButton(text="📍 فیلتر شهر", callback_data="filter_city"),
            ],
            [
                InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
            ],
        ]
    )


def get_pagination_keyboard(page: int, total_pages: int, sort_by: str, city_filter: str = None) -> InlineKeyboardMarkup:
    """کیبورد صفحه‌بندی آگهی‌ها"""
    buttons = []

    nav = []
    if page > 0:
        city_part = f":{city_filter}" if city_filter else ""
        nav.append(InlineKeyboardButton(text="⬅️ قبلی", callback_data=f"page:{page-1}:{sort_by}{city_part}"))
    if page < total_pages - 1:
        city_part = f":{city_filter}" if city_filter else ""
        nav.append(InlineKeyboardButton(text="بعدی ➡️", callback_data=f"page:{page+1}:{sort_by}{city_part}"))
    if nav:
        buttons.append(nav)

    buttons.append([
        InlineKeyboardButton(text="↩️ بازگشت", callback_data="back"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)
