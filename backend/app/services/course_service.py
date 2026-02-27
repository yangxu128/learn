from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc, or_, and_
from typing import List, Optional
import json
import random
from app.models import (
    Category, Course, Chapter, Content, Question, 
    ExamPaper, ExamRecord, PracticeRecord, LearningRecord, User
)
from app.schemas.course import (
    CourseCreate, CourseUpdate, ChapterCreate, ContentCreate,
    QuestionCreate, ExamPaperCreate, ExamSubmit, PracticeStart, PracticeSubmit
)


def create_course(db: Session, teacher_id: int, course_data: CourseCreate) -> Course:
    course = Course(
        teacher_id=teacher_id,
        title=course_data.title,
        description=course_data.description,
        cover_image=course_data.cover_image,
        category_id=course_data.category_id,
        status=0
    )
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


def get_courses(db: Session, skip: int = 0, limit: int = 10, 
                teacher_id: int = None, category_id: int = None, 
                status: int = None, keyword: str = None) -> tuple:
    query = db.query(Course)
    
    if teacher_id:
        query = query.filter(Course.teacher_id == teacher_id)
    if category_id:
        query = query.filter(Course.category_id == category_id)
    if status is not None:
        query = query.filter(Course.status == status)
    if keyword:
        query = query.filter(Course.title.contains(keyword))
    
    query = query.order_by(desc(Course.created_at))
    total = query.count()
    courses = query.offset(skip).limit(limit).all()
    return courses, total


def get_course_by_id(db: Session, course_id: int) -> Optional[Course]:
    return db.query(Course).filter(Course.id == course_id).first()


def update_course(db: Session, course: Course, course_data: CourseUpdate) -> Course:
    if course_data.title is not None:
        course.title = course_data.title
    if course_data.description is not None:
        course.description = course_data.description
    if course_data.cover_image is not None:
        course.cover_image = course_data.cover_image
    if course_data.category_id is not None:
        course.category_id = course_data.category_id
    if course_data.status is not None:
        course.status = course_data.status
    
    db.commit()
    db.refresh(course)
    return course


def delete_course(db: Session, course: Course) -> None:
    db.delete(course)
    db.commit()


def publish_course(db: Session, course: Course) -> Course:
    course.status = 1
    db.commit()
    db.refresh(course)
    return course


def create_chapter(db: Session, chapter_data: ChapterCreate) -> Chapter:
    max_order = db.query(Chapter).filter(
        Chapter.course_id == chapter_data.course_id
    ).count()
    
    chapter = Chapter(
        course_id=chapter_data.course_id,
        title=chapter_data.title,
        description=chapter_data.description,
        sort_order=chapter_data.sort_order or max_order
    )
    db.add(chapter)
    db.commit()
    db.refresh(chapter)
    return chapter


def get_chapters_by_course(db: Session, course_id: int) -> List[Chapter]:
    return db.query(Chapter).filter(
        Chapter.course_id == course_id
    ).order_by(Chapter.sort_order).all()


def get_chapter_by_id(db: Session, chapter_id: int) -> Optional[Chapter]:
    return db.query(Chapter).filter(Chapter.id == chapter_id).first()


def update_chapter(db: Session, chapter: Chapter, **kwargs) -> Chapter:
    for key, value in kwargs.items():
        if hasattr(chapter, key) and value is not None:
            setattr(chapter, key, value)
    db.commit()
    db.refresh(chapter)
    return chapter


def delete_chapter(db: Session, chapter: Chapter) -> None:
    db.delete(chapter)
    db.commit()


def create_content(db: Session, content_data: ContentCreate) -> Content:
    max_order = db.query(Content).filter(
        Content.chapter_id == content_data.chapter_id
    ).count()
    
    content = Content(
        chapter_id=content_data.chapter_id,
        title=content_data.title,
        content_type=content_data.content_type,
        content=content_data.content,
        file_url=content_data.file_url,
        video_url=content_data.video_url,
        duration=content_data.duration,
        sort_order=content_data.sort_order or max_order
    )
    db.add(content)
    db.commit()
    db.refresh(content)
    return content


def get_contents_by_chapter(db: Session, chapter_id: int) -> List[Content]:
    return db.query(Content).filter(
        Content.chapter_id == chapter_id
    ).order_by(Content.sort_order).all()


