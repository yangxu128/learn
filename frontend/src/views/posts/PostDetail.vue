<template>
  <div class="post-detail-page">
    <el-card v-loading="loading">
      <template v-if="post">
        <div class="post-header">
          <h1 class="post-title">{{ post.title }}</h1>
          <div class="post-meta">
            <span class="author" @click="$router.push(`/user/${post.author.id}`)">
              <el-avatar :size="32" :src="post.author.avatar">
                {{ post.author.nickname?.charAt(0) || post.author.username?.charAt(0) }}
              </el-avatar>
              <span>{{ post.author.nickname || post.author.username }}</span>
            </span>
            <span>{{ formatDate(post.created_at) }}</span>
            <span><el-icon><View /></el-icon> {{ post.view_count }}</span>
          </div>
        </div>
        <div class="post-content" v-html="post.content"></div>
        <div class="post-actions">
          <el-button :type="post.is_liked ? 'primary' : 'default'" @click="handleLike">
            <el-icon><Star /></el-icon> {{ post.like_count }}
          </el-button>
          <el-button :type="post.is_favorited ? 'warning' : 'default'" @click="handleFavorite">
            <el-icon><CollectionTag /></el-icon> {{ post.is_favorited ? '已收藏' : '收藏' }}
          </el-button>
          <el-button v-if="isAuthor" type="danger" @click="handleDelete">
            删除
          </el-button>
        </div>

        <el-divider />

        <div class="comments-section">
          <h3>评论 ({{ post.comment_count }})</h3>
          
          <div class="comment-form" v-if="userStore.user">
            <el-input
              v-model="commentContent"
              type="textarea"
              :rows="3"
              placeholder="写下你的评论..."
            />
            <el-button type="primary" @click="handleComment" :loading="commentLoading">
              发表评论
            </el-button>
          </div>
          <el-empty v-else description="登录后才能评论" />

          <div class="comment-list">
            <div v-for="comment in comments" :key="comment.id" class="comment-item">
              <el-avatar :size="40" :src="comment.author.avatar">
                {{ comment.author.nickname?.charAt(0) || comment.author.username?.charAt(0) }}
              </el-avatar>
              <div class="comment-content">
                <div class="comment-header">
                  <span class="author-name">{{ comment.author.nickname || comment.author.username }}</span>
                  <span class="comment-time">{{ formatDate(comment.created_at) }}</span>
                </div>
                <div class="comment-text">{{ comment.content }}</div>
                <div class="comment-actions">
                  <el-button text size="small" @click="handleCommentLike(comment)">
                    <el-icon><Star /></el-icon> {{ comment.like_count }}
                  </el-button>
                  <el-button text size="small" @click="replyTo = comment.id">
                    回复
                  </el-button>
                </div>
                <div v-if="replyTo === comment.id" class="reply-form">
                  <el-input v-model="replyContent" placeholder="写下你的回复..." />
                  <el-button size="small" @click="handleReply(comment.id)">发送</el-button>
                  <el-button size="small" @click="replyTo = null">取消</el-button>
                </div>
                <div v-if="comment.replies?.length" class="replies">
                  <div v-for="reply in comment.replies" :key="reply.id" class="reply-item">
                    <span class="author-name">{{ reply.author.nickname || reply.author.username }}</span>
                    <span class="reply-text">{{ reply.content }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </template>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { View, Star, CollectionTag } from '@element-plus/icons-vue'
import { postApi } from '@/api/post'
import { useUserStore } from '@/stores/user'
import type { Post, Comment } from '@/types/post'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const commentLoading = ref(false)
const post = ref<Post | null>(null)
const comments = ref<Comment[]>([])
const commentContent = ref('')
const replyTo = ref<number | null>(null)
const replyContent = ref('')

const isAuthor = computed(() => {
  return userStore.user && post.value && userStore.user.id === post.value.user_id
})

const fetchPost = async () => {
  loading.value = true
  try {
    const res = await postApi.getPost(Number(route.params.id))
    post.value = res.data
    fetchComments()
  } catch (error) {
    console.error('获取图文详情失败', error)
  } finally {
    loading.value = false
  }
}

const fetchComments = async () => {
  try {
    const res = await postApi.getComments(Number(route.params.id), { page: 1, page_size: 50 })
    comments.value = res.data.items
  } catch (error) {
    console.error('获取评论失败', error)
  }
}

const handleLike = async () => {
  if (!userStore.user) {
    ElMessage.warning('请先登录')
    return
  }
  try {
    const res = await postApi.toggleLike(Number(route.params.id))
    if (post.value) {
      post.value.is_liked = res.data.liked
      post.value.like_count = res.data.like_count
    }
  } catch (error) {
    console.error('点赞失败', error)
  }
}

const handleFavorite = async () => {
  if (!userStore.user) {
    ElMessage.warning('请先登录')
    return
  }
  try {
    const res = await postApi.toggleFavorite(Number(route.params.id))
    if (post.value) {
      post.value.is_favorited = res.data.favorited
    }
    ElMessage.success(res.data.favorited ? '收藏成功' : '取消收藏')
  } catch (error) {
    console.error('收藏失败', error)
  }
}

const handleDelete = async () => {
  try {
    await ElMessageBox.confirm('确定要删除这篇图文吗？', '提示', {
      type: 'warning'
    })
    await postApi.deletePost(Number(route.params.id))
    ElMessage.success('删除成功')
    router.push('/posts')
  } catch (error) {
    console.error('删除失败', error)
  }
}

const handleComment = async () => {
  if (!commentContent.value.trim()) {
    ElMessage.warning('请输入评论内容')
    return
  }
  commentLoading.value = true
  try {
    await postApi.createComment(Number(route.params.id), { content: commentContent.value })
    commentContent.value = ''
    fetchComments()
    ElMessage.success('评论成功')
  } catch (error) {
    console.error('评论失败', error)
  } finally {
    commentLoading.value = false
  }
}

const handleReply = async (parentId: number) => {
  if (!replyContent.value.trim()) {
    ElMessage.warning('请输入回复内容')
    return
  }
  try {
    await postApi.createComment(Number(route.params.id), {
      content: replyContent.value,
      parent_id: parentId
    })
    replyContent.value = ''
    replyTo.value = null
    fetchComments()
    ElMessage.success('回复成功')
  } catch (error) {
    console.error('回复失败', error)
  }
}

const handleCommentLike = async (comment: Comment) => {
  if (!userStore.user) {
    ElMessage.warning('请先登录')
    return
  }
  try {
    const res = await postApi.toggleCommentLike(comment.id)
    comment.like_count = res.data.like_count
  } catch (error) {
    console.error('点赞失败', error)
  }
}

const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN')
}

