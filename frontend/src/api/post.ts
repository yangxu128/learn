import request from '@/utils/request'
import type { Post, PostForm, Comment, CommentForm, PaginatedResponse, ApiResponse } from '@/types/post'

export const postApi = {
  getPosts(params: { page?: number; page_size?: number; user_id?: number }) {
    return request.get<ApiResponse<PaginatedResponse<Post>>>('/posts', { params })
  },

  getPost(postId: number) {
    return request.get<ApiResponse<Post>>(`/posts/${postId}`)
  },

  createPost(data: PostForm) {
    return request.post<ApiResponse<Post>>('/posts', data)
  },

  updatePost(postId: number, data: Partial<PostForm>) {
    return request.put<ApiResponse<Post>>(`/posts/${postId}`, data)
  },

  deletePost(postId: number) {
    return request.delete<ApiResponse<null>>(`/posts/${postId}`)
  },

  toggleLike(postId: number) {
    return request.post<ApiResponse<{ liked: boolean; like_count: number }>>(`/posts/${postId}/like`)
  },

  toggleFavorite(postId: number) {
    return request.post<ApiResponse<{ favorited: boolean; favorite_count: number }>>(`/posts/${postId}/favorite`)
  },

  getComments(postId: number, params: { page?: number; page_size?: number }) {
    return request.get<ApiResponse<PaginatedResponse<Comment>>>(`/posts/${postId}/comments`, { params })
  },

  createComment(postId: number, data: CommentForm) {
    return request.post<ApiResponse<Comment>>(`/posts/${postId}/comments`, data)
  },

  deleteComment(commentId: number) {
    return request.delete<ApiResponse<null>>(`/posts/comments/${commentId}`)
  },

  toggleCommentLike(commentId: number) {
    return request.post<ApiResponse<{ liked: boolean; like_count: number }>>(`/posts/comments/${commentId}/like`)
  }
}
