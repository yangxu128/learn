export interface Post {
  id: number
  user_id: number
  title: string
  content: string
  cover_image?: string
  summary?: string
  status: number
  view_count: number
  like_count: number
  comment_count: number
  favorite_count: number
  created_at: string
  updated_at: string
  author: Author
  is_liked?: boolean
  is_favorited?: boolean
}

export interface Author {
  id: number
  username: string
  nickname?: string
  avatar?: string
}

export interface PostForm {
  title: string
  content: string
  cover_image?: string
  summary?: string
}

export interface Comment {
  id: number
  post_id: number
  user_id: number
  parent_id?: number
  content: string
  like_count: number
  created_at: string
  author: Author
  replies: Comment[]
}

export interface CommentForm {
  content: string
  parent_id?: number
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

export interface ApiResponse<T> {
  code: number
  message: string
  data: T
}
