import request from '@/utils/request'
import type { 
  Course, Chapter, Question, ExamPaper, ExamRecord, PracticeRecord, 
  ExamResult, CourseForm, ChapterForm, QuestionForm, ExamPaperForm,
  PaginatedResponse, ApiResponse 
} from '@/types/course'

export const courseApi = {
  getCourses(params: { page?: number; page_size?: number; teacher_id?: number; status?: number }) {
    return request.get<ApiResponse<PaginatedResponse<Course>>>('/courses', { params })
  },

  getCourse(courseId: number) {
    return request.get<ApiResponse<Course>>(`/courses/${courseId}`)
  },

  createCourse(data: CourseForm) {
    return request.post<ApiResponse<Course>>('/courses', data)
  },

  updateCourse(courseId: number, data: Partial<CourseForm>) {
    return request.put<ApiResponse<Course>>(`/courses/${courseId}`, data)
  },

  deleteCourse(courseId: number) {
    return request.delete<ApiResponse<null>>(`/courses/${courseId}`)
  },

  publishCourse(courseId: number) {
    return request.post<ApiResponse<Course>>(`/courses/${courseId}/publish`)
  },

  getChapters(courseId: number) {
    return request.get<ApiResponse<Chapter[]>>(`/courses/${courseId}/chapters`)
  },

  createChapter(courseId: number, data: ChapterForm) {
    return request.post<ApiResponse<Chapter>>(`/courses/${courseId}/chapters`, data)
  }
}

export const questionApi = {
  getQuestions(params: { page?: number; page_size?: number; chapter_id?: number; difficulty?: number }) {
    return request.get<ApiResponse<PaginatedResponse<Question>>>('/questions', { params })
  },

  getQuestion(questionId: number, showAnswer: boolean = false) {
    return request.get<ApiResponse<Question>>(`/questions/${questionId}`, { params: { show_answer: showAnswer } })
  },

  createQuestion(data: QuestionForm) {
    return request.post<ApiResponse<Question>>('/questions', data)
  }
}

export const examApi = {
  getExamPapers(params: { page?: number; page_size?: number; status?: number }) {
    return request.get<ApiResponse<PaginatedResponse<ExamPaper>>>('/exams', { params })
  },

  getExamPaper(examId: number) {
    return request.get<ApiResponse<ExamPaper & { questions: Question[] }>>(`/exams/${examId}`)
  },

  createExamPaper(data: ExamPaperForm) {
    return request.post<ApiResponse<ExamPaper>>('/exams', data)
  },

  startExam(examId: number) {
    return request.post<ApiResponse<{ record_id: number; exam_paper: ExamPaper; questions: Question[] }>>(`/exams/${examId}/start`)
  },

  submitExam(examId: number, answers: Array<{ question_id: number; answer: string }>) {
    return request.post<ApiResponse<ExamResult>>(`/exams/${examId}/submit`, { answers })
  },

  getExamRecords(examId: number) {
    return request.get<ApiResponse<ExamRecord[]>>(`/exams/${examId}/records`)
  }
}

export const practiceApi = {
  startPractice(data: { chapter_id?: number; question_count?: number; difficulty?: number }) {
    return request.post<ApiResponse<PracticeRecord & { questions: Question[] }>>('/practice/start', data)
  },

  submitPractice(recordId: number, answers: Array<{ question_id: number; answer: string }>) {
    return request.post<ApiResponse<ExamResult>>(`/practice/${recordId}/submit`, { answers })
  }
}
