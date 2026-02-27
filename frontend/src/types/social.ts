export interface Notification {
  id: number
  user_id: number
  type: string
  title: string
  content?: string
  related_id?: number
  related_type?: string
  is_read: number
  created_at: string
}

export interface NotificationListResponse {
  items: Notification[]
  total: number
  unread_count: number
}

export interface FollowUser {
  id: number
  username: string
  nickname?: string
  avatar?: string
  bio?: string
  follower_count: number
  following_count: number
  post_count: number
  followed_at: string
}
