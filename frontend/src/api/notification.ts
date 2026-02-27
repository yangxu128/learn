import request from '@/utils/request'
import type { NotificationListResponse, ApiResponse } from '@/types/social'

export const notificationApi = {
  getNotifications(params: { page?: number; page_size?: number }) {
    return request.get<ApiResponse<NotificationListResponse>>('/notifications', { params })
  },

  markAsRead(notificationId: number) {
    return request.put<ApiResponse<null>>(`/notifications/${notificationId}/read`)
  },

  markAllAsRead() {
    return request.put<ApiResponse<null>>('/notifications/read-all')
  },

  getUnreadCount() {
    return request.get<ApiResponse<{ unread_count: number }>>('/notifications/unread-count')
  }
}
