from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas.user import UserResponse, UserProfile
from app.services import user_service
from app.middlewares.auth import get_current_user, get_current_user_optional

router = APIRouter(prefix="/api/users", tags=["用户"])


@router.get("", response_model=dict)
def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    keyword: str = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * page_size
    users, total = user_service.get_users(db, skip, page_size, keyword)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": [UserResponse.model_validate(u).model_dump() for u in users],
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router.get("/{user_id}", response_model=dict)
def get_user_profile(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    try:
        current_user_id = current_user.id if current_user else None
        profile = user_service.get_user_profile(db, user_id, current_user_id)
        return {
            "code": 0,
            "message": "success",
            "data": profile
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
