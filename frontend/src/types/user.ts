export interface User {
  id: number
  username: string
  email?: string
  phone?: string
  nickname?: string
  avatar?: string
  bio?: string
  role_id: number
  status: number
  follower_count: number
  following_count: number
  post_count: number
  created_at: string
}

export interface UserProfile extends User {
  is_following: boolean
}

export interface LoginForm {
  username: string
  password: string
}

export interface RegisterForm {
  username: string
  password: string
  email?: string
  phone?: string
  nickname?: string
}

export interface Token {
  access_token: string
  token_type: string
}
