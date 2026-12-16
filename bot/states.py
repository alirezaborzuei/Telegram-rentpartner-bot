"""
پلتفرم رایگان اجاره همسفر/همراه
وضعیت‌های FSM
"""
from aiogram.fsm.state import State, StatesGroup


class RegistrationState(StatesGroup):
    """وضعیت ثبت‌نام"""
    waiting_gender = State()
    waiting_age = State()
    waiting_height = State()
    waiting_weight = State()
    waiting_city = State()
    waiting_location = State()
    waiting_bio = State()
    waiting_phone = State()


class AdCreationState(StatesGroup):
    """وضعیت ایجاد آگهی"""
    waiting_title = State()
    waiting_service_types = State()
    waiting_price = State()
    waiting_min_hours = State()
    waiting_meeting_place = State()
    waiting_description = State()
    waiting_photo = State()


class AdEditState(StatesGroup):
    """وضعیت ویرایش آگهی"""
    editing_field = State()


class SearchState(StatesGroup):
    """وضعیت جستجو"""
    waiting_city = State()
    waiting_max_price = State()


class MessagingState(StatesGroup):
    """وضعیت پیام‌رسانی"""
    waiting_message = State()


class ProfileState(StatesGroup):
    """ویرایش پروفایل"""
    waiting_phone = State()
    waiting_bio = State()
    waiting_city = State()
    waiting_photo = State()
    waiting_language = State()
