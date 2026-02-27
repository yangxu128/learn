<template>
  <div class="user-profile-page">
    <el-card v-loading="loading">
      <template v-if="user">
        <div class="user-header">
          <el-avatar :size="80" :src="user.avatar">
            {{ user.nickname?.charAt(0) || user.username?.charAt(0) }}
          </el-avatar>
          <div class="user-info">
            <h2>{{ user.nickname || user.username }}</h2>
            <p class="bio">{{ user.bio || '这个人很懒，什么都没写...' }}</p>
            <div class="stats">
              <span><strong>{{ user.post_count }}</strong> 图文</span>
              <span><strong>{{ user.follower_count }}</strong> 粉丝</span>
              <span><strong>{{ user.following_count }}</strong> 关注</span>
            </div>
            <div class="actions" v-if="userStore.user && userStore.user.id !== user.id">
              <el-button :type="user.is_following ? 'default' : 'primary'" @click="handleFollow">
                {{ user.is_following ? '取消关注' : '关注' }}
              </el-button>
            </div>
          </div>
        </div>

        <el-divider />

        <el-tabs v-model="activeTab">
          <el-tab-pane label="图文" name="posts">
            <div class="post-list" v-loading="postsLoading">
              <div v-for="post in posts" :key="post.id" class="post-item" @click="$router.push(`/posts/${post.id}`)">
                <h4>{{ post.title }}</h4>
                <p>{{ post.summary }}</p>
                <div class="meta">
                  <span>{{ formatDate(post.created_at) }}</span>
                  <span><el-icon><View /></el-icon> {{ post.view_count }}</span>
                  <span><el-icon><Star /></el-icon> {{ post.like_count }}</span>
                </div>
              </div>
              <el-empty v-if="!postsLoading && posts.length === 0" description="暂无图文" />
            </div>
          </el-tab-pane>
          <el-tab-pane label="粉丝" name="followers">
            <div class="user-list" v-loading="followersLoading">
              <div v-for="u in followers" :key="u.id" class="user-item" @click="$router.push(`/user/${u.id}`)">
                <el-avatar :size="40" :src="u.avatar">
                  {{ u.nickname?.charAt(0) || u.username?.charAt(0) }}
                </el-avatar>
                <div class="info">
                  <span class="name">{{ u.nickname || u.username }}</span>
                  <span class="bio">{{ u.bio || '这个人很懒，什么都没写...' }}</span>
                </div>
              </div>
              <el-empty v-if="!followersLoading && followers.length === 0" description="暂无粉丝" />
            </div>
          </el-tab-pane>
          <el-tab-pane label="关注" name="following">
            <div class="user-list" v-loading="followingLoading">
              <div v-for="u in following" :key="u.id" class="user-item" @click="$router.push(`/user/${u.id}`)">
                <el-avatar :size="40" :src="u.avatar">
                  {{ u.nickname?.charAt(0) || u.username?.charAt(0) }}
                </el-avatar>
                <div class="info">
                  <span class="name">{{ u.nickname || u.username }}</span>
                  <span class="bio">{{ u.bio || '这个人很懒，什么都没写...' }}</span>
                </div>
              </div>
              <el-empty v-if="!followingLoading && following.length === 0" description="暂无关注" />
            </div>
          </el-tab-pane>
        </el-tabs>
      </template>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { View, Star } from '@element-plus/icons-vue'
import { userApi } from '@/api/user'
import { postApi } from '@/api/post'
import { useUserStore } from '@/stores/user'
import type { User, UserProfile } from '@/types/user'
import type { Post } from '@/types/post'

const route = useRoute()
const userStore = useUserStore()
const loading = ref(false)
const postsLoading = ref(false)
const followersLoading = ref(false)
const followingLoading = ref(false)
const user = ref<UserProfile | null>(null)
const posts = ref<Post[]>([])
const followers = ref<any[]>([])
const following = ref<any[]>([])
const activeTab = ref('posts')

const fetchUser = async () => {
  loading.value = true
  try {
    const res = await userApi.getUserProfile(Number(route.params.id))
    user.value = res.data
    fetchPosts()
  } catch (error) {
    console.error('获取用户信息失败', error)
  } finally {
    loading.value = false
  }
}

const fetchPosts = async () => {
  postsLoading.value = true
  try {
    const res = await userApi.getUserPosts(Number(route.params.id), { page: 1, page_size: 10 })
    posts.value = res.data.items
  } catch (error) {
    console.error('获取图文失败', error)
  } finally {
    postsLoading.value = false
  }
}

const fetchFollowers = async () => {
  followersLoading.value = true
  try {
    const res = await userApi.getFollowers(Number(route.params.id), { page: 1, page_size: 20 })
    followers.value = res.data.items
  } catch (error) {
    console.error('获取粉丝失败', error)
  } finally {
    followersLoading.value = false
  }
}

const fetchFollowing = async () => {
  followingLoading.value = true
  try {
    const res = await userApi.getFollowing(Number(route.params.id), { page: 1, page_size: 20 })
    following.value = res.data.items
  } catch (error) {
    console.error('获取关注失败', error)
  } finally {
    followingLoading.value = false
  }
}

const handleFollow = async () => {
  if (!user.value) return
  try {
    const res = await userApi.followUser(user.value.id)
    user.value.is_following = res.data.following
    user.value.follower_count = res.data.follower_count
  } catch (error) {
    console.error('关注失败', error)
  }
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('zh-CN')
}

watch(activeTab, (tab) => {
  if (tab === 'followers' && followers.value.length === 0) {
    fetchFollowers()
  } else if (tab === 'following' && following.value.length === 0) {
    fetchFollowing()
  }
})

watch(() => route.params.id, () => {
  fetchUser()
})

onMounted(() => {
  fetchUser()
})
</script>

<style scoped lang="scss">
.user-profile-page {
  max-width: 900px;
  margin: 0 auto;
}

.user-header {
  display: flex;
  gap: 24px;

  .user-info {
    flex: 1;

    h2 {
      margin: 0 0 8px 0;
    }

    .bio {
      color: #666;
      margin-bottom: 16px;
    }

    .stats {
      display: flex;
      gap: 24px;
      margin-bottom: 16px;

      span {
        color: #666;

        strong {
          color: #333;
          font-size: 18px;
          margin-right: 4px;
        }
      }
    }
  }
}

.post-list {
  .post-item {
    padding: 16px;
    border-bottom: 1px solid #eee;
    cursor: pointer;

    &:hover {
      background-color: #f9f9f9;
    }

    h4 {
      margin: 0 0 8px 0;
    }

    p {
      color: #666;
      font-size: 14px;
      margin-bottom: 8px;
    }

    .meta {
      display: flex;
      gap: 16px;
      font-size: 12px;
      color: #999;

      span {
        display: flex;
        align-items: center;
        gap: 4px;
      }
    }
  }
}

.user-list {
  .user-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px;
    border-bottom: 1px solid #eee;
    cursor: pointer;

    &:hover {
      background-color: #f9f9f9;
    }

    .info {
      .name {
        font-weight: 600;
        display: block;
      }

      .bio {
        font-size: 12px;
        color: #999;
      }
    }
  }
}
</style>
