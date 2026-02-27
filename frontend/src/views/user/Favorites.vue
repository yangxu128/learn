<template>
  <div class="favorites-page">
    <el-card>
      <template #header>
        <span>我的收藏</span>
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
            </div>
          </div>
        </div>
        <el-empty v-if="!loading && posts.length === 0" description="暂无收藏" />
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { postApi } from '@/api/post'
import type { Post } from '@/types/post'

const router = useRouter()
const loading = ref(false)
const posts = ref<Post[]>([])

const fetchFavorites = async () => {
  loading.value = true
  try {
    const res = await postApi.getPosts({ page: 1, page_size: 20 })
    posts.value = res.data.items.filter((p: Post) => p.is_favorited)
  } catch (error) {
    console.error('获取收藏失败', error)
  } finally {
    loading.value = false
  }
}

const goToPost = (id: number) => {
  router.push(`/posts/${id}`)
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('zh-CN')
}

onMounted(() => {
  fetchFavorites()
})
</script>

<style scoped lang="scss">
.favorites-page {
  max-width: 900px;
  margin: 0 auto;
}

.post-list {
  .post-item {
    display: flex;
    gap: 16px;
    padding: 16px 0;
    border-bottom: 1px solid #eee;
    cursor: pointer;

    &:hover {
      background-color: #f9f9f9;
    }

    .post-cover {
      width: 120px;
      height: 80px;
      object-fit: cover;
      border-radius: 4px;
    }

    .post-content {
      flex: 1;

      .post-title {
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 8px;
      }

      .post-summary {
        color: #666;
        font-size: 14px;
        margin-bottom: 8px;
      }

      .post-meta {
        display: flex;
        gap: 16px;
        font-size: 12px;
        color: #999;

        .author {
          display: flex;
          align-items: center;
          gap: 4px;
        }
      }
    }
  }
}
</style>
