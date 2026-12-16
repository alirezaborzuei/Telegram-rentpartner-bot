"""
پلتفرم رایگان اجاره همسفر/همراه
تنظیمات و راه‌اندازی بات
"""
import os
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.enums import ParseMode

from .handlers import main_router
from .utils.middlewares import DatabaseMiddleware, AntiSpamMiddleware
from .models import init_db, init_service_types

# ===== تنظیمات =====
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
BOT_ADMIN_IDS = [int(x) for x in os.getenv("BOT_ADMINS", "123456789").split(",") if x.strip().isdigit()]

if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
    raise ValueError("BOT_TOKEN environment variable is required!")

# لاگینگ
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
logger = logging.getLogger(__name__)

# راه‌اندازی Bot و Dispatcher
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=None))
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# ثبت Middleware‌ها
dp.message.middleware(DatabaseMiddleware())
dp.callback_query.middleware(DatabaseMiddleware())
dp.message.middleware(AntiSpamMiddleware(max_count=10, period=5))

# ثبت روتر
dp.include_router(main_router)


def get_bot() -> Bot:
    """دریافت آبجکت Bot"""
    return bot


def get_dp() -> Dispatcher:
    """دریافت آبجکت Dispatcher"""
    return dp


async def on_startup(bot: Bot):
    """رویداد شروع"""
    from aiogram.types import BotCommand
    admin_id = BOT_ADMIN_IDS[0] if BOT_ADMIN_IDS else None

    # ثبت منوی دستورات بات
    try:
        await bot.set_my_commands([
            BotCommand(command="start", description="شروع ربات"),
            BotCommand(command="help", description="راهنما"),
            BotCommand(command="newad", description="ثبت آگهی جدید"),
            BotCommand(command="myads", description="آگهی‌های من"),
            BotCommand(command="search", description="جستجوی آگهی"),
            BotCommand(command="myprofile", description="پروفایل من"),
            BotCommand(command="settings", description="تنظیمات"),
            BotCommand(command="rules", description="قوانین"),
            BotCommand(command="support", description="حمایت از پلتفرم"),
        ])
    except Exception as e:
        logger.warning(f"Could not set bot commands: {e}")

    logger.info(f"✅ Bot started successfully!")
    logger.info(f"   Bot username: @{(await bot.get_me()).username}")
    if admin_id:
        logger.info(f"   Admin ID: {admin_id}")


async def on_shutdown(bot: Bot):
    """رویداد پایان"""
    logger.info("🛑 Bot shutting down...")
    await bot.session.close()


async def main():
    """تابع اصلی اجرا"""
    # راه‌اندازی دیتابیس
    init_db()
    logger.info("✅ Database initialized")
    
    # ایجاد انواع خدمات پیش‌فرض
    db = None
    try:
        from .models import SessionLocal
        db = SessionLocal()
        init_service_types(db)
        db.close()
        logger.info("✅ Service types initialized")
    except Exception as e:
        logger.warning(f"Could not init service types: {e}")
    
    # ثبت رویدادها
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # اجرای بات (Polling)
    logger.info("🚀 Starting bot...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
