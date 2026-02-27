<template>
  <div class="home">
    <el-row :gutter="20">
      <el-col :span="18">
        <el-card class="section-card">
          <template #header>
            <div class="section-header">
              <span>最新图文</span>
              <el-button type="primary" @click="$router.push('/posts/create')" v-if="userStore.user">
                发布图文
              </el-button>
            </div>
          </template>
          <div class="post-list" v-loading="loading">
            <div v-for="post in posts" :key="post.id" class="post-item" @click="goToPost(post.id)">
              <img v-if="post.cover_image" :src="post.cover_image" class="post-cover" />
              <div class="post-content">
                <h3 class="post-title">{{ post.title }}</h3>
                <p class="post-summary">{{ post.summary }}</p>
                <div class="post-meta">
                  <span class="author">
                    <el-avatar :size="24" :src="post.author?.avatar">
                      {{ post.author?.nickname?.charAt(0) || post.author?.username?.charAt(0) }}
                    </el-avatar>
                    {{ post.author?.nickname || post.author?.username }}
                  </span>
                  <span>{{ formatDate(post.created_at) }}</span>
                  <span><el-icon><View /></el-icon> {{ post.view_count }}</span>
                  <span><el-icon><Star /></el-icon> {{ post.like_count }}</span>
                </div>
              </div>
            </div>
            <el-empty v-if="!loading && posts.length === 0" description="暂无图文" />
          </div>
          <el-pagination
            v-model:current-page="page"
            :page-size="pageSize"
            :total="total"
            layout="prev, pager, next"
            @current-change="fetchPosts"
            class="pagination"
          />
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="sidebar-card">
          <template #header>平台介绍</template>
          <p class="intro-text">
            知识学习交流平台是一个综合性的在线学习系统，提供内容管理、在线学习、练习测试、模拟考试和用户管理等功能。
          </p>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { View, Star } from '@element-plus/icons-vue'
import { postApi } from '@/api/post'
import { useUserStore } from '@/stores/user'
import type { Post } from '@/types/post'

const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const posts = ref<Post[]>([])
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)

const fetchPosts = async () => {
  loading.value = true
  try {
    const res = await postApi.getPosts({ page: page.value, page_size: pageSize.value })
    posts.value = res.data.items
    total.value = res.data.total
  } catch (error) {
    console.error('获取图文列表失败', error)
  } finally {
    loading.value = false
  }
}

const goToPost = (id: number) => {
  router.push(`/posts/${id}`)
}

const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN')
}

onMounted(() => {
  fetchPosts()
})
</script>

<style scoped lang="scss">
.home {
  max-width: 1200px;
  margin: 0 auto;
}

.section-card {
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 18px;
    font-weight: bold;
  }
}

.post-list {
  .post-item {
    display: flex;
    gap: 16px;
    padding: 16px 0;
    border-bottom: 1px solid #eee;
    cursor: pointer;
    transition: background-color 0.2s;

    &:hover {
      background-color: #f9f9f9;
    }

    &:last-child {
      border-bottom: none;
    }

    .post-cover {
      width: 180px;
      height: 120px;
      object-fit: cover;
      border-radius: 4px;
      flex-shrink: 0;
    }

    .post-content {
      flex: 1;
      display: flex;
      flex-direction: column;

      .post-title {
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 8px;
        color: #333;
        line-height: 1.4;
      }

      .post-summary {
        flex: 1;
        color: #666;
        font-size: 14px;
        line-height: 1.6;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
      }

      .post-meta {
        display: flex;
        align-items: center;
        gap: 16px;
        font-size: 12px;
        color: #999;
        margin-top: 12px;

        .author {
          display: flex;
          align-items: center;
          gap: 4px;
        }

        span {
          display: flex;
          align-items: center;
          gap: 4px;
        }
      }
    }
  }
}

.pagination {
  margin-top: 20px;
  justify-content: center;
}

.sidebar-card {
  .intro-text {
    font-size: 14px;
    color: #666;
    line-height: 1.8;
  }
}
</style>
