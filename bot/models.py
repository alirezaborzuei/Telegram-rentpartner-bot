"""
پلتفرم رایگان اجاره همسفر/همراه
نمایه‌ها: مدل‌های دیتابیس
"""
from datetime import datetime
from sqlalchemy import (
    Boolean, Column, DateTime, Float, Integer, String, Text,
    create_engine, ForeignKey, func, event
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()


class User(Base):
    """جدول کاربران"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    telegram_id = Column(Integer, unique=True, nullable=False, index=True)
    username = Column(String(50), nullable=True)
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    
    # اطلاعات پروفایل
    gender = Column(String(10), nullable=True)  # male/female
    bio = Column(Text, nullable=True)  # بایوگرافی
    age = Column(Integer, nullable=True)  # سن
    height = Column(Integer, nullable=True)  # قد بر حسب سانتی‌متر
    weight = Column(Integer, nullable=True)  # وزن بر حسب کیلوگرم
    city = Column(String(200), nullable=True)  # شهر
    location = Column(Text, nullable=True)  # آدرس/موقعیت دقیق
    phone = Column(String(30), nullable=True)  # شماره تماس
    language = Column(String(10), default="fa")  # زبان rabat (fa/en)
    photo_id = Column(String(200), nullable=True)  # photo_id تلگرام
    additional_photos = Column(Text, nullable=True)  # JSON list of photo_ids
    
    # وضعیت
    is_registered = Column(Boolean, default=False)
    is_online = Column(Boolean, default=True)
    is_banned = Column(Boolean, default=False)
    last_seen = Column(DateTime, nullable=True)
    
    # زمان‌ها
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # روابط
    ads = relationship("Ad", back_populates="owner")
    contacted_ads = relationship("Contact", back_populates="user")
    reports = relationship("Report", foreign_keys="Report.reporter_id", back_populates="reporter")


class ServiceType(Base):
    """جدول انواع خدمات"""
    __tablename__ = "service_types"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    name_fa = Column(String(100), nullable=True)  # نام فارسی
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)


class Ad(Base):
    """جدول آگهی‌ها/نمایه‌ها"""
    __tablename__ = "ads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    owner_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    
    # اطلاعات آگهی
    title = Column(String(200), nullable=True)  # عنوان آگهی
    description = Column(Text, nullable=True)  # توضیحات
    service_types = Column(Text, nullable=True)  # JSON list of service_type_ids
    
    # قیمت‌گذاری
    price_per_hour = Column(Float, nullable=True)  # قیمت به ازای هر ساعت
    min_hours = Column(Integer, default=1)  # حداقل ساعت
    max_hours = Column(Integer, nullable=True)  # حداکثر ساعت
    
    # موقعیت
    city = Column(String(200), nullable=True)  # شهر
    meeting_place = Column(String(300), nullable=True)  # محل قرار
    photo_id = Column(String(200), nullable=True)  # photo_id عکس آگهی
    
    # وضعیت
    is_active = Column(Boolean, default=True)
    is_featured = Column(Boolean, default=False)  # آگهی ویژه (بدون هزینه)
    
    # آمار
    views_count = Column(Integer, default=0)
    contact_count = Column(Integer, default=0)
    rating = Column(Float, default=5.0)
    
    # زمان‌ها
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # روابط
    owner = relationship("User", foreign_keys=[owner_id], back_populates="ads")
    contacts = relationship("Contact", back_populates="ad")
    ad_views = relationship("AdView", back_populates="ad")


class AdView(Base):
    """بازدید از آگهی"""
    __tablename__ = "ad_views"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ad_id = Column(Integer, ForeignKey("ads.id"), nullable=False)
    viewer_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    viewed_at = Column(DateTime, default=datetime.utcnow)
    
    ad = relationship("Ad", back_populates="ad_views")


class Contact(Base):
    """تماس بین کاربران"""
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ad_id = Column(Integer, ForeignKey("ads.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    contacted_at = Column(DateTime, default=datetime.utcnow)
    is_completed = Column(Boolean, default=False)
    
    ad = relationship("Ad", back_populates="contacts")
    user = relationship("User", foreign_keys=[user_id], back_populates="contacted_ads")


class Message(Base):
    """پیام بین کاربران"""
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    from_user_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    to_user_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    ad_id = Column(Integer, ForeignKey("ads.id"), nullable=True)
    text = Column(Text, nullable=True)
    photo_id = Column(String(200), nullable=True)
    sent_at = Column(DateTime, default=datetime.utcnow)
    is_read = Column(Boolean, default=False)


class Report(Base):
    """گزارش تخلف"""
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    reporter_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    ad_id = Column(Integer, ForeignKey("ads.id"), nullable=True)
    reported_user_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=True)
    reason = Column(String(500), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_resolved = Column(Boolean, default=False)
    
    reporter = relationship("User", foreign_keys=[reporter_id], back_populates="reports")


# ایجاد دیتابیس
DATABASE_URL = "sqlite:///bot_data/bot.db"
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)


@event.listens_for(engine, "connect")
def _sqlite_pragmas(dbapi_connection, connection_record):
    """تنظیمات SQLite - حالت WAL برای سازگاری با درایوهای ویندوزی و سرعت بهتر"""
    cursor = dbapi_connection.cursor()
    try:
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA synchronous=NORMAL")
        cursor.execute("PRAGMA busy_timeout=5000")
    except Exception:
        pass
    finally:
        cursor.close()


def init_db():
    """ایجاد جدول‌های دیتابیس"""
    import os
    os.makedirs("bot_data", exist_ok=True)
    Base.metadata.create_all(bind=engine)


def init_service_types(db):
    """ایجاد انواع خدمات پیش‌فرض"""
    services = [
        ServiceType(
            name="companionship",
            name_fa="همراهی و همسفری",
            description="همراهی در مراسم، خرید، سفر و ..."
        ),
        ServiceType(
            name="no_relationship",
            name_fa="بدون رابطه",
            description="فقط همراهی بدون هیچ رابطه شخصی"
        ),
        ServiceType(
            name="travel",
            name_fa="همسفر",
            description="همسفر برای سفرهای داخلی و خارجی"
        ),
        ServiceType(
            name="event",
            name_fa="شرکت در مراسم",
            description="همراهی در مراسم و دورهمی‌ها"
        ),
        ServiceType(
            name="chat",
            name_fa="چت و صحبت",
            description="چت و صحبت آنلاین"
        ),
        ServiceType(
            name="photo",
            name_fa="عکاسی و مدلینگ",
            description="عکاسی، مدلینگ و ..."
        ),
        ServiceType(
            name="other",
            name_fa="سایر",
            description="خدمات دیگر"
        ),
    ]
    
    for svc in services:
        existing = db.query(ServiceType).filter_by(name=svc.name).first()
        if not existing:
            db.add(svc)
    
    db.commit()


def get_db():
    """دریافت اتصال دیتابیس"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
