export interface Course {
  id: number
  title: string
  description?: string
  cover_image?: string
  teacher_id: number
  category_id?: number
  status: number
  student_count: number
  created_at: string
  updated_at: string
  teacher: Author
  chapter_count: number
}

export interface Chapter {
  id: number
  course_id: number
  title: string
  description?: string
  sort_order: number
  content_count: number
}

export interface Content {
  id: number
  chapter_id: number
  title: string
  content_type: number
  content?: string
  video_url?: string
  duration: number
}

export interface Question {
  id: number
  chapter_id?: number
  question_type: number
  content: string
  options?: any
  score: number
  difficulty: number
  knowledge_tags?: string
  answer?: string
  analysis?: string
}

export interface ExamPaper {
  id: number
  title: string
  description?: string
  duration: number
  total_score: number
  pass_score: number
  max_attempts: number
  status: number
  start_time?: string
  end_time?: string
  questions?: Question[]
}

export interface ExamRecord {
  id: number
  score: number
  status: number
  started_at: string
  submitted_at?: string
}

export interface PracticeRecord {
  id: number
  total_score: number
  questions?: Question[]
}

export interface ExamResult {
  score: number
  total_score: number
  passed: boolean
  results: Array<{
    question_id: number
    user_answer: string
    correct_answer: string
    is_correct: boolean
    score: number
  }>
}

export interface CourseForm {
  title: string
  description?: string
  cover_image?: string
  category_id?: number
}

export interface ChapterForm {
  title: string
  description?: string
  sort_order?: number
}

export interface QuestionForm {
  question_type: number
  content: string
  options?: string
  answer: string
  analysis?: string
  score: number
  difficulty: number
  knowledge_tags?: string
  chapter_id?: number
}

export interface ExamPaperForm {
  title: string
  description?: string
  duration: number
  total_score: number
  pass_score: number
  max_attempts: number
  question_config?: string
  start_time?: string
  end_time?: string
}
