from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List
from app.models import Follow, User, Notification
from app.services.post_service import post_to_response


def toggle_follow(db: Session, follower_id: int, following_id: int) -> dict:
    if follower_id == following_id:
        raise ValueError("不能关注自己")
    
    existing_follow = db.query(Follow).filter(
        Follow.follower_id == follower_id,
        Follow.following_id == following_id
    ).first()
    
    following_user = db.query(User).filter(User.id == following_id).first()
    if not following_user:
        raise ValueError("用户不存在")
    
    follower_user = db.query(User).filter(User.id == follower_id).first()
    
    if existing_follow:
        db.delete(existing_follow)
        follower_user.following_count -= 1
        following_user.follower_count -= 1
        db.commit()
        return {"following": False, "follower_count": following_user.follower_count}
    else:
        follow = Follow(
            follower_id=follower_id,
            following_id=following_id
        )
        db.add(follow)
        follower_user.following_count += 1
        following_user.follower_count += 1
        
        create_notification(
            db, following_id, "follow", "有新粉丝",
            f"{follower_user.nickname or follower_user.username} 关注了你",
            follower_id, "user"
        )
        
        db.commit()
        return {"following": True, "follower_count": following_user.follower_count}


def get_followers(db: Session, user_id: int, skip: int = 0, limit: int = 20) -> tuple:
    query = db.query(Follow).filter(Follow.following_id == user_id)
    query = query.order_by(desc(Follow.created_at))
    
    total = query.count()
    follows = query.offset(skip).limit(limit).all()
    
    users = []
    for follow in follows:
        user = follow.follower
        users.append({
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname,
            "avatar": user.avatar,
            "bio": user.bio,
            "follower_count": user.follower_count,
            "following_count": user.following_count,
            "post_count": user.post_count,
            "followed_at": follow.created_at
        })
    
    return users, total


def get_following(db: Session, user_id: int, skip: int = 0, limit: int = 20) -> tuple:
    query = db.query(Follow).filter(Follow.follower_id == user_id)
    query = query.order_by(desc(Follow.created_at))
    
    total = query.count()
    follows = query.offset(skip).limit(limit).all()
    
    users = []
    for follow in follows:
        user = follow.following
        users.append({
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname,
            "avatar": user.avatar,
            "bio": user.bio,
            "follower_count": user.follower_count,
            "following_count": user.following_count,
            "post_count": user.post_count,
            "followed_at": follow.created_at
        })
    
    return users, total


def get_user_posts(db: Session, user_id: int, skip: int = 0, limit: int = 10) -> tuple:
    from app.services.post_service import get_posts
    return get_posts(db, skip, limit, user_id)


def get_notifications(db: Session, user_id: int, skip: int = 0, limit: int = 20) -> dict:
    query = db.query(Notification).filter(Notification.user_id == user_id)
    query = query.order_by(desc(Notification.created_at))
    
    total = query.count()
    unread_count = db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read == 0
    ).count()
    
    notifications = query.offset(skip).limit(limit).all()
    
    return {
        "items": [
            {
                "id": n.id,
                "user_id": n.user_id,
                "type": n.type,
                "title": n.title,
                "content": n.content,
                "related_id": n.related_id,
                "related_type": n.related_type,
                "is_read": n.is_read,
                "created_at": n.created_at
            }
            for n in notifications
        ],
        "total": total,
        "unread_count": unread_count
    }


def mark_notification_read(db: Session, user_id: int, notification_id: int) -> None:
    notification = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.user_id == user_id
    ).first()
    
    if not notification:
        raise ValueError("通知不存在")
    
    notification.is_read = 1
    db.commit()


def mark_all_notifications_read(db: Session, user_id: int) -> None:
    db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read == 0
    ).update({"is_read": 1})
    db.commit()


def get_unread_count(db: Session, user_id: int) -> int:
    return db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read == 0
    ).count()


def create_notification(
    db: Session,
    user_id: int,
    notif_type: str,
    title: str,
    content: str,
    related_id: int = None,
    related_type: str = None
) -> Notification:
    notification = Notification(
        user_id=user_id,
        type=notif_type,
        title=title,
        content=content,
        related_id=related_id,
        related_type=related_type
    )
    db.add(notification)
    return notification
