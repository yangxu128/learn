<template>
  <el-container class="layout">
    <el-header class="header">
      <div class="header-content">
        <div class="logo" @click="$router.push('/')">
          知识学习交流平台
        </div>
        <el-menu mode="horizontal" :ellipsis="false" router class="nav-menu">
          <el-menu-item index="/">首页</el-menu-item>
          <el-menu-item index="/posts">图文</el-menu-item>
        </el-menu>
        <div class="user-actions">
          <template v-if="userStore.user">
            <el-badge :value="unreadCount" :hidden="unreadCount === 0" class="notification-badge">
              <el-button :icon="Bell" circle @click="$router.push('/notifications')" />
            </el-badge>
            <el-dropdown>
              <div class="user-info">
                <el-avatar :size="32" :src="userStore.user.avatar">
                  {{ userStore.user.nickname?.charAt(0) || userStore.user.username.charAt(0) }}
                </el-avatar>
                <span class="username">{{ userStore.user.nickname || userStore.user.username }}</span>
              </div>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="$router.push(`/user/${userStore.user.id}`)">
                    个人主页
                  </el-dropdown-item>
                  <el-dropdown-item @click="$router.push('/favorites')">
                    我的收藏
                  </el-dropdown-item>
                  <el-dropdown-item divided @click="handleLogout">
                    退出登录
                  </el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button type="primary" @click="$router.push('/login')">登录</el-button>
            <el-button @click="$router.push('/register')">注册</el-button>
          </template>
        </div>
      </div>
    </el-header>
    <el-main class="main">
      <router-view />
    </el-main>
    <el-footer class="footer">
      <p>知识学习交流平台 &copy; 2026</p>
    </el-footer>
  </el-container>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { Bell } from '@element-plus/icons-vue'
import { useUserStore } from '@/stores/user'
import { notificationApi } from '@/api/notification'

const router = useRouter()
const userStore = useUserStore()
const unreadCount = ref(0)

const fetchUnreadCount = async () => {
  if (userStore.user) {
    try {
      const res = await notificationApi.getUnreadCount()
      unreadCount.value = res.data.unread_count
    } catch (error) {
      console.error('获取未读消息数失败', error)
    }
  }
}

const handleLogout = () => {
  userStore.logout()
  router.push('/')
}

onMounted(() => {
  fetchUnreadCount()
})
</script>

<style scoped lang="scss">
.layout {
  min-height: 100vh;
}

.header {
  background: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 0;

  .header-content {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    align-items: center;
    height: 60px;
    padding: 0 20px;
  }

  .logo {
    font-size: 20px;
    font-weight: bold;
    color: #409eff;
    cursor: pointer;
    margin-right: 40px;
  }

  .nav-menu {
    flex: 1;
    border-bottom: none;
  }

  .user-actions {
    display: flex;
    align-items: center;
    gap: 12px;

    .notification-badge {
      margin-right: 8px;
    }

    .user-info {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;

      .username {
        font-size: 14px;
      }
    }
  }
}

.main {
  padding: 20px;
  background: #f5f7fa;
}

.footer {
  background: #fff;
  text-align: center;
  color: #999;
  font-size: 14px;
  height: 60px;
  line-height: 60px;
  padding: 0;
}
</style>