def create_question(db: Session, question_data: QuestionCreate) -> Question:
    question = Question(
        chapter_id=question_data.chapter_id,
        question_type=question_data.question_type,
        content=question_data.content,
        options=question_data.options,
        answer=question_data.answer,
        analysis=question_data.analysis,
        score=question_data.score,
        difficulty=question_data.difficulty,
        knowledge_tags=question_data.knowledge_tags
    )
    db.add(question)
    db.commit()
    db.refresh(question)
    return question


def get_questions(db: Session, skip: int = 0, limit: int = 20,
                  chapter_id: int = None, difficulty: int = None,
                  question_type: int = None) -> tuple:
    query = db.query(Question).filter(Question.status == 1)
    
    if chapter_id:
        query = query.filter(Question.chapter_id == chapter_id)
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    if question_type:
        query = query.filter(Question.question_type == question_type)
    
    total = query.count()
    questions = query.offset(skip).limit(limit).all()
    return questions, total


def get_question_by_id(db: Session, question_id: int) -> Optional[Question]:
    return db.query(Question).filter(Question.id == question_id).first()


def create_exam_paper(db: Session, exam_data: ExamPaperCreate) -> ExamPaper:
    exam_paper = ExamPaper(
        title=exam_data.title,
        description=exam_data.description,
        duration=exam_data.duration,
        total_score=exam_data.total_score,
        pass_score=exam_data.pass_score,
        max_attempts=exam_data.max_attempts,
        question_config=exam_data.question_config,
        start_time=exam_data.start_time,
        end_time=exam_data.end_time,
        status=0
    )
    db.add(exam_paper)
    db.commit()
    db.refresh(exam_paper)
    return exam_paper


def get_exam_papers(db: Session, skip: int = 0, limit: int = 10, status: int = None) -> tuple:
    query = db.query(ExamPaper)
    if status is not None:
        query = query.filter(ExamPaper.status == status)
    query = query.order_by(desc(ExamPaper.created_at))
    total = query.count()
    papers = query.offset(skip).limit(limit).all()
    return papers, total


def get_exam_paper_by_id(db: Session, paper_id: int) -> Optional[ExamPaper]:
    return db.query(ExamPaper).filter(ExamPaper.id == paper_id).first()


def get_exam_questions(db: Session, exam_paper: ExamPaper) -> List[Question]:
    if exam_paper.question_config:
        config = json.loads(exam_paper.question_config)
        question_ids = config.get("question_ids", [])
        if question_ids:
            return db.query(Question).filter(
                Question.id.in_(question_ids),
                Question.status == 1
            ).all()
    return []