onMounted(() => {
  fetchPost()
})
</script>

<style scoped lang="scss">
.post-detail-page {
  max-width: 900px;
  margin: 0 auto;
}

.post-header {
  margin-bottom: 24px;

  .post-title {
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 16px;
  }

  .post-meta {
    display: flex;
    align-items: center;
    gap: 20px;
    color: #999;
    font-size: 14px;

    .author {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      color: #333;

      &:hover {
        color: #409eff;
      }
    }
  }
}

.post-content {
  font-size: 16px;
  line-height: 1.8;
  color: #333;
  margin-bottom: 24px;
}

.post-actions {
  display: flex;
  gap: 12px;
}

.comments-section {
  h3 {
    margin-bottom: 20px;
  }

  .comment-form {
    margin-bottom: 24px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .comment-list {
    .comment-item {
      display: flex;
      gap: 12px;
      padding: 16px 0;
      border-bottom: 1px solid #eee;

      .comment-content {
        flex: 1;

        .comment-header {
          display: flex;
          align-items: center;
          gap: 12px;
          margin-bottom: 8px;

          .author-name {
            font-weight: 600;
          }

          .comment-time {
            font-size: 12px;
            color: #999;
          }
        }

        .comment-text {
          margin-bottom: 8px;
          line-height: 1.6;
        }

        .comment-actions {
          display: flex;
          gap: 8px;
        }

        .reply-form {
          display: flex;
          gap: 8px;
          margin-top: 12px;
        }

        .replies {
          margin-top: 12px;
          padding-left: 16px;
          border-left: 2px solid #eee;

          .reply-item {
            padding: 8px 0;
            font-size: 14px;

            .author-name {
              font-weight: 600;
              margin-right: 8px;
            }
          }
        }
      }
    }
  }
}
</style>
