<template>
  <div class="course-list-page">
    <el-card>
      <template #header>
        <div class="header">
          <span>课程列表</span>
        </div>
      </template>
      <div class="course-grid" v-loading="loading">
        <div v-for="course in courses" :key="course.id" class="course-card" @click="goToCourse(course.id)">
          <img v-if="course.cover_image" :src="course.cover_image" class="cover" />
          <div class="course-content">
            <h3>{{ course.title }}</h3>
            <p class="description">{{ course.description }}</p>
            <div class="meta">
              <span class="teacher">
                <el-avatar :size="24" :src="course.teacher?.avatar">
                  {{ course.teacher?.nickname?.charAt(0) || course.teacher?.username?.charAt(0) }}
                </el-avatar>
                {{ course.teacher?.nickname || course.teacher?.username }}
              </span>
              <span>{{ course.student_count }} 学员</span>
            </div>
          </div>
        </div>
        <el-empty v-if="!loading && courses.length === 0" description="暂无课程" />
      </div>
      <el-pagination
        v-model:current-page="page"
        :page-size="pageSize"
        :total="total"
        layout="prev, pager, next"
        @current-change="fetchCourses"
        class="pagination"
      />
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { courseApi } from '@/api/course'
import type { Course } from '@/types/course'

const router = useRouter()
const loading = ref(false)
const courses = ref<Course[]>([])
const page = ref(1)
const pageSize = ref(12)
const total = ref(0)

const fetchCourses = async () => {
  loading.value = true
  try {
    const res = await courseApi.getCourses({ page: page.value, page_size: pageSize.value, status: 1 })
    courses.value = res.data.items
    total.value = res.data.total
  } catch (error) {
    console.error('获取课程列表失败', error)
  } finally {
    loading.value = false
  }
}

const goToCourse = (id: number) => {
  router.push(`/courses/${id}`)
}

onMounted(() => {
  fetchCourses()
})
</script>

<style scoped lang="scss">
.course-list-page {
  max-width: 1200px;
  margin: 0 auto;
}

.header {
  font-size: 18px;
  font-weight: bold;
}

.course-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
  min-height: 200px;
}

.course-card {
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;

  &:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
  }

  .cover {
    width: 100%;
    height: 160px;
    object-fit: cover;
  }

  .course-content {
    padding: 16px;

    h3 {
      margin: 0 0 8px 0;
      font-size: 16px;
      font-weight: 600;
    }

    .description {
      color: #666;
      font-size: 14px;
      line-height: 1.5;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
      margin-bottom: 12px;
    }

    .meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12px;
      color: #999;

      .teacher {
        display: flex;
        align-items: center;
        gap: 4px;
      }
    }
  }
}

.pagination {
  margin-top: 20px;
  justify-content: center;
}
</style>
