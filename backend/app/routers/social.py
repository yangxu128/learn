from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.services import social_service
from app.middlewares.auth import get_current_user

router = APIRouter(tags=["社交"])


@router.post("/api/users/{user_id}/follow", response_model=dict)
def toggle_follow(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = social_service.toggle_follow(db, current_user.id, user_id)
        return {
            "code": 0,
            "message": "关注成功" if result["following"] else "取消关注",
            "data": result
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/api/users/{user_id}/followers", response_model=dict)
def get_followers(
    user_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    users, total = social_service.get_followers(db, user_id, skip, page_size)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": users,
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router.get("/api/users/{user_id}/following", response_model=dict)
def get_following(
    user_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    users, total = social_service.get_following(db, user_id, skip, page_size)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": users,
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router.get("/api/users/{user_id}/posts", response_model=dict)
def get_user_posts(
    user_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    posts, total = social_service.get_user_posts(db, user_id, skip, page_size)
    
    from app.services.post_service import post_to_response
    items = [post_to_response(p) for p in posts]
    
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router.get("/api/notifications", response_model=dict)
def get_notifications(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    result = social_service.get_notifications(db, current_user.id, skip, page_size)
    return {
        "code": 0,
        "message": "success",
        "data": result
    }


@router.put("/api/notifications/{notification_id}/read", response_model=dict)
def mark_notification_read(
    notification_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        social_service.mark_notification_read(db, current_user.id, notification_id)
        return {
            "code": 0,
            "message": "已标记为已读",
            "data": None
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.put("/api/notifications/read-all", response_model=dict)
def mark_all_notifications_read(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    social_service.mark_all_notifications_read(db, current_user.id)
    return {
        "code": 0,
        "message": "已全部标记为已读",
        "data": None
    }


@router.get("/api/notifications/unread-count", response_model=dict)
def get_unread_count(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    count = social_service.get_unread_count(db, current_user.id)
    return {
        "code": 0,
        "message": "success",
        "data": {"unread_count": count}
    }
