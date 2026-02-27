from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = None
    parent_id: Optional[int] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CourseBase(BaseModel):
    title: str = Field(..., max_length=200)
    description: Optional[str] = None
    cover_image: Optional[str] = None
    category_id: Optional[int] = None


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    cover_image: Optional[str] = None
    category_id: Optional[int] = None
    status: Optional[int] = None


class CourseResponse(CourseBase):
    id: int
    teacher_id: int
    status: int
    student_count: int
    created_at: datetime
    updated_at: datetime
    teacher: dict
    chapter_count: int = 0

    class Config:
        from_attributes = True


class ChapterBase(BaseModel):
    title: str = Field(..., max_length=200)
    description: Optional[str] = None
    sort_order: int = 0


class ChapterCreate(ChapterBase):
    course_id: int


class ChapterResponse(ChapterBase):
    id: int
    course_id: int
    created_at: datetime
    content_count: int = 0

    class Config:
        from_attributes = True


class ContentBase(BaseModel):
    title: str = Field(..., max_length=200)
    content_type: int = 1
    content: Optional[str] = None
    file_url: Optional[str] = None
    video_url: Optional[str] = None
    duration: int = 0
    sort_order: int = 0


class ContentCreate(ContentBase):
    chapter_id: int


class ContentResponse(ContentBase):
    id: int
    chapter_id: int
    status: int
    created_at: datetime

    class Config:
        from_attributes = True


class QuestionBase(BaseModel):
    question_type: int
    content: str
    options: Optional[str] = None
    answer: str
    analysis: Optional[str] = None
    score: int = 1
    difficulty: int = 1
    knowledge_tags: Optional[str] = None
    chapter_id: Optional[int] = None


class QuestionCreate(QuestionBase):
    pass


class QuestionResponse(QuestionBase):
    id: int
    status: int
    created_at: datetime

    class Config:
        from_attributes = True


class ExamPaperBase(BaseModel):
    title: str = Field(..., max_length=200)
    description: Optional[str] = None
    duration: int = 60
    total_score: int = 100
    pass_score: int = 60
    max_attempts: int = 1
    question_config: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class ExamPaperCreate(ExamPaperBase):
    pass


class ExamPaperResponse(ExamPaperBase):
    id: int
    status: int
    created_at: datetime

    class Config:
        from_attributes = True


class ExamAnswerSubmit(BaseModel):
    question_id: int
    answer: str


class ExamSubmit(BaseModel):
    answers: List[ExamAnswerSubmit]


class ExamRecordResponse(BaseModel):
    id: int
    user_id: int
    exam_paper_id: int
    score: int
    status: int
    started_at: datetime
    submitted_at: Optional[datetime]

    class Config:
        from_attributes = True


class PracticeStart(BaseModel):
    chapter_id: Optional[int] = None
    question_count: int = 10
    difficulty: Optional[int] = None


class PracticeSubmit(BaseModel):
    answers: List[ExamAnswerSubmit]


class PracticeRecordResponse(BaseModel):
    id: int
    user_id: int
    chapter_id: Optional[int]
    score: int
    total_score: int
    status: int
    started_at: datetime

    class Config:
        from_attributes = True