def start_exam(db: Session, user_id: int, exam_paper_id: int) -> ExamRecord:
    existing = db.query(ExamRecord).filter(
        ExamRecord.user_id == user_id,
        ExamRecord.exam_paper_id == exam_paper_id,
        ExamRecord.status == 0
    ).first()
    
    if existing:
        return existing
    
    record = ExamRecord(
        user_id=user_id,
        exam_paper_id=exam_paper_id,
        status=0
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_exam_record(db: Session, record_id: int) -> Optional[ExamRecord]:
    return db.query(ExamRecord).filter(ExamRecord.id == record_id).first()


def get_user_exam_records(db: Session, user_id: int, exam_paper_id: int) -> List[ExamRecord]:
    return db.query(ExamRecord).filter(
        ExamRecord.user_id == user_id,
        ExamRecord.exam_paper_id == exam_paper_id
    ).order_by(desc(ExamRecord.started_at)).all()


def submit_exam(db: Session, record: ExamRecord, submit_data: ExamSubmit) -> dict:
    exam_paper = get_exam_paper_by_id(db, record.exam_paper_id)
    questions = get_exam_questions(db, exam_paper)
    
    question_map = {q.id: q for q in questions}
    score = 0
    results = []
    
    for answer_item in submit_data.answers:
        question = question_map.get(answer_item.question_id)
        if question:
            is_correct = check_answer(question, answer_item.answer)
            if is_correct:
                score += question.score
            results.append({
                "question_id": question.id,
                "user_answer": answer_item.answer,
                "correct_answer": question.answer,
                "is_correct": is_correct,
                "score": question.score if is_correct else 0
            })
    
    record.answers = json.dumps([a.dict() for a in submit_data.answers])
    record.score = score
    record.status = 1
    record.submitted_at = datetime.utcnow()
    db.commit()
    
    return {
        "score": score,
        "total_score": exam_paper.total_score,
        "passed": score >= exam_paper.pass_score,
        "results": results
    }


def check_answer(question: Question, user_answer: str) -> bool:
    if question.question_type in [1, 3]:
        return user_answer.strip().upper() == question.answer.strip().upper()
    elif question.question_type == 2:
        user_set = set(user_answer.strip().split(","))
        correct_set = set(question.answer.strip().split(","))
        return user_set == correct_set
    elif question.question_type == 4:
        return user_answer.strip().lower() == question.answer.strip().lower()
    return False


def start_practice(db: Session, user_id: int, practice_data: PracticeStart) -> PracticeRecord:
    query = db.query(Question).filter(Question.status == 1)
    
    if practice_data.chapter_id:
        query = query.filter(Question.chapter_id == practice_data.chapter_id)
    if practice_data.difficulty:
        query = query.filter(Question.difficulty == practice_data.difficulty)
    
    all_questions = query.all()
    
    if len(all_questions) <= practice_data.question_count:
        selected = all_questions
    else:
        selected = random.sample(all_questions, practice_data.question_count)
    
    question_ids = [q.id for q in selected]
    total_score = sum(q.score for q in selected)
    
    record = PracticeRecord(
        user_id=user_id,
        chapter_id=practice_data.chapter_id,
        question_ids=json.dumps(question_ids),
        total_score=total_score,
        status=0
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_practice_questions(db: Session, record: PracticeRecord) -> List[Question]:
    question_ids = json.loads(record.question_ids)
    return db.query(Question).filter(Question.id.in_(question_ids)).all()


def submit_practice(db: Session, record: PracticeRecord, submit_data: PracticeSubmit) -> dict:
    questions = get_practice_questions(db, record)
    question_map = {q.id: q for q in questions}
    
    score = 0
    results = []
    
    for answer_item in submit_data.answers:
        question = question_map.get(answer_item.question_id)
        if question:
            is_correct = check_answer(question, answer_item.answer)
            if is_correct:
                score += question.score
            results.append({
                "question_id": question.id,
                "user_answer": answer_item.answer,
                "correct_answer": question.answer,
                "is_correct": is_correct,
                "score": question.score if is_correct else 0
            })
    
    record.answers = json.dumps([a.dict() for a in submit_data.answers])
    record.score = score
    record.status = 1
    record.submitted_at = datetime.utcnow()
    db.commit()
    
    return {
        "score": score,
        "total_score": record.total_score,
        "correct_count": len([r for r in results if r["is_correct"]]),
        "total_count": len(results),
        "results": results
    }


def create_learning_record(db: Session, user_id: int, course_id: int, 
                           chapter_id: int = None, progress: int = 0, 
                           duration: int = 0) -> LearningRecord:
    existing = db.query(LearningRecord).filter(
        LearningRecord.user_id == user_id,
        LearningRecord.course_id == course_id
    ).first()
    
    if existing:
        existing.progress = progress
        existing.duration += duration
        existing.last_learned_at = datetime.utcnow()
        if chapter_id:
            existing.chapter_id = chapter_id
        db.commit()
        db.refresh(existing)
        return existing
    
    record = LearningRecord(
        user_id=user_id,
        course_id=course_id,
        chapter_id=chapter_id,
        progress=progress,
        duration=duration
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_user_learning_records(db: Session, user_id: int) -> List[LearningRecord]:
    return db.query(LearningRecord).filter(
        LearningRecord.user_id == user_id
    ).order_by(desc(LearningRecord.last_learned_at)).all()


def course_to_response(course: Course) -> dict:
    return {
        "id": course.id,
        "title": course.title,
        "description": course.description,
        "cover_image": course.cover_image,
        "teacher_id": course.teacher_id,
        "category_id": course.category_id,
        "status": course.status,
        "student_count": course.student_count,
        "created_at": course.created_at,
        "updated_at": course.updated_at,
        "teacher": {
            "id": course.teacher.id,
            "username": course.teacher.username,
            "nickname": course.teacher.nickname,
            "avatar": course.teacher.avatar
        } if course.teacher else None,
        "chapter_count": len(course.chapters) if course.chapters else 0
    }


def question_to_response(question: Question, show_answer: bool = False) -> dict:
    response = {
        "id": question.id,
        "chapter_id": question.chapter_id,
        "question_type": question.question_type,
        "content": question.content,
        "options": json.loads(question.options) if question.options else None,
        "score": question.score,
        "difficulty": question.difficulty,
        "knowledge_tags": question.knowledge_tags
    }
    if show_answer:
        response["answer"] = question.answer
        response["analysis"] = question.analysis
    return response
