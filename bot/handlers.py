"""
پلتفرم رایگان اجاره همسفر/همراه
 هندلرهای اصلی بات - نسخه بازنویسی‌شده و تصحیح‌شده
"""
import json
import logging
import os
from datetime import datetime
from sqlalchemy import func

from aiogram import Router, F, Bot
from aiogram.types import (
    Message, CallbackQuery, LinkPreviewOptions,
    LabeledPrice
)
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from .states import (
    RegistrationState, AdCreationState,
    AdEditState, SearchState, MessagingState,
    ProfileState,
)
from .keyboards import (
    get_main_keyboard, get_ad_keyboard,
    get_my_ads_keyboard, get_ad_view_keyboard,
    get_city_keyboard, get_service_types_keyboard,
    get_settings_keyboard, get_back_keyboard,
    get_admin_keyboard, get_contact_keyboard,
    get_support_keyboard, get_language_keyboard,
    get_stars_keyboard,
    IRANIAN_PROVINCES,
    is_valid_phone,
    format_price,
)
from .database import (
    get_user_by_telegram_id, create_or_update_user,
    update_user_profile, get_ads, get_ad_by_id,
    create_ad, update_ad, deactivate_ad, activate_ad,
    delete_ad, record_ad_view, get_my_ads,
    record_contact, send_message, get_recent_messages,
    get_all_users, get_all_ads, get_user_stats,
    get_service_types, get_service_type_by_id,
    get_user_report_stats, get_unresolved_reports,
    resolve_report, get_recent_ads, get_random_ads,
    get_city_list, get_price_stats, SessionLocal,
    User, Ad, Report,
)
from .utils.i18n import get_text

# لاگینگ
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# روتر اصلی
main_router = Router()

# ===== تنظیمات ادمین از متغیر محیطی =====
_RAW_ADMINS = os.getenv("BOT_ADMINS", "123456789")
ADMIN_IDS = [int(x) for x in _RAW_ADMINS.split(",") if x.strip().isdigit()]

# نام ربات برای لینک اشتراک
BOT_USERNAME = os.getenv("BOT_USERNAME", "Rentpartner_bot")


# ============ دستورات اصلی ============

