from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas.course import (
    QuestionCreate, QuestionResponse,
    ExamPaperCreate, ExamSubmit, ExamRecordResponse,
    PracticeStart, PracticeSubmit, PracticeRecordResponse
)
from app.services import course_service
from app.middlewares.auth import get_current_user

router = APIRouter(prefix="/api/questions", tags=["题库"])


@router.post("", response_model=dict)
def create_question(
    question_data: QuestionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role_id not in [1, 2]:
        raise HTTPException(status_code=403, detail="无权限创建题目")
    
    question = course_service.create_question(db, question_data)
    return {
        "code": 0,
        "message": "创建成功",
        "data": {
            "id": question.id,
            "chapter_id": question.chapter_id,
            "question_type": question.question_type,
            "content": question.content,
            "score": question.score,
            "difficulty": question.difficulty
        }
    }


@router.get("", response_model=dict)
def get_questions(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    chapter_id: int = Query(None),
    difficulty: int = Query(None),
    question_type: int = Query(None),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    questions, total = course_service.get_questions(
        db, skip, page_size, chapter_id, difficulty, question_type
    )
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": [course_service.question_to_response(q) for q in questions],
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router.get("/{question_id}", response_model=dict)
def get_question(question_id: int, show_answer: bool = False, db: Session = Depends(get_db)):
    question = course_service.get_question_by_id(db, question_id)
    if not question:
        raise HTTPException(status_code=404, detail="题目不存在")
    return {
        "code": 0,
        "message": "success",
        "data": course_service.question_to_response(question, show_answer)
    }


router_exams = APIRouter(prefix="/api/exams", tags=["考试"])


@router_exams.post("", response_model=dict)
def create_exam_paper(
    exam_data: ExamPaperCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role_id not in [1, 2]:
        raise HTTPException(status_code=403, detail="无权限创建试卷")
    
    exam_paper = course_service.create_exam_paper(db, exam_data)
    return {
        "code": 0,
        "message": "创建成功",
        "data": {
            "id": exam_paper.id,
            "title": exam_paper.title,
            "duration": exam_paper.duration,
            "total_score": exam_paper.total_score,
            "pass_score": exam_paper.pass_score
        }
    }


@router_exams.get("", response_model=dict)
def get_exam_papers(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    status: int = Query(None),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    papers, total = course_service.get_exam_papers(db, skip, page_size, status)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": [
                {
                    "id": p.id,
                    "title": p.title,
                    "description": p.description,
                    "duration": p.duration,
                    "total_score": p.total_score,
                    "pass_score": p.pass_score,
                    "status": p.status,
                    "start_time": p.start_time,
                    "end_time": p.end_time
                }
                for p in papers
            ],
            "total": total,
            "page": page,
            "page_size": page_size
        }
    }


@router_exams.get("/{exam_id}", response_model=dict)
def get_exam_paper(exam_id: int, db: Session = Depends(get_db)):
    exam_paper = course_service.get_exam_paper_by_id(db, exam_id)
    if not exam_paper:
        raise HTTPException(status_code=404, detail="试卷不存在")
    
    questions = course_service.get_exam_questions(db, exam_paper)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "id": exam_paper.id,
            "title": exam_paper.title,
            "description": exam_paper.description,
            "duration": exam_paper.duration,
            "total_score": exam_paper.total_score,
            "pass_score": exam_paper.pass_score,
            "max_attempts": exam_paper.max_attempts,
            "questions": [course_service.question_to_response(q) for q in questions]
        }
    }


@router_exams.post("/{exam_id}/start", response_model=dict)
def start_exam(
    exam_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    exam_paper = course_service.get_exam_paper_by_id(db, exam_id)
    if not exam_paper:
        raise HTTPException(status_code=404, detail="试卷不存在")
    
    if exam_paper.status != 1:
        raise HTTPException(status_code=400, detail="试卷未发布")
    
    records = course_service.get_user_exam_records(db, current_user.id, exam_id)
    completed = [r for r in records if r.status == 1]
    if len(completed) >= exam_paper.max_attempts:
        raise HTTPException(status_code=400, detail="已达到最大考试次数")
    
    record = course_service.start_exam(db, current_user.id, exam_id)
    questions = course_service.get_exam_questions(db, exam_paper)
    
    return {
        "code": 0,
        "message": "开始考试",
        "data": {
            "record_id": record.id,
            "exam_paper": {
                "id": exam_paper.id,
                "title": exam_paper.title,
                "duration": exam_paper.duration,
                "total_score": exam_paper.total_score
            },
            "questions": [course_service.question_to_response(q) for q in questions]
        }
    }


@router_exams.post("/{exam_id}/submit", response_model=dict)
def submit_exam(
    exam_id: int,
    submit_data: ExamSubmit,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    records = course_service.get_user_exam_records(db, current_user.id, exam_id)
    active_record = next((r for r in records if r.status == 0), None)
    
    if not active_record:
        raise HTTPException(status_code=400, detail="没有进行中的考试")
    
    result = course_service.submit_exam(db, active_record, submit_data)
    return {
        "code": 0,
        "message": "提交成功",
        "data": result
    }


@router_exams.get("/{exam_id}/records", response_model=dict)
def get_exam_records(
    exam_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    records = course_service.get_user_exam_records(db, current_user.id, exam_id)
    return {
        "code": 0,
        "message": "success",
        "data": [
            {
                "id": r.id,
                "score": r.score,
                "status": r.status,
                "started_at": r.started_at,
                "submitted_at": r.submitted_at
            }
            for r in records
        ]
    }


router_practice = APIRouter(prefix="/api/practice", tags=["练习"])


@router_practice.post("/start", response_model=dict)
def start_practice(
    practice_data: PracticeStart,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = course_service.start_practice(db, current_user.id, practice_data)
    questions = course_service.get_practice_questions(db, record)
    
    return {
        "code": 0,
        "message": "开始练习",
        "data": {
            "record_id": record.id,
            "total_score": record.total_score,
            "questions": [course_service.question_to_response(q) for q in questions]
        }
    }


@router_practice.post("/{record_id}/submit", response_model=dict)
def submit_practice(
    record_id: int,
    submit_data: PracticeSubmit,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = course_service.get_exam_record(db, record_id)
    if not record or record.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="练习记录不存在")
    
    if record.status != 0:
        raise HTTPException(status_code=400, detail="练习已结束")
    
    result = course_service.submit_practice(db, record, submit_data)
    return {
        "code": 0,
        "message": "提交成功",
        "data": result
    }
