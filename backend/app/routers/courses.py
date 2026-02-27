from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas.course import (
    CourseCreate, CourseUpdate, CourseResponse,
    ChapterCreate, ChapterResponse, ContentCreate, ContentResponse,
    QuestionCreate, QuestionResponse,
    ExamPaperCreate, ExamPaperResponse, ExamSubmit, ExamRecordResponse,
    PracticeStart, PracticeSubmit, PracticeRecordResponse
)
from app.services import course_service
from app.middlewares.auth import get_current_user, get_current_user_optional

router = APIRouter(prefix="/api/courses", tags=["课程"])


@router.post("", response_model=dict)
def create_course(
    course_data: CourseCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    course = course_service.create_course(db, current_user.id, course_data)
    return {
        "code": 0,
        "message": "创建成功",
        "data": course_service.course_to_response(course)
    }


@router.get("", response_model=dict)
def get_courses(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    teacher_id: int = Query(None),
    category_id: int = Query(None),
    status: int = Query(None),
    keyword: str = Query(None),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    courses, total = course_service.get_courses(
        db, skip, page_size, teacher_id, category_id, status, keyword
    )
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": [course_service.course_to_response(c) for c in courses],
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router.get("/{course_id}", response_model=dict)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = course_service.get_course_by_id(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    return {
        "code": 0,
        "message": "success",
        "data": course_service.course_to_response(course)
    }


@router.put("/{course_id}", response_model=dict)
def update_course(
    course_id: int,
    course_data: CourseUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    course = course_service.get_course_by_id(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    if course.teacher_id != current_user.id and current_user.role_id != 1:
        raise HTTPException(status_code=403, detail="无权限修改")
    
    updated = course_service.update_course(db, course, course_data)
    return {
        "code": 0,
        "message": "更新成功",
        "data": course_service.course_to_response(updated)
    }


@router.delete("/{course_id}", response_model=dict)
def delete_course(
    course_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    course = course_service.get_course_by_id(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    if course.teacher_id != current_user.id and current_user.role_id != 1:
        raise HTTPException(status_code=403, detail="无权限删除")
    
    course_service.delete_course(db, course)
    return {"code": 0, "message": "删除成功", "data": None}


@router.post("/{course_id}/publish", response_model=dict)
def publish_course(
    course_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    course = course_service.get_course_by_id(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    if course.teacher_id != current_user.id and current_user.role_id != 1:
        raise HTTPException(status_code=403, detail="无权限操作")
    
    updated = course_service.publish_course(db, course)
    return {
        "code": 0,
        "message": "发布成功",
        "data": course_service.course_to_response(updated)
    }


@router.get("/{course_id}/chapters", response_model=dict)
def get_chapters(course_id: int, db: Session = Depends(get_db)):
    chapters = course_service.get_chapters_by_course(db, course_id)
    return {
        "code": 0,
        "message": "success",
        "data": [
            {
                "id": c.id,
                "course_id": c.course_id,
                "title": c.title,
                "description": c.description,
                "sort_order": c.sort_order,
                "content_count": len(c.contents) if c.contents else 0
            }
            for c in chapters
        ]
    }


@router.post("/{course_id}/chapters", response_model=dict)
def create_chapter(
    course_id: int,
    chapter_data: ChapterCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    course = course_service.get_course_by_id(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    if course.teacher_id != current_user.id and current_user.role_id != 1:
        raise HTTPException(status_code=403, detail="无权限操作")
    
    chapter_data.course_id = course_id
    chapter = course_service.create_chapter(db, chapter_data)
    return {
        "code": 0,
        "message": "创建成功",
        "data": {
            "id": chapter.id,
            "course_id": chapter.course_id,
            "title": chapter.title,
            "description": chapter.description,
            "sort_order": chapter.sort_order
        }
    }


@router.post("/chapters/{chapter_id}/contents", response_model=dict)
def create_content(
    chapter_id: int,
    content_data: ContentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    chapter = course_service.get_chapter_by_id(db, chapter_id)
    if not chapter:
        raise HTTPException(status_code=404, detail="章节不存在")
    
    course = course_service.get_course_by_id(db, chapter.course_id)
    if course.teacher_id != current_user.id and current_user.role_id != 1:
        raise HTTPException(status_code=403, detail="无权限操作")
    
    content_data.chapter_id = chapter_id
    content = course_service.create_content(db, content_data)
    return {
        "code": 0,
        "message": "创建成功",
        "data": {
            "id": content.id,
            "chapter_id": content.chapter_id,
            "title": content.title,
            "content_type": content.content_type,
            "content": content.content,
            "video_url": content.video_url,
            "duration": content.duration
        }
    }


@router.get("/chapters/{chapter_id}/contents", response_model=dict)
def get_contents(chapter_id: int, db: Session = Depends(get_db)):
    contents = course_service.get_contents_by_chapter(db, chapter_id)
    return {
        "code": 0,
        "message": "success",
        "data": [
            {
                "id": c.id,
                "chapter_id": c.chapter_id,
                "title": c.title,
                "content_type": c.content_type,
                "content": c.content,
                "video_url": c.video_url,
                "duration": c.duration
            }
            for c in contents
        ]
    }
