import request from '@/utils/request'
import type { LoginForm, RegisterForm, User, ApiResponse } from '@/types/user'

export const authApi = {
  login(data: LoginForm) {
    return request.post<ApiResponse<{ token: string; token_type: string; user: User }>>('/auth/login', data)
  },

  register(data: RegisterForm) {
    return request.post<ApiResponse<User>>('/auth/register', data)
  },

  getCurrentUser() {
    return request.get<ApiResponse<User>>('/auth/me')
  },

  updateProfile(data: Partial<User>) {
    return request.put<ApiResponse<User>>('/auth/me', data)
  }
}

export const userApi = {
  getUserProfile(userId: number) {
    return request.get<ApiResponse<User>>(`/users/${userId}`)
  },

  getUsers(params: { page?: number; page_size?: number; keyword?: string }) {
    return request.get<ApiResponse<{ items: User[]; total: number }>>('/users', { params })
  },

  followUser(userId: number) {
    return request.post<ApiResponse<{ following: boolean; follower_count: number }>>(`/users/${userId}/follow`)
  },

  getFollowers(userId: number, params: { page?: number; page_size?: number }) {
    return request.get<ApiResponse<{ items: any[]; total: number }>>(`/users/${userId}/followers`, { params })
  },

  getFollowing(userId: number, params: { page?: number; page_size?: number }) {
    return request.get<ApiResponse<{ items: any[]; total: number }>>(`/users/${userId}/following`, { params })
  },

  getUserPosts(userId: number, params: { page?: number; page_size?: number }) {
    return request.get<ApiResponse<{ items: any[]; total: number }>>(`/users/${userId}/posts`, { params })
  }
}