@main_router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    """دستور /start"""
    db = SessionLocal()
    try:
        user = get_user_by_telegram_id(db, message.from_user.id)

        if not user:
            user = create_or_update_user(
                db, message.from_user.id,
                username=message.from_user.username,
                first_name=message.from_user.first_name
            )

        await state.clear()

        # بررسی deep link برایAGAHI
        text = message.text or ""
        if text.startswith("/start ad_"):
            try:
                ad_id = int(text.replace("/start ad_", ""))
                ad = get_ad_by_id(db, ad_id)
                if ad:
                    await _send_ad_card(message, ad, db, user_id=message.from_user.id)
                    return
            except ValueError:
                pass

        # Deep link برای استارز
        if text.startswith("/start stars"):
            await message.answer(
                "💎 حمایت از پلتفرم با استارز\n\n"
                "برای ارسال استارز، روی دکمه زیر کلیک کنید:\n"
                "https://t.me/pedropedris",
                reply_markup=get_stars_keyboard(BOT_USERNAME)
            )
            return

        if not user.is_registered:
            await state.set_state(RegistrationState.waiting_gender)
            lang = user.language or "fa"
            await message.answer(get_text(lang, "welcome"))
            await message.answer(get_text(lang, "reg_gender"))
            return

        # پیام خوشامدگویی
        await message.answer(
            f"👋 سلام {user.first_name or 'کاربر'}!\n\n"
            "به پلتفرم اجاره همسفر/همراه خوش اومدی!\n\n"
            "✅ کاملا رایگان\n"
            "✅ بدون هیچ درصدی\n"
            "✅ ثبت آگهی رایگانه\n\n"
            "هر کس می‌تونه خودش قیمت بذاره و دو طرف توافق کنن.",
            reply_markup=get_main_keyboard()
        )

    except Exception as e:
        logger.error(f"Error in /start: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


@main_router.message(Command("help"))
async def cmd_help(message: Message):
    """دستور /help"""
    help_text = (
        "📖 راهنمای ربات:\n\n"
        "/start - شروع ربات\n"
        "/help - نمایش این پیام\n"
        "/myprofile - مشاهده پروفایل من\n"
        "/edit - ویرایش پروفایل\n"
        "/newad - ثبت آگهی جدید\n"
        "/myads - آگهی‌های من\n"
        "/settings - تنظیمات\n"
        "/rules - قوانین\n"
        "/support - حمایت از پلتفرم\n"
        "/admin - دستورات ادمین (فقط ادمین‌ها)\n"
        "/stats - آمار پلتفرم (فقط ادمین)\n"
    )
    await message.answer(help_text, reply_markup=get_main_keyboard())


@main_router.message(Command("rules"))
async def cmd_rules(message: Message):
    """دستور /rules"""
    await message.answer(get_text("fa", "settings_rules"))


@main_router.message(Command("myprofile"))
async def cmd_myprofile(message: Message):
    """دستور /myprofile"""
    db = SessionLocal()
    try:
        user = get_user_by_telegram_id(db, message.from_user.id)
        if not user:
            return

        lang = user.language or "fa"
        bio = f"{user.bio}\n\n" if user.bio else ""
        text = get_text(lang, "my_profile").format(
            username=user.username or "unknown",
            gender="مرد" if user.gender == "male" else "زن",
            age=user.age or "—",
            height=user.height or "—",
            weight=user.weight or "—",
            city=user.city or "—",
            bio=bio
        )

        await message.answer(text, reply_markup=get_back_keyboard())

    except Exception as e:
        logger.error(f"Error in my_profile: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


@main_router.message(Command("edit"))
async def cmd_edit(message: Message):
    """دستور /edit"""
    await message.answer(get_text("fa", "edit_profile"))


@main_router.message(Command("newad"))
async def cmd_newad(message: Message, state: FSMContext):
    """دستور /newad"""
    await message.answer(get_text("fa", "new_ad_title"))
    await state.set_state(AdCreationState.waiting_title)


@main_router.message(Command("myads"))
async def cmd_myads(message: Message):
    """دستور /myads"""
    db = SessionLocal()
    try:
        ads = get_my_ads(db, message.from_user.id)
        if not ads:
            await message.answer(get_text("fa", "no_ads"))
            return

        text = get_text("fa", "my_ads")
        for ad in ads:
            status = "✅ فعال" if ad.is_active else "❌ غیرفعال"
            text += f"#{ad.id} - {status}: {ad.title or 'بدون عنوان'}\n"

        await message.answer(text, reply_markup=get_my_ads_keyboard(ads))

    except Exception as e:
        logger.error(f"Error in myads: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


@main_router.message(Command("settings"))
async def cmd_settings(message: Message):
    """دستور /settings"""
    await message.answer(get_text("fa", "settings"), reply_markup=get_settings_keyboard())


@main_router.message(Command("support"))
async def cmd_support(message: Message):
    """دستور /support"""
    await message.answer(
        get_text("fa", "support"),
        reply_markup=get_stars_keyboard(BOT_USERNAME),
        link_preview_options=LinkPreviewOptions(is_disabled=True)
    )


# ============ دکمه‌های کیبورد اصلی ============

@main_router.message(F.text == "📋 آگهی‌ها")
async def kb_ads(message: Message):
    """دکمه آگهی‌ها - نمایش آیتم به آیتم با مرتب‌سازی"""
    await message.answer(
        "📋 آگهی‌های موجود\n\n"
        "چگونه می‌خواهید آگهی‌ها مرتب شوند؟",
        reply_markup=get_sort_keyboard()
    )


@main_router.message(F.text == "➕ ثبت آگهی")
async def kb_new_ad(message: Message, state: FSMContext):
    """دکمه ثبت آگهی"""
    await message.answer(get_text("fa", "new_ad_title"))
    await state.set_state(AdCreationState.waiting_title)


@main_router.message(F.text == "👤 پروفایل من")
async def kb_my_profile(message: Message):
    """دکمه پروفایل من"""
    db = SessionLocal()
    try:
        user = get_user_by_telegram_id(db, message.from_user.id)
        if not user:
            return

        lang = user.language or "fa"
        bio = f"{user.bio}\n\n" if user.bio else ""
        text = get_text(lang, "my_profile").format(
            username=user.username or "unknown",
            gender="مرد" if user.gender == "male" else "زن",
            age=user.age or "—",
            height=user.height or "—",
            weight=user.weight or "—",
            city=user.city or "—",
            bio=bio
        )

        await message.answer(text, reply_markup=get_back_keyboard())

    except Exception as e:
        logger.error(f"Error in kb_my_profile: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


@main_router.message(F.text == "📞 تماس")
async def kb_contact(message: Message):
    """دکمه تماس - راهنمای تماس از طریق آگهی"""
    await message.answer(
        "📞 اطلاعات تماس\n\n"
        "برای تماس با آگهی‌دهنده، از طریق بخش «آگهی‌ها» آگهی مورد نظر رو انتخاب کن "
        "و دکمه «تماس» یا «پیام» رو بزن.\n\n"
        "هر آگهی دکمه تماس داره.",
        reply_markup=get_main_keyboard()
    )


@main_router.message(F.text == "⚙️ تنظیمات")
async def kb_settings(message: Message):
    """دکمه تنظیمات"""
    await message.answer(get_text("fa", "settings"), reply_markup=get_settings_keyboard())


@main_router.message(F.text == "💎 حمایت از پلتفرم")
async def kb_support(message: Message):
    """دکمه حمایت از پلتفرم"""
    await message.answer(
        get_text("fa", "support"),
        reply_markup=get_stars_keyboard(BOT_USERNAME),
        link_preview_options=LinkPreviewOptions(is_disabled=True)
    )


@main_router.message(F.text == "📖 قوانین")
async def kb_rules(message: Message):
    """دکمه قوانین"""
    await message.answer(get_text("fa", "settings_rules"))


@main_router.message(F.text == "↩️ بازگشت")
async def kb_back(message: Message, state: FSMContext):
    """دکمه بازگشت"""
    await state.clear()
    await message.answer("🏠 منوی اصلی", reply_markup=get_main_keyboard())


# ============ ثبت‌نام ============

@main_router.message(RegistrationState.waiting_gender)
async def reg_gender(message: Message, state: FSMContext):
    """انتخاب جنسیت"""
    db = SessionLocal()
    try:
        text = message.text.strip().lower()
        gender = None

        if text in ["مرد", "male", "boy", "👦"]:
            gender = "male"
        elif text in ["زن", "female", "girl", "👧"]:
            gender = "female"
        else:
            await message.answer(get_text("fa", "reg_gender"))
            return

        await state.update_data(gender=gender)
        await state.set_state(RegistrationState.waiting_age)

        await message.answer(get_text("fa", "reg_age"))

    except Exception as e:
        logger.error(f"Error in reg_gender: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


@main_router.message(RegistrationState.waiting_age)
async def reg_age(message: Message, state: FSMContext):
    """دریافت سن"""
    try:
        text = message.text.strip()

        if not text.isdigit():
            await message.answer(get_text("fa", "reg_age_invalid"))
            return

        age = int(text)
        if age < 18 or age > 60:
            await message.answer("❌ سن باید بین 18 تا 60 باشه.")
            return

        await state.update_data(age=age)
        await state.set_state(RegistrationState.waiting_height)

        await message.answer(get_text("fa", "reg_height"))

    except Exception as e:
        logger.error(f"Error in reg_age: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(RegistrationState.waiting_height)
async def reg_height(message: Message, state: FSMContext):
    """دریافت قد"""
    try:
        text = message.text.strip()

        if not text.isdigit():
            await message.answer(get_text("fa", "reg_height_invalid"))
            return

        height = int(text)
        if height < 140 or height > 220:
            await message.answer("❌ قد باید بین 140 تا 220 باشه.")
            return

        await state.update_data(height=height)
        await state.set_state(RegistrationState.waiting_weight)

        await message.answer(get_text("fa", "reg_weight"))

    except Exception as e:
        logger.error(f"Error in reg_height: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(RegistrationState.waiting_weight)
async def reg_weight(message: Message, state: FSMContext):
    """دریافت وزن"""
    try:
        text = message.text.strip()

        if not text.isdigit():
            weight = None
        else:
            weight = int(text)

        await state.update_data(weight=weight)
        await state.set_state(RegistrationState.waiting_city)

        await message.answer(get_text("fa", "reg_city"))

    except Exception as e:
        logger.error(f"Error in reg_weight: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(RegistrationState.waiting_city)
async def reg_city(message: Message, state: FSMContext):
    """دریافت شهر - انتخاب از استان‌های ایران"""
    city = message.text[:200]
    await state.update_data(city=city)
    await state.set_state(RegistrationState.waiting_location)

    await message.answer("📍 لوکشن خود را بفرستید (مکانی)**:\n\nمیتونید لوکشن لایو بفرستید یا آدرس بنویسید.")


@main_router.message(RegistrationState.waiting_location)
async def reg_location(message: Message, state: FSMContext):
    """دریافت لوکشن کاربر"""
    try:
        location = None
        if message.location:
            location = f"{message.location.latitude},{message.location.longitude}"
        elif message.text:
            location = message.text[:300]

        await state.update_data(location=location)
        await state.set_state(RegistrationState.waiting_bio)

        await message.answer(get_text("fa", "reg_bio"))

    except Exception as e:
        logger.error(f"Error in reg_location: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(RegistrationState.waiting_bio)
async def reg_bio(message: Message, state: FSMContext):
    """دریافت بایوگرافی"""
    try:
        bio = message.text[:200]

        await state.update_data(bio=bio)
        await state.set_state(RegistrationState.waiting_phone)

        await message.answer(get_text("fa", "reg_phone"))

    except Exception as e:
        logger.error(f"Error in reg_bio: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(RegistrationState.waiting_phone)
async def reg_phone(message: Message, state: FSMContext):
    """دریافت شماره تماس - تکمیل ثبت‌نام"""
    db = SessionLocal()
    try:
        phone = message.text[:30]

        # ذخیره همه اطلاعات
        data = await state.get_data()
        update_user_profile(
            db, message.from_user.id,
            gender=data.get("gender"),
            age=data.get("age"),
            height=data.get("height"),
            weight=data.get("weight"),
            city=data.get("city"),
            location=data.get("location"),
            bio=data.get("bio"),
            phone=phone,
            is_registered=True
        )

        await state.clear()

        await message.answer(
            get_text("fa", "reg_complete"),
            reply_markup=get_main_keyboard()
        )

    except Exception as e:
        logger.error(f"Error in reg_phone: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


# ============ ثبت آگهی ============

@main_router.message(AdCreationState.waiting_title)
async def ad_creation_title(message: Message, state: FSMContext):
    """عنوان آگهی"""
    try:
        title = message.text[:200]

        await state.update_data(title=title)
        await state.set_state(AdCreationState.waiting_service_types)

        # نمایش لیست خدمات
        db = SessionLocal()
        try:
            services = get_service_types(db)
            if services:
                await message.answer(
                    get_text("fa", "new_ad_services"),
                    reply_markup=get_service_types_keyboard(services)
                )
            else:
                await state.set_state(AdCreationState.waiting_price)
                await message.answer(get_text("fa", "new_ad_price"))
        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error in ad_creation_title: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.callback_query(F.data.startswith("service:"))
async def cb_service_type(callback: CallbackQuery, state: FSMContext):
    """انتخاب نوع خدمات"""
    db = SessionLocal()
    try:
        service_id = int(callback.data.split(":")[1])
        service = get_service_type_by_id(db, service_id)

        if not service:
            await callback.answer("❌ نوع خدمات پیدا نشد!", show_alert=True)
            return

        data = await state.get_data()
        selected = data.get("selected_services", [])
        if service_id not in selected:
            selected.append(service_id)
        await state.update_data(selected_services=selected)

        services = get_service_types(db)
        await callback.message.edit_reply_markup(
            reply_markup=get_service_types_keyboard(services, selected=selected)
        )
        await callback.answer(f"✅ {service.name_fa} انتخاب شد")

    except Exception as e:
        logger.error(f"Error in service_type: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data == "confirm_services")
async def cb_confirm_services(callback: CallbackQuery, state: FSMContext):
    """تایید نوع خدمات و ادامه ثبت آگهی"""
    data = await state.get_data()
    services = data.get("selected_services", [])
    await state.update_data(services=services)
    await state.set_state(AdCreationState.waiting_price)
    await callback.message.edit_text(get_text("fa", "new_ad_price"))
    await callback.answer()


@main_router.message(AdCreationState.waiting_price)
async def ad_creation_price(message: Message, state: FSMContext):
    """قیمت آگهی"""
    try:
        text = message.text.strip()

        if not text.isdigit() or int(text) <= 0:
            await message.answer(get_text("fa", "new_ad_price_invalid"))
            return

        await state.update_data(price=int(text))
        await state.set_state(AdCreationState.waiting_min_hours)

        await message.answer(get_text("fa", "new_ad_min_hours"))

    except Exception as e:
        logger.error(f"Error in ad_creation_price: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(AdCreationState.waiting_min_hours)
async def ad_creation_min_hours(message: Message, state: FSMContext):
    """حداقل ساعت"""
    try:
        text = message.text.strip()

        if not text.isdigit() or int(text) < 1:
            await message.answer("❌ حداقل ساعت باید حداقل 1 باشه.")
            return

        await state.update_data(min_hours=int(text))
        await state.set_state(AdCreationState.waiting_meeting_place)

        await message.answer(get_text("fa", "new_ad_meeting"))

    except Exception as e:
        logger.error(f"Error in ad_creation_min_hours: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(AdCreationState.waiting_meeting_place)
async def ad_creation_meeting(message: Message, state: FSMContext):
    """محل قرار"""
    try:
        meeting_place = message.text[:300]

        await state.update_data(meeting_place=meeting_place)
        await state.set_state(AdCreationState.waiting_description)

        await message.answer(get_text("fa", "new_ad_desc"))

    except Exception as e:
        logger.error(f"Error in ad_creation_meeting: {e}")
        await message.answer(get_text("fa", "error"))


@main_router.message(AdCreationState.waiting_description)
async def ad_creation_description(message: Message, state: FSMContext):
    """توضیحات آگهی - تکمیل ثبت آگهی"""
    db = SessionLocal()
    try:
        description = message.text[:500]

        # دریافت اطلاعات از state
        data = await state.get_data()

        # دریافت شهر از پروفایل کاربر
        user = get_user_by_telegram_id(db, message.from_user.id)
        city = user.city if user else data.get("city")

        # ایجاد آگهی
        create_ad(
            db, message.from_user.id,
            title=data.get("title"),
            description=description,
            price_per_hour=data.get("price"),
            min_hours=data.get("min_hours"),
            meeting_place=data.get("meeting_place"),
            city=city,
            service_types=json.dumps(data.get("services", []), ensure_ascii=False),
        )

        await state.clear()

        await message.answer(
            get_text("fa", "ad_created"),
            reply_markup=get_main_keyboard()
        )

    except Exception as e:
        logger.error(f"Error in ad_creation_description: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


# ============ Callback Query‌ها ============

@main_router.callback_query(F.data == "back")
async def cb_back(callback: CallbackQuery, state: FSMContext):
    """دکمه بازگشت"""
    await state.clear()
    try:
        await callback.message.edit_text("🏠 منوی اصلی", reply_markup=get_main_keyboard())
    except Exception:
        await callback.message.answer("🏠 منوی اصلی", reply_markup=get_main_keyboard())
    await callback.answer()


@main_router.callback_query(F.data.startswith("city:"))
async def cb_select_city(callback: CallbackQuery, state: FSMContext):
    """انتخاب شهر از کیبورد"""
    city = callback.data.split(":", 1)[1]
    await state.update_data(selected_city=city)
    await callback.answer(f"شهر {city} انتخاب شد")


@main_router.callback_query(F.data.startswith("citypage:"))
async def cb_city_page(callback: CallbackQuery, state: FSMContext):
    """تغییر صفحه شهر"""
    page = int(callback.data.split(":")[1])
    data = await state.get_data()
    selected = data.get("selected_city")
    try:
        await callback.message.edit_reply_markup(
            reply_markup=get_city_keyboard(selected=selected, page=page)
        )
    except Exception:
        pass
    await callback.answer()


@main_router.callback_query(F.data == "city_confirm")
async def cb_city_confirm(callback: CallbackQuery, state: FSMContext):
    """تایید شهر انتخاب شده"""
    data = await state.get_data()
    selected_city = data.get("selected_city")
    current_state = await state.get_state()

    if not selected_city:
        await callback.answer("❌ شهر انتخاب نشده!", show_alert=True)
        return

    if current_state == RegistrationState.waiting_city:
        await state.update_data(city=selected_city)
        await state.set_state(RegistrationState.waiting_location)
        await callback.message.edit_text("📍 لوکشن خود را بفرستید (مکانی):\n\nمیتونید لوکشن لایو بفرستید یا آدرس بنویسید.")
    elif current_state == ProfileState.waiting_city:
        db = SessionLocal()
        try:
            update_user_profile(db, callback.from_user.id, city=selected_city)
            await callback.message.edit_text(f"✅ شهر به {selected_city} تغییر یافت.")
        finally:
            db.close()
        await state.clear()

    await callback.answer("✅ تایید شد!")


@main_router.callback_query(F.data.startswith("sort:"))
async def cb_sort_ads(callback: CallbackQuery):
    """مرتب‌سازی و نمایش آگهی‌ها"""
    sort_by = callback.data.split(":")[1]
    db = SessionLocal()
    try:
        ads = get_ads(db, sort_by=sort_by, limit=10)
        if not ads:
            await callback.answer(get_text("fa", "no_ads_shown"), show_alert=True)
            return

        sort_labels = {
            "newest": "🆕 جدیدترین",
            "cheapest": "💰 ارزان‌ترین",
            "most_expensive": "💎 گران‌ترین",
            "city": "📍 بر اساس شهر",
        }

        await callback.message.edit_text(
            f"📋 آگهی‌ها ({sort_labels.get(sort_by, sort_by)}):\n\n"
            "هر آگهی را می‌توانید با دکمه‌های زیر تماس بگیرید یا پیام بفرستید."
        )

        for ad in ads:
            await _send_ad_card(callback.message, ad, db, user_id=callback.from_user.id)

        await callback.answer()

    except Exception as e:
        logger.error(f"Error in sort_ads: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data == "settings_city")
async def cb_settings_city(callback: CallbackQuery, state: FSMContext):
    """تنظیمات - انتخاب شهر/استان"""
    await state.set_state(ProfileState.waiting_city)
    await callback.message.edit_text(
        "📍 شهر/استان خود را انتخاب کنید:",
        reply_markup=get_city_keyboard()
    )
    await callback.answer()


@main_router.callback_query(F.data.startswith("contact:"))
async def cb_contact(callback: CallbackQuery):
    """دریافت اطلاعات تماس"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        ad = get_ad_by_id(db, ad_id)

        if not ad:
            await callback.answer("❌ آگهی پیدا نشد!", show_alert=True)
            return

        # ثبت بازدید
        record_ad_view(db, ad_id, callback.from_user.id)

        # ثبت تماس
        record_contact(db, ad_id, callback.from_user.id)

        # دریافت اطلاعات آگهی‌دهنده
        owner = get_user_by_telegram_id(db, ad.owner_id)

        if not owner:
            await callback.answer("❌ اطلاعات آگهی‌دهنده پیدا نشد!", show_alert=True)
            return

        contact_info = {
            "name": f"{owner.first_name or ''} {owner.last_name or ''}".strip() or "کاربر",
            "city": owner.city or "—",
            "phone": owner.phone,
            "username": owner.username,
        }

        await callback.message.edit_text(
            get_text("fa", "contact_info").format(**contact_info),
            reply_markup=get_contact_keyboard(contact_info)
        )
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in contact: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data.startswith("message:"))
async def cb_message(callback: CallbackQuery, state: FSMContext):
    """شروع چت مستقیم به مالک آگهی"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        ad = get_ad_by_id(db, ad_id)

        if not ad:
            await callback.answer("❌ آگهی پیدا نشد!", show_alert=True)
            return

        # ثبت بازدید
        record_ad_view(db, ad_id, callback.from_user.id)

        # اگر فرستنده مالک آگهی است
        if ad.owner_id == callback.from_user.id:
            await callback.answer("❌ نمی‌تونی به خودت پیام بدی!", show_alert=True)
            return

        await state.set_state(MessagingState.waiting_message)
        await state.update_data(ad_id=ad_id, to_user_id=ad.owner_id)

        await callback.message.edit_text("💬 پیام خود رو بنویس (برای خروج /exit):")
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in message: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data.startswith("report:"))
async def cb_report(callback: CallbackQuery, state: FSMContext):
    """گزارش تخلف"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        ad = get_ad_by_id(db, ad_id)

        if not ad:
            await callback.answer("❌ آگهی پیدا نشد!", show_alert=True)
            return

        await state.set_state(MessagingState.waiting_message)
        await state.update_data(report_ad_id=ad_id, reported_user_id=ad.owner_id)

        await callback.message.edit_text(get_text("fa", "report_title"))
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in report: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data.startswith("edit_ad:"))
async def cb_edit_ad(callback: CallbackQuery):
    """ویرایش آگهی - نمایش منو"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        ad = get_ad_by_id(db, ad_id)

        if not ad or ad.owner_id != callback.from_user.id:
            await callback.answer("❌ دسترسی نداری!", show_alert=True)
            return

        edit_menu = (
            "✏️ ویرایش آگهی\n\n"
            "کدوم قسمت رو می‌خوای تغییر بدی؟\n\n"
            "1️⃣ عنوان\n"
            "2️⃣ توضیحات\n"
            "3️⃣ قیمت\n"
            "4️⃣ حداقل ساعت\n"
            "5️⃣ محل قرار"
        )

        await callback.message.edit_text(edit_menu, reply_markup=get_back_keyboard())
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in edit_ad: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data.startswith("deactivate_ad:"))
async def cb_deactivate_ad(callback: CallbackQuery):
    """غیرفعال کردن آگهی"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        ad = deactivate_ad(db, ad_id, callback.from_user.id)

        if ad:
            await callback.message.edit_text("❌ آگهی غیرفعال شد.")
            await callback.answer("✅ غیرفعال شد!", show_alert=True)
        else:
            await callback.answer("❌ آگهی پیدا نشد!", show_alert=True)

    except Exception as e:
        logger.error(f"Error in deactivate_ad: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data.startswith("delete_ad:"))
async def cb_delete_ad(callback: CallbackQuery):
    """حذف آگهی"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        deleted = delete_ad(db, ad_id, callback.from_user.id)

        if deleted:
            await callback.message.edit_text("🗑️ آگهی حذف شد.")
            await callback.answer("✅ حذف شد!", show_alert=True)
        else:
            await callback.answer("❌ آگهی پیدا نشد!", show_alert=True)

    except Exception as e:
        logger.error(f"Error in delete_ad: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


# ===== مشاهده آگهی‌های من =====
@main_router.callback_query(F.data.startswith("view_my_ad:"))
async def cb_view_my_ad(callback: CallbackQuery):
    """مشاهده آگهی من"""
    db = SessionLocal()
    try:
        ad_id = int(callback.data.split(":")[1])
        ad = get_ad_by_id(db, ad_id)

        if not ad or ad.owner_id != callback.from_user.id:
            await callback.answer("❌ دسترسی نداری!", show_alert=True)
            return

        # ثبت بازدید
        record_ad_view(db, ad_id, callback.from_user.id)

        await _send_ad_card(callback.message, ad, db, show_options=True, user_id=callback.from_user.id)
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in view_my_ad: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


# ===== ادمین =====

@main_router.callback_query(F.data == "admin_users")
async def cb_admin_users(callback: CallbackQuery):
    """ادمین - لیست کاربران"""
    if callback.from_user.id not in ADMIN_IDS:
        return await callback.answer(get_text("fa", "unauthorized"), show_alert=True)

    db = SessionLocal()
    try:
        users = get_all_users(db, limit=20)
        text = "👥 کاربران ثبت‌نام کرده:\n\n"

        for user in users:
            text += f"#{user.telegram_id} {user.first_name or ''} {user.last_name or ''}\n"
            text += f"   📍 {user.city or '—'} | 📸 {user.photo_id or '—'}\n\n"

        await callback.message.edit_text(text, parse_mode=None)
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in admin_users: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data == "admin_ads")
async def cb_admin_ads(callback: CallbackQuery):
    """ادمین - لیست آگهی‌ها"""
    if callback.from_user.id not in ADMIN_IDS:
        return await callback.answer(get_text("fa", "unauthorized"), show_alert=True)

    db = SessionLocal()
    try:
        ads = get_all_ads(db, limit=20)
        text = "📋 آگهی‌ها:\n\n"

        for ad in ads:
            status = "✅ فعال" if ad.is_active else "❌ غیرفعال"
            text += f"#{ad.id} - {status}\n"
            text += f"   💰 {format_price(ad.price_per_hour or 0)} تومان/ساعت\n"
            text += f"   📍 {ad.city or '—'} | 👁 {ad.views_count}\n\n"

        await callback.message.edit_text(text, parse_mode=None)
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in admin_ads: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data == "admin_reports")
async def cb_admin_reports(callback: CallbackQuery):
    """ادمین - لیست گزارشات"""
    if callback.from_user.id not in ADMIN_IDS:
        return await callback.answer(get_text("fa", "unauthorized"), show_alert=True)

    db = SessionLocal()
    try:
        stats = get_user_report_stats(db)
        text = f"🚩 آمار گزارشات:\n\n"
        text += f"کل: {stats['total_reports']}\n"
        text += f"حل نشده: {stats['unresolved']}\n"
        text += f"حل شده: {stats['resolved']}\n\n"

        reports = get_unresolved_reports(db, limit=10)
        if reports:
            text += "📋 گزارشات حل نشده:\n\n"
            for r in reports:
                text += f"#{r.id} - {r.reason}\n"
                text += f"   گزارش‌دهنده: {r.reporter_id}\n"
                text += f"   آگهی: {r.ad_id}\n\n"

        await callback.message.edit_text(text, parse_mode=None)
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in admin_reports: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


@main_router.callback_query(F.data == "admin_stats")
async def cb_admin_stats(callback: CallbackQuery):
    """ادمین - آمار کلی"""
    if callback.from_user.id not in ADMIN_IDS:
        return await callback.answer(get_text("fa", "unauthorized"), show_alert=True)

    db = SessionLocal()
    try:
        users_count = db.query(func.count(User.id)).scalar() or 0
        ads_count = db.query(func.count(Ad.id)).scalar() or 0
        active_ads = db.query(func.count(Ad.id)).filter(Ad.is_active == True).scalar() or 0

        report_stats = get_user_report_stats(db)
        price_stats = get_price_stats(db)

        text = get_text("fa", "admin_stats").format(
            users=users_count,
            ads=ads_count,
            active_ads=active_ads,
            reports=report_stats['unresolved'],
            avg_price=format_price(price_stats['avg'])
        )

        await callback.message.edit_text(text, parse_mode=None)
        await callback.answer()

    except Exception as e:
        logger.error(f"Error in admin_stats: {e}")
        await callback.answer("❌ خطا!", show_alert=True)
    finally:
        db.close()


# ===== تنظیمات =====

@main_router.callback_query(F.data == "settings_phone")
async def cb_settings_phone(callback: CallbackQuery, state: FSMContext):
    """تنظیمات - شماره تماس"""
    await state.set_state(ProfileState.waiting_phone)
    await callback.message.edit_text(get_text("fa", "reg_phone"))
    await callback.answer()


@main_router.callback_query(F.data == "settings_photo")
async def cb_settings_photo(callback: CallbackQuery, state: FSMContext):
    """تنظیمات - عکس پروفایل"""
    await state.set_state(ProfileState.waiting_photo)
    await callback.message.edit_text("📸 برای تغییر عکس پروفایل، یه عکس بفرست.")
    await callback.answer()


@main_router.callback_query(F.data == "settings_language")
async def cb_settings_language(callback: CallbackQuery):
    """تنظیمات - زبان"""
    await callback.message.edit_text(
        "🌐 زبان رو انتخاب کنید:",
        reply_markup=get_language_keyboard()
    )
    await callback.answer()


@main_router.callback_query(F.data == "settings_rules")
async def cb_settings_rules(callback: CallbackQuery):
    """تنظیمات - قوانین"""
    await callback.message.edit_text(get_text("fa", "settings_rules"))
    await callback.answer()


@main_router.callback_query(F.data == "support")
async def cb_support(callback: CallbackQuery):
    """حمایت از پلتفرم"""
    await callback.message.edit_text(
        get_text("fa", "support"),
        reply_markup=get_stars_keyboard(BOT_USERNAME),
        link_preview_options=LinkPreviewOptions(is_disabled=True)
    )
    await callback.answer()


@main_router.callback_query(F.data.startswith("lang:"))
async def cb_set_language(callback: CallbackQuery, state: FSMContext):
    """تنظیم زبان کاربر"""
    lang = callback.data.split(":")[1]
    db = SessionLocal()
    try:
        update_user_profile(db, callback.from_user.id, language=lang)
        await callback.answer(f"✅ زبان تغییر کرد: {lang}", show_alert=True)
        await callback.message.edit_text(
            get_text(lang, "settings"),
            reply_markup=get_settings_keyboard()
        )
    finally:
        db.close()
    await state.clear()


# ============ Message Handler برای چت و گزارش ============

@main_router.message(MessagingState.waiting_message)
async def chat_handler(message: Message, state: FSMContext):
    """هندلر چت / گزارش"""
    if message.text == "/exit":
        await state.clear()
        await message.answer("👋 از چت خارج شدید.", reply_markup=get_main_keyboard())
        return

    data = await state.get_data()

    # بررسی گزارش تخلف
    report_ad_id = data.get("report_ad_id")
    reported_user_id = data.get("reported_user_id")

    if report_ad_id:
        db = SessionLocal()
        try:
            report = Report(
                reporter_id=message.from_user.id,
                reported_user_id=reported_user_id,
                ad_id=report_ad_id,
                reason=message.text[:500]
            )
            db.add(report)
            db.commit()
            await message.answer(get_text("fa", "report_sent"))
            await state.clear()
        finally:
            db.close()
        return

    # چت معمولی
    to_user_id = data.get("to_user_id")
    ad_id = data.get("ad_id")

    if not to_user_id:
        return

    db = SessionLocal()
    try:
        send_message(
            db, message.from_user.id, to_user_id,
            text=message.text, ad_id=ad_id
        )
        await message.answer("📨 پیام ارسال شد!", reply_markup=get_main_keyboard())
        await state.clear()
    finally:
        db.close()


# ============ هندلر عکس پروفایل ============

@main_router.message(ProfileState.waiting_photo)
async def profile_photo_handler(message: Message, state: FSMContext):
    """ذخیره عکس پروفایل"""
    if not message.photo:
        await message.answer("❌ لطفاً یک عکس بفرستید.")
        return

    db = SessionLocal()
    try:
        photo = message.photo[-1]
        update_user_profile(db, message.from_user.id, photo_id=photo.file_id)
        await message.answer("✅ عکس پروفایل ذخیره شد.", reply_markup=get_main_keyboard())
    except Exception as e:
        logger.error(f"Error saving photo: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()
    await state.clear()


# ============ Helper Functions ============

async def _send_ad_card(message: Message, ad, db, show_options: bool = False, user_id: int = None):
    """ارسال کارت آگهی - یک آیتم با دکمه‌های زیر"""
    viewer_id = user_id or (message.from_user.id if message.from_user else None)
    owner = get_user_by_telegram_id(db, ad.owner_id)
    owner_name = f"{owner.first_name or ''} {owner.last_name or ''}".strip() or "کاربر"

    card = (
        f"📋 {ad.title or 'آگهی بدون عنوان'}\n\n"
        f"👤 {owner_name}\n"
        f"💰 {format_price(ad.price_per_hour or 0)} تومان/ساعت\n"
        f"⏱ حداقل: {ad.min_hours or 1} ساعت\n"
        f"📍 {ad.city or '—'}\n"
        f"🏢 {ad.meeting_place or '—'}\n\n"
        f"{ad.description or ''}"
    )

    if show_options and viewer_id and ad.owner_id == viewer_id:
        await message.answer(card, reply_markup=get_ad_view_keyboard(ad.id, BOT_USERNAME))
    else:
        await message.answer(card, reply_markup=get_ad_keyboard(ad.id, BOT_USERNAME))

    # ثبت بازدید
    try:
        if viewer_id:
            record_ad_view(db, ad.id, viewer_id)
    except Exception:
        pass


# ============ دستورات ادمین ============

@main_router.message(Command("admin"))
async def cmd_admin(message: Message):
    """دستور ادمین"""
    if message.from_user.id not in ADMIN_IDS:
        return await message.answer(get_text("fa", "unauthorized"))

    await message.answer(get_text("fa", "admin_welcome"), reply_markup=get_admin_keyboard())


@main_router.message(Command("stats"))
async def cmd_stats(message: Message):
    """دستور آمار کاربران (فقط ادمین)"""
    if message.from_user.id not in ADMIN_IDS:
        return await message.answer(get_text("fa", "unauthorized"))

    db = SessionLocal()
    try:
        users_count = db.query(func.count(User.id)).scalar() or 0
        ads_count = db.query(func.count(Ad.id)).scalar() or 0
        active_ads = db.query(func.count(Ad.id)).filter(Ad.is_active == True).scalar() or 0
        registered_users = db.query(func.count(User.id)).filter(User.is_registered == True).scalar() or 0
        report_stats = get_user_report_stats(db)
        price_stats = get_price_stats(db)

        text = (
            f"📊 آمار کاربران و پلتفرم:\n\n"
            f"👥 کل کاربران: {users_count}\n"
            f"✅ ثبت‌نام‌شده: {registered_users}\n"
            f"📋 کل آگهی‌ها: {ads_count}\n"
            f"✅ آگهی فعال: {active_ads}\n"
            f"🚩 گزارشات حل نشده: {report_stats['unresolved']}\n"
            f"💰 میانگین قیمت: {format_price(price_stats['avg'])} تومان/ساعت"
        )

        await message.answer(text)

    except Exception as e:
        logger.error(f"Error in stats: {e}")
        await message.answer(get_text("fa", "error"))
    finally:
        db.close()


@main_router.message(Command("broadcast"))
async def cmd_broadcast(message: Message):
    """پیام انبوه (ادمین)"""
    if message.from_user.id not in ADMIN_IDS:
        return

    if not message.text or len(message.text) < 6:
        return await message.answer("❌ پیامی نوشته نشده!")

    broadcast_text = message.text[9:]  # حذف /broadcast
    await message.answer(f"📢 در حال ارسال به همه کاربران...")


@main_router.message(Command("ban"))
async def cmd_ban(message: Message):
    """مسدود کردن (ادمین)"""
    if message.from_user.id not in ADMIN_IDS:
        return

    parts = message.text.split()
    if len(parts) < 2:
        return await message.answer("❌ آیدی رو مشخص کن")

    user_id = int(parts[1])
    db = SessionLocal()
    try:
        user = get_user_by_telegram_id(db, user_id)
        if user:
            user.is_banned = True
            db.commit()
            await message.answer(f"🚫 @{user.username or user_id} مسدود شد.")
    finally:
        db.close()


@main_router.message(Command("unban"))
async def cmd_unban(message: Message):
    """رفع مسدودی (ادمین)"""
    if message.from_user.id not in ADMIN_IDS:
        return

    parts = message.text.split()
    if len(parts) < 2:
        return await message.answer("❌ آیدی رو مشخص کن")

    user_id = int(parts[1])
    db = SessionLocal()
    try:
        user = get_user_by_telegram_id(db, user_id)
        if user:
            user.is_banned = False
            db.commit()
            await message.answer(f"✅ @{user.username or user_id} آزاد شد.")
    finally:
        db.close()
