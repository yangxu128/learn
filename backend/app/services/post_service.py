from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from app.models import Post, Comment, Like, Favorite, User, Notification
from app.schemas.post import PostCreate, PostUpdate, PostResponse, CommentCreate, CommentResponse


def create_post(db: Session, user_id: int, post_data: PostCreate) -> Post:
    post = Post(
        user_id=user_id,
        title=post_data.title,
        content=post_data.content,
        cover_image=post_data.cover_image,
        summary=post_data.summary or post_data.content[:200],
        status=1
    )
    db.add(post)
    
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        user.post_count += 1
    
    db.commit()
    db.refresh(post)
    return post


def get_post_by_id(db: Session, post_id: int) -> Optional[Post]:
    return db.query(Post).filter(Post.id == post_id, Post.status != 2).first()


def get_posts(db: Session, skip: int = 0, limit: int = 10, user_id: int = None) -> tuple:
    query = db.query(Post).filter(Post.status == 1)
    
    if user_id:
        query = query.filter(Post.user_id == user_id)
    
    query = query.order_by(desc(Post.created_at))
    
    total = query.count()
    posts = query.offset(skip).limit(limit).all()
    return posts, total


def update_post(db: Session, post: Post, post_data: PostUpdate) -> Post:
    if post_data.title is not None:
        post.title = post_data.title
    if post_data.content is not None:
        post.content = post_data.content
        post.summary = post_data.summary or post_data.content[:200]
    if post_data.cover_image is not None:
        post.cover_image = post_data.cover_image
    if post_data.summary is not None:
        post.summary = post_data.summary
    
    post.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(post)
    return post


def delete_post(db: Session, post: Post) -> None:
    post.status = 2
    
    user = db.query(User).filter(User.id == post.user_id).first()
    if user and user.post_count > 0:
        user.post_count -= 1
    
    db.commit()


def increment_view_count(db: Session, post: Post) -> None:
    post.view_count += 1
    db.commit()


def toggle_like(db: Session, user_id: int, post_id: int) -> dict:
    existing_like = db.query(Like).filter(
        Like.user_id == user_id,
        Like.likeable_id == post_id,
        Like.likeable_type == "post"
    ).first()
    
    post = get_post_by_id(db, post_id)
    if not post:
        raise ValueError("图文不存在")
    
    if existing_like:
        db.delete(existing_like)
        post.like_count -= 1
        db.commit()
        return {"liked": False, "like_count": post.like_count}
    else:
        like = Like(
            user_id=user_id,
            likeable_id=post_id,
            likeable_type="post"
        )
        db.add(like)
        post.like_count += 1
        
        if post.user_id != user_id:
            create_notification(
                db, post.user_id, "like", "收到新的点赞",
                f"有人点赞了你的图文《{post.title}》",
                post_id, "post"
            )
        
        db.commit()
        return {"liked": True, "like_count": post.like_count}


def toggle_favorite(db: Session, user_id: int, post_id: int) -> dict:
    existing_favorite = db.query(Favorite).filter(
        Favorite.user_id == user_id,
        Favorite.post_id == post_id
    ).first()
    
    post = get_post_by_id(db, post_id)
    if not post:
        raise ValueError("图文不存在")
    
    if existing_favorite:
        db.delete(existing_favorite)
        post.favorite_count -= 1
        db.commit()
        return {"favorited": False, "favorite_count": post.favorite_count}
    else:
        favorite = Favorite(
            user_id=user_id,
            post_id=post_id
        )
        db.add(favorite)
        post.favorite_count += 1
        db.commit()
        return {"favorited": True, "favorite_count": post.favorite_count}


def create_comment(db: Session, user_id: int, post_id: int, comment_data: CommentCreate) -> Comment:
    post = get_post_by_id(db, post_id)
    if not post:
        raise ValueError("图文不存在")
    
    comment = Comment(
        post_id=post_id,
        user_id=user_id,
        parent_id=comment_data.parent_id,
        content=comment_data.content
    )
    db.add(comment)
    post.comment_count += 1
    
    if post.user_id != user_id:
        create_notification(
            db, post.user_id, "comment", "收到新的评论",
            f"有人评论了你的图文《{post.title}》",
            post_id, "post"
        )
    
    db.commit()
    db.refresh(comment)
    return comment


def get_comments_by_post(db: Session, post_id: int, skip: int = 0, limit: int = 20) -> tuple:
    query = db.query(Comment).filter(Comment.post_id == post_id, Comment.parent_id == None)
    query = query.order_by(desc(Comment.created_at))
    
    total = query.count()
    comments = query.offset(skip).limit(limit).all()
    return comments, total


def delete_comment(db: Session, comment: Comment) -> None:
    post = get_post_by_id(db, comment.post_id)
    if post and post.comment_count > 0:
        post.comment_count -= 1
    db.delete(comment)
    db.commit()


def toggle_comment_like(db: Session, user_id: int, comment_id: int) -> dict:
    existing_like = db.query(Like).filter(
        Like.user_id == user_id,
        Like.likeable_id == comment_id,
        Like.likeable_type == "comment"
    ).first()
    
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise ValueError("评论不存在")
    
    if existing_like:
        db.delete(existing_like)
        comment.like_count -= 1
        db.commit()
        return {"liked": False, "like_count": comment.like_count}
    else:
        like = Like(
            user_id=user_id,
            likeable_id=comment_id,
            likeable_type="comment"
        )
        db.add(like)
        comment.like_count += 1
        db.commit()
        return {"liked": True, "like_count": comment.like_count}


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


def post_to_response(post: Post) -> dict:
    return {
        "id": post.id,
        "user_id": post.user_id,
        "title": post.title,
        "content": post.content,
        "cover_image": post.cover_image,
        "summary": post.summary,
        "status": post.status,
        "view_count": post.view_count,
        "like_count": post.like_count,
        "comment_count": post.comment_count,
        "favorite_count": post.favorite_count,
        "created_at": post.created_at,
        "updated_at": post.updated_at,
        "author": {
            "id": post.author.id,
            "username": post.author.username,
            "nickname": post.author.nickname,
            "avatar": post.author.avatar
        } if post.author else None
    }


def comment_to_response(comment: Comment) -> dict:
    return {
        "id": comment.id,
        "post_id": comment.post_id,
        "user_id": comment.user_id,
        "parent_id": comment.parent_id,
        "content": comment.content,
        "like_count": comment.like_count,
        "created_at": comment.created_at,
        "author": {
            "id": comment.author.id,
            "username": comment.author.username,
            "nickname": comment.author.nickname,
            "avatar": comment.author.avatar
        } if comment.author else None,
        "replies": [comment_to_response(reply) for reply in comment.replies]
    }
