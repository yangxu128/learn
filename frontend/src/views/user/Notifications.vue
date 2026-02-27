<template>
  <div class="notifications-page">
    <el-card>
      <template #header>
        <div class="header">
          <span>消息通知</span>
          <el-button type="primary" text @click="handleMarkAllRead" :disabled="unreadCount === 0">
            全部标记已读
          </el-button>
        </div>
      </template>
      <div class="notification-list" v-loading="loading">
        <div
          v-for="item in notifications"
          :key="item.id"
          class="notification-item"
          :class="{ unread: item.is_read === 0 }"
        >
          <div class="notification-content">
            <div class="notification-title">{{ item.title }}</div>
            <div class="notification-text">{{ item.content }}</div>
            <div class="notification-time">{{ formatDate(item.created_at) }}</div>
          </div>
          <el-button v-if="item.is_read === 0" text size="small" @click="handleMarkRead(item.id)">
            标记已读
          </el-button>
        </div>
        <el-empty v-if="!loading && notifications.length === 0" description="暂无通知" />
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { notificationApi } from '@/api/notification'
import type { Notification } from '@/types/social'

const loading = ref(false)
const notifications = ref<Notification[]>([])
const unreadCount = ref(0)

const fetchNotifications = async () => {
  loading.value = true
  try {
    const res = await notificationApi.getNotifications({ page: 1, page_size: 50 })
    notifications.value = res.data.items
    unreadCount.value = res.data.unread_count
  } catch (error) {
    console.error('获取通知失败', error)
  } finally {
    loading.value = false
  }
}

const handleMarkRead = async (id: number) => {
  try {
    await notificationApi.markAsRead(id)
    const item = notifications.value.find(n => n.id === id)
    if (item) {
      item.is_read = 1
      unreadCount.value--
    }
  } catch (error) {
    console.error('标记已读失败', error)
  }
}

const handleMarkAllRead = async () => {
  try {
    await notificationApi.markAllAsRead()
    notifications.value.forEach(n => n.is_read = 1)
    unreadCount.value = 0
  } catch (error) {
    console.error('全部标记已读失败', error)
  }
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleString('zh-CN')
}

onMounted(() => {
  fetchNotifications()
})
</script>

<style scoped lang="scss">
.notifications-page {
  max-width: 800px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.notification-list {
  .notification-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px;
    border-bottom: 1px solid #eee;

    &.unread {
      background-color: #f0f9ff;
    }

    &:last-child {
      border-bottom: none;
    }

    .notification-content {
      .notification-title {
        font-weight: 600;
        margin-bottom: 4px;
      }

      .notification-text {
        color: #666;
        font-size: 14px;
        margin-bottom: 4px;
      }

      .notification-time {
        font-size: 12px;
        color: #999;
      }
    }
  }
}
</style>
