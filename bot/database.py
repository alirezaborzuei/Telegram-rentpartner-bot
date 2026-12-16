"""
پلتفرم رایگان اجاره همسفر/همراه
عملیات دیتابیس (CRUD)
"""
from datetime import datetime, timedelta
from typing import List, Optional
from sqlalchemy.orm import Session
from .models import (
    User, Ad, ServiceType, AdView, Contact, Message, Report,
    SessionLocal, init_service_types
)


def get_db() -> Session:
    """دریافت اتصال دیتابیس"""
    return SessionLocal()


def get_user_by_telegram_id(db: Session, telegram_id: int) -> Optional[User]:
    """دریافت کاربر با آیدی تلگرام"""
    return db.query(User).filter(User.telegram_id == telegram_id).first()


def create_or_update_user(db: Session, telegram_id: int, username: str = None, first_name: str = None) -> User:
    """ایجاد یا به‌روزرسانی کاربر"""
    user = get_user_by_telegram_id(db, telegram_id)
    if not user:
        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            is_registered=False
        )
        db.add(user)
    else:
        if username:
            user.username = username
        if first_name:
            user.first_name = first_name
        user.is_online = True
        user.last_seen = datetime.utcnow()
    db.commit()
    db.refresh(user)
    return user


def update_user_profile(db: Session, telegram_id: int, **kwargs) -> Optional[User]:
    """به‌روزرسانی پروفایل کاربر"""
    user = get_user_by_telegram_id(db, telegram_id)
    if user:
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        db.commit()
        db.refresh(user)
    return user


def get_ads(
    db: Session,
    city: str = None,
    max_price: float = None,
    service_types: List[int] = None,
    search_text: str = None,
    offset: int = 0,
    limit: int = 20,
    sort_by: str = "newest"  # newest, cheapest, most_expensive
) -> List[Ad]:
    """دریافت لیست آگهی‌ها با فیلتر"""
    query = db.query(Ad).filter(Ad.is_active == True)
    
    if city:
        query = query.filter(Ad.city.ilike(f"%{city}%"))
    if max_price:
        query = query.filter(Ad.price_per_hour <= max_price)
    if service_types:
        # فیلتر بر اساس نوع خدمات
        query = query.filter(Ad.service_types != None)
    if search_text:
        query = query.filter(Ad.description.ilike(f"%{search_text}%"))
    
    # مرتب‌سازی
    if sort_by == "cheapest":
        query = query.order_by(Ad.price_per_hour.asc())
    elif sort_by == "most_expensive":
        query = query.order_by(Ad.price_per_hour.desc())
    else:
        query = query.order_by(Ad.created_at.desc())
    
    ads = query.offset(offset).limit(limit).all()
    return ads


def get_ad_by_id(db: Session, ad_id: int) -> Optional[Ad]:
    """دریافت آگهی با ID"""
    return db.query(Ad).filter(Ad.id == ad_id).first()


def create_ad(db: Session, owner_id: int, **kwargs) -> Ad:
    """ایجاد آگهی جدید"""
    ad = Ad(owner_id=owner_id, **kwargs)
    db.add(ad)
    db.commit()
    db.refresh(ad)
    return ad


def update_ad(db: Session, ad_id: int, owner_id: int, **kwargs) -> Optional[Ad]:
    """به‌روزرسانی آگهی (فقط مالک)"""
    ad = db.query(Ad).filter(Ad.id == ad_id, Ad.owner_id == owner_id).first()
    if ad:
        for key, value in kwargs.items():
            if hasattr(ad, key):
                setattr(ad, key, value)
        db.commit()
        db.refresh(ad)
    return ad


def deactivate_ad(db: Session, ad_id: int, owner_id: int) -> Optional[Ad]:
    """غیرفعال کردن آگهی"""
    ad = db.query(Ad).filter(Ad.id == ad_id, Ad.owner_id == owner_id).first()
    if ad:
        ad.is_active = False
        db.commit()
        db.refresh(ad)
    return ad


def activate_ad(db: Session, ad_id: int, owner_id: int) -> Optional[Ad]:
    """فعال کردن آگهی"""
    ad = db.query(Ad).filter(Ad.id == ad_id, Ad.owner_id == owner_id).first()
    if ad:
        ad.is_active = True
        db.commit()
        db.refresh(ad)
    return ad


def delete_ad(db: Session, ad_id: int, owner_id: int) -> bool:
    """حذف آگهی"""
    ad = db.query(Ad).filter(Ad.id == ad_id, Ad.owner_id == owner_id).first()
    if ad:
        db.delete(ad)
        db.commit()
        return True
    return False


def record_ad_view(db: Session, ad_id: int, viewer_id: int):
    """ثبت بازدید از آگهی"""
    view = AdView(ad_id=ad_id, viewer_id=viewer_id)
    db.add(view)
    
    # افزایش شمارنده بازدید
    ad = get_ad_by_id(db, ad_id)
    if ad:
        ad.views_count += 1
    db.commit()


def get_my_ads(db: Session, owner_id: int) -> List[Ad]:
    """دریافت آگهی‌های کاربر"""
    return db.query(Ad).filter(Ad.owner_id == owner_id)\
        .order_by(Ad.created_at.desc()).all()


