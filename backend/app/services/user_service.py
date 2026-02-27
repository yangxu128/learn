from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models import User, Role
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.utils.auth import verify_password, get_password_hash, create_access_token
from app.config import settings


def get_user_by_username(db: Session, username: str) -> User:
    return db.query(User).filter(User.username == username).first()


def get_user_by_email(db: Session, email: str) -> User:
    return db.query(User).filter(User.email == email).first()


def get_user_by_phone(db: Session, phone: str) -> User:
    return db.query(User).filter(User.phone == phone).first()


def get_user_by_id(db: Session, user_id: int) -> User:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user_data: UserCreate) -> User:
    if get_user_by_username(db, user_data.username):
        raise ValueError("用户名已存在")
    
    if user_data.email and get_user_by_email(db, user_data.email):
        raise ValueError("邮箱已被注册")
    
    if user_data.phone and get_user_by_phone(db, user_data.phone):
        raise ValueError("手机号已被注册")
    
    user = User(
        username=user_data.username,
        email=user_data.email,
        phone=user_data.phone,
        password_hash=get_password_hash(user_data.password),
        nickname=user_data.nickname or user_data.username,
        role_id=3
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, username: str, password: str) -> dict:
    user = db.query(User).filter(
        or_(User.username == username, User.email == username, User.phone == username)
    ).first()
    
    if not user:
        raise ValueError("用户名或密码错误")
    
    if user.status != 1:
        raise ValueError("账户已被禁用")
    
    if user.lock_until and user.lock_until > datetime.utcnow():
        raise ValueError(f"账户已被锁定，请{user.lock_until.strftime('%H:%M')}后再试")
    
    if not verify_password(password, user.password_hash):
        user.login_fail_count += 1
        if user.login_fail_count >= 5:
            user.lock_until = datetime.utcnow() + timedelta(minutes=30)
            user.login_fail_count = 0
            db.commit()
            raise ValueError("登录失败次数过多，账户已锁定30分钟")
        db.commit()
        raise ValueError("用户名或密码错误")
    
    user.login_fail_count = 0
    user.lock_until = None
    db.commit()
    
    access_token = create_access_token(
        data={"user_id": user.id, "username": user.username}
    )
    
    return {"access_token": access_token, "token_type": "bearer", "user": user}


def update_user(db: Session, user: User, user_data: UserUpdate) -> User:
    if user_data.nickname is not None:
        user.nickname = user_data.nickname
    if user_data.avatar is not None:
        user.avatar = user_data.avatar
    if user_data.bio is not None:
        user.bio = user_data.bio
    
    user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(user)
    return user


def get_users(db: Session, skip: int = 0, limit: int = 10, keyword: str = None) -> tuple:
    query = db.query(User)
    
    if keyword:
        query = query.filter(
            or_(
                User.username.contains(keyword),
                User.nickname.contains(keyword),
                User.email.contains(keyword)
            )
        )
    
    total = query.count()
    users = query.offset(skip).limit(limit).all()
    return users, total


def get_user_profile(db: Session, user_id: int, current_user_id: int = None) -> dict:
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("用户不存在")
    
    is_following = False
    if current_user_id:
        from app.models import Follow
        follow = db.query(Follow).filter(
            Follow.follower_id == current_user_id,
            Follow.following_id == user_id
        ).first()
        is_following = follow is not None
    
    return {
        **UserResponse.model_validate(user).model_dump(),
        "is_following": is_following
    }
