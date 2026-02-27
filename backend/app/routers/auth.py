from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas.user import UserCreate, UserLogin, UserUpdate, UserResponse, Token
from app.services import user_service
from app.middlewares.auth import get_current_user

router = APIRouter(prefix="/api/auth", tags=["认证"])


@router.post("/register", response_model=dict)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    try:
        user = user_service.create_user(db, user_data)
        return {
            "code": 0,
            "message": "注册成功",
            "data": UserResponse.model_validate(user).model_dump()
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/login", response_model=dict)
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    try:
        result = user_service.authenticate_user(db, login_data.username, login_data.password)
        return {
            "code": 0,
            "message": "登录成功",
            "data": {
                "token": result["access_token"],
                "token_type": result["token_type"],
                "user": UserResponse.model_validate(result["user"]).model_dump()
            }
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )


@router.get("/me", response_model=dict)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    return {
        "code": 0,
        "message": "success",
        "data": UserResponse.model_validate(current_user).model_dump()
    }


@router.put("/me", response_model=dict)
def update_current_user(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        user = user_service.update_user(db, current_user, user_data)
        return {
            "code": 0,
            "message": "更新成功",
            "data": UserResponse.model_validate(user).model_dump()
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
