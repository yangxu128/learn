from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Like, Favorite
from app.schemas.post import PostCreate, PostUpdate, PostResponse, PostListResponse, CommentCreate
from app.services import post_service
from app.middlewares.auth import get_current_user, get_current_user_optional

router = APIRouter(prefix="/api/posts", tags=["图文"])


@router.post("", response_model=dict)
def create_post(
    post_data: PostCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = post_service.create_post(db, current_user.id, post_data)
    return {
        "code": 0,
        "message": "发布成功",
        "data": post_service.post_to_response(post)
    }


@router.get("", response_model=dict)
def get_posts(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    user_id: int = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    skip = (page - 1) * page_size
    posts, total = post_service.get_posts(db, skip, page_size, user_id)
    
    items = []
    for post in posts:
        item = post_service.post_to_response(post)
        if current_user:
            liked = db.query(Like).filter(
                Like.user_id == current_user.id,
                Like.likeable_id == post.id,
                Like.likeable_type == "post"
            ).first()
            favorited = db.query(Favorite).filter(
                Favorite.user_id == current_user.id,
                Favorite.post_id == post.id
            ).first()
            item["is_liked"] = liked is not None
            item["is_favorited"] = favorited is not None
        else:
            item["is_liked"] = False
            item["is_favorited"] = False
        items.append(item)
    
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


@router.get("/{post_id}", response_model=dict)
def get_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    post = post_service.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="图文不存在"
        )
    
    post_service.increment_view_count(db, post)
    
    item = post_service.post_to_response(post)
    if current_user:
        liked = db.query(Like).filter(
            Like.user_id == current_user.id,
            Like.likeable_id == post.id,
            Like.likeable_type == "post"
        ).first()
        favorited = db.query(Favorite).filter(
            Favorite.user_id == current_user.id,
            Favorite.post_id == post.id
        ).first()
        item["is_liked"] = liked is not None
        item["is_favorited"] = favorited is not None
    else:
        item["is_liked"] = False
        item["is_favorited"] = False
    
    return {
        "code": 0,
        "message": "success",
        "data": item
    }


@router.put("/{post_id}", response_model=dict)
def update_post(
    post_id: int,
    post_data: PostUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = post_service.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="图文不存在"
        )
    
    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限修改"
        )
    
    updated_post = post_service.update_post(db, post, post_data)
    return {
        "code": 0,
        "message": "更新成功",
        "data": post_service.post_to_response(updated_post)
    }


@router.delete("/{post_id}", response_model=dict)
def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = post_service.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="图文不存在"
        )
    
    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限删除"
        )
    
    post_service.delete_post(db, post)
    return {
        "code": 0,
        "message": "删除成功",
        "data": None
    }


@router.post("/{post_id}/like", response_model=dict)
def toggle_like(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = post_service.toggle_like(db, current_user.id, post_id)
        return {
            "code": 0,
            "message": "点赞成功" if result["liked"] else "取消点赞",
            "data": result
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/{post_id}/favorite", response_model=dict)
def toggle_favorite(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = post_service.toggle_favorite(db, current_user.id, post_id)
        return {
            "code": 0,
            "message": "收藏成功" if result["favorited"] else "取消收藏",
            "data": result
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/{post_id}/comments", response_model=dict)
def get_comments(
    post_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    comments, total = post_service.get_comments_by_post(db, post_id, skip, page_size)
    
    items = [post_service.comment_to_response(c) for c in comments]
    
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


@router.post("/{post_id}/comments", response_model=dict)
def create_comment(
    post_id: int,
    comment_data: CommentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        comment = post_service.create_comment(db, current_user.id, post_id, comment_data)
        return {
            "code": 0,
            "message": "评论成功",
            "data": post_service.comment_to_response(comment)
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete("/comments/{comment_id}", response_model=dict)
def delete_comment(
    comment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    comment = db.query(post_service.Comment).filter(post_service.Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="评论不存在"
        )
    
    if comment.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限删除"
        )
    
    post_service.delete_comment(db, comment)
    return {
        "code": 0,
        "message": "删除成功",
        "data": None
    }


@router.post("/comments/{comment_id}/like", response_model=dict)
def toggle_comment_like(
    comment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        result = post_service.toggle_comment_like(db, current_user.id, comment_id)
        return {
            "code": 0,
            "message": "点赞成功" if result["liked"] else "取消点赞",
            "data": result
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
