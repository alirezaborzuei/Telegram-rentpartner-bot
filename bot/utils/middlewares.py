"""
پلتفرم رایگان اجاره همسفر/همراه
میان‌افزارها
"""
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from ..database import get_user_by_telegram_id, SessionLocal


class DatabaseMiddleware(BaseMiddleware):
    """میان‌افزار دیتابیس"""
    async def __call__(self, handler, event, data):
        db = SessionLocal()
        try:
            data["db"] = db
            user = None
            if hasattr(event, 'from_user') and event.from_user:
                user = get_user_by_telegram_id(db, event.from_user.id)
                data["user"] = user
            result = await handler(event, data)
            return result
        finally:
            db.close()


class AntiSpamMiddleware(BaseMiddleware):
    """میان‌افزار ضد اسپم"""
    def __init__(self, max_count: int = 5, period: int = 5):
        self.max_count = max_count
        self.period = period
        self.user_messages: dict = {}
    
    async def __call__(self, handler, event, data):
        from datetime import datetime, timedelta
        
        if not hasattr(event, 'from_user') or not event.from_user:
            return await handler(event, data)
        
        user_id = event.from_user.id
        now = datetime.utcnow()
        
        if user_id not in self.user_messages:
            self.user_messages[user_id] = []
        
        # پاک کردن پیام‌های قدیمی
        self.user_messages[user_id] = [
            t for t in self.user_messages[user_id]
            if now - t < timedelta(seconds=self.period)
        ]
        
        if len(self.user_messages[user_id]) >= self.max_count:
            return  # اسپم تشخیص داده شد
        
        self.user_messages[user_id].append(now)
        return await handler(event, data)