def record_contact(db: Session, ad_id: int, user_id: int):
    """ثبت تماس با آگهی‌دهنده"""
    contact = Contact(ad_id=ad_id, user_id=user_id)
    db.add(contact)
    
    ad = get_ad_by_id(db, ad_id)
    if ad:
        ad.contact_count += 1
    db.commit()


def get_recent_messages(db: Session, from_user_id: int, to_user_id: int, limit: int = 50) -> List[Message]:
    """دریافت آخرین پیام‌ها"""
    return db.query(Message).filter(
        ((Message.from_user_id == from_user_id) & (Message.to_user_id == to_user_id)) |
        ((Message.from_user_id == to_user_id) & (Message.to_user_id == from_user_id))
    ).order_by(Message.sent_at.desc()).limit(limit).all()


def send_message(db: Session, from_user_id: int, to_user_id: int, text: str = None, photo_id: str = None, ad_id: int = None) -> Message:
    """ارسال پیام"""
    msg = Message(
        from_user_id=from_user_id,
        to_user_id=to_user_id,
        text=text,
        photo_id=photo_id,
        ad_id=ad_id
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_all_users(db: Session, offset: int = 0, limit: int = 50) -> List[User]:
    """دریافت همه کاربران (ادمین)"""
    return db.query(User).filter(User.is_registered == True)\
        .order_by(User.created_at.desc())\
        .offset(offset).limit(limit).all()


def get_all_ads(db: Session, is_active: bool = None, offset: int = 0, limit: int = 50) -> List[Ad]:
    """دریافت همه آگهی‌ها (ادمین)"""
    query = db.query(Ad)
    if is_active is not None:
        query = query.filter(Ad.is_active == is_active)
    return query.order_by(Ad.created_at.desc()).offset(offset).limit(limit).all()


def get_user_stats(db: Session, telegram_id: int) -> dict:
    """دریافت آمار کاربر"""
    user = get_user_by_telegram_id(db, telegram_id)
    if not user:
        return {}
    
    ads_count = db.query(Ad).filter(Ad.owner_id == telegram_id).count()
    active_ads = db.query(Ad).filter(Ad.owner_id == telegram_id, Ad.is_active == True).count()
    total_views = db.query(AdView).join(Ad).filter(Ad.owner_id == telegram_id).count()
    total_contacts = db.query(Contact).join(Ad).filter(Ad.owner_id == telegram_id).count()
    
    return {
        "ads_count": ads_count,
        "active_ads": active_ads,
        "total_views": total_views,
        "total_contacts": total_contacts,
    }


def get_service_types(db: Session) -> List[ServiceType]:
    """دریافت همه انواع خدمات"""
    return db.query(ServiceType).filter(ServiceType.is_active == True).all()


def get_service_type_by_id(db: Session, service_id: int) -> Optional[ServiceType]:
    """دریافت نوع خدمات با ID"""
    return db.query(ServiceType).filter(ServiceType.id == service_id).first()


def get_user_report_stats(db: Session) -> dict:
    """دریافت آمار گزارشات (ادمین)"""
    total_reports = db.query(Report).count()
    unresolved = db.query(Report).filter(Report.is_resolved == False).count()
    resolved = total_reports - unresolved
    
    return {
        "total_reports": total_reports,
        "unresolved": unresolved,
        "resolved": resolved,
    }


def get_unresolved_reports(db: Session, offset: int = 0, limit: int = 50) -> List[Report]:
    """دریافت گزارشات حل نشده (ادمین)"""
    return db.query(Report).filter(Report.is_resolved == False)\
        .order_by(Report.created_at.desc())\
        .offset(offset).limit(limit).all()


def resolve_report(db: Session, report_id: int):
    """حل کردن گزارش"""
    report = db.query(Report).filter(Report.id == report_id).first()
    if report:
        report.is_resolved = True
        db.commit()
        return True
    return False


def get_recent_ads(db: Session, limit: int = 20) -> List[Ad]:
    """دریافت جدیدترین آگهی‌ها"""
    return db.query(Ad).filter(Ad.is_active == True)\
        .order_by(Ad.created_at.desc())\
        .limit(limit).all()


def get_random_ads(db: Session, limit: int = 10) -> List[Ad]:
    """دریافت آگهی تصادفی"""
    import random
    ads = db.query(Ad).filter(Ad.is_active == True).all()
    if not ads:
        return []
    return random.sample(ads, min(limit, len(ads)))


def get_city_list(db: Session) -> List[str]:
    """دریافت لیست شهرهای موجود در آگهی‌ها"""
    cities = db.query(Ad.city).filter(Ad.city != None, Ad.city != "").distinct().all()
    return [c[0] for c in cities if c[0]]


def get_price_stats(db: Session) -> dict:
    """دریافت آمار قیمت‌ها"""
    from sqlalchemy import func
    stats = db.query(
        func.avg(Ad.price_per_hour),
        func.min(Ad.price_per_hour),
        func.max(Ad.price_per_hour),
        func.count(Ad.price_per_hour)
    ).filter(Ad.price_per_hour != None).first()
    
    return {
        "avg": round(stats[0], 2) if stats[0] else 0,
        "min": stats[1] if stats[1] else 0,
        "max": stats[2] if stats[2] else 0,
        "count": stats[3] if stats[3] else 0,
    }
