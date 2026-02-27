<template>
  <div class="course-detail-page">
    <el-card v-loading="loading">
      <template v-if="course">
        <div class="course-header">
          <img v-if="course.cover_image" :src="course.cover_image" class="cover" />
          <div class="info">
            <h1>{{ course.title }}</h1>
            <p class="description">{{ course.description }}</p>
            <div class="meta">
              <span class="teacher">
                <el-avatar :size="32" :src="course.teacher?.avatar">
                  {{ course.teacher?.nickname?.charAt(0) || course.teacher?.username?.charAt(0) }}
                </el-avatar>
                {{ course.teacher?.nickname || course.teacher?.username }}
              </span>
              <span>{{ course.student_count }} 学员</span>
              <span>{{ course.chapter_count }} 章节</span>
            </div>
          </div>
        </div>

        <el-divider />

        <div class="chapters-section">
          <h3>课程大纲</h3>
          <el-collapse v-if="chapters.length > 0">
            <el-collapse-item v-for="chapter in chapters" :key="chapter.id" :title="chapter.title">
              <div class="chapter-content">
                <p>{{ chapter.description }}</p>
                <div class="chapter-meta">
                  <el-tag>内容数: {{ chapter.content_count }}</el-tag>
                  <el-button type="primary" size="small" @click="startPractice(chapter.id)">
                    开始练习
                  </el-button>
                </div>
              </div>
            </el-collapse-item>
          </el-collapse>
          <el-empty v-else description="暂无章节" />
        </div>
      </template>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { courseApi } from '@/api/course'
import type { Course, Chapter } from '@/types/course'

const route = useRoute()
const router = useRouter()
const loading = ref(false)
const course = ref<Course | null>(null)
const chapters = ref<Chapter[]>([])

const fetchCourse = async () => {
  loading.value = true
  try {
    const res = await courseApi.getCourse(Number(route.params.id))
    course.value = res.data
    const chaptersRes = await courseApi.getChapters(Number(route.params.id))
    chapters.value = chaptersRes.data
  } catch (error) {
    console.error('获取课程详情失败', error)
  } finally {
    loading.value = false
  }
}

const startPractice = (chapterId: number) => {
  router.push({ name: 'Practice', query: { chapter_id: chapterId } })
}

onMounted(() => {
  fetchCourse()
})
</script>

<style scoped lang="scss">
.course-detail-page {
  max-width: 900px;
  margin: 0 auto;
}

.course-header {
  display: flex;
  gap: 24px;

  .cover {
    width: 300px;
    height: 200px;
    object-fit: cover;
    border-radius: 8px;
  }

  .info {
    flex: 1;

    h1 {
      margin: 0 0 12px 0;
    }

    .description {
      color: #666;
      line-height: 1.6;
      margin-bottom: 16px;
    }

    .meta {
      display: flex;
      gap: 24px;
      align-items: center;
      color: #999;

      .teacher {
        display: flex;
        align-items: center;
        gap: 8px;
      }
    }
  }
}

.chapters-section {
  h3 {
    margin-bottom: 16px;
  }

  .chapter-content {
    .chapter-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 12px;
    }
  }
}
</style>
