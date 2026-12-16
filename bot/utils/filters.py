"""
پلتفرم رایگان اجاره همسفر/همراه
فیلترهای سفارشی
"""
from aiogram.filters import BaseFilter
from aiogram.types import Message
from ..database import get_user_by_telegram_id


class IsAdminFilter(BaseFilter):
    """فیلتر ادمین"""
    def __init__(self, admin_ids: list):
        self.admin_ids = admin_ids
    
    async def __call__(self, message: Message) -> bool:
        return message.from_user.id in self.admin_ids


class IsRegisteredFilter(BaseFilter):
    """فیلتر ثبت‌نام کرده"""
    async def __call__(self, message: Message) -> bool:
        from ..database import SessionLocal
        db = SessionLocal()
        try:
            user = get_user_by_telegram_id(db, message.from_user.id)
            return user and user.is_registered
        finally:
            db.close()
