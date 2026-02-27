<template>
  <div class="post-edit-page">
    <el-card>
      <template #header>
        <h2>{{ isEdit ? '编辑图文' : '发布图文' }}</h2>
      </template>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="80px">
        <el-form-item label="标题" prop="title">
          <el-input v-model="form.title" placeholder="请输入标题" maxlength="200" show-word-limit />
        </el-form-item>
        <el-form-item label="封面">
          <el-input v-model="form.cover_image" placeholder="请输入封面图片URL（选填）" />
        </el-form-item>
        <el-form-item label="摘要">
          <el-input v-model="form.summary" type="textarea" :rows="2" placeholder="请输入摘要（选填，不填将自动截取内容前200字）" maxlength="500" show-word-limit />
        </el-form-item>
        <el-form-item label="内容" prop="content">
          <el-input v-model="form.content" type="textarea" :rows="15" placeholder="请输入内容（支持HTML格式）" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            {{ isEdit ? '保存' : '发布' }}
          </el-button>
          <el-button @click="$router.back()">取消</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { postApi } from '@/api/post'

const route = useRoute()
const router = useRouter()
const formRef = ref<FormInstance>()
const loading = ref(false)

const isEdit = computed(() => !!route.params.id)

const form = reactive({
  title: '',
  content: '',
  cover_image: '',
  summary: ''
})

const rules: FormRules = {
  title: [
    { required: true, message: '请输入标题', trigger: 'blur' },
    { max: 200, message: '标题不能超过200个字符', trigger: 'blur' }
  ],
  content: [
    { required: true, message: '请输入内容', trigger: 'blur' }
  ]
}

const fetchPost = async () => {
  if (!isEdit.value) return
  try {
    const res = await postApi.getPost(Number(route.params.id))
    form.title = res.data.title
    form.content = res.data.content
    form.cover_image = res.data.cover_image || ''
    form.summary = res.data.summary || ''
  } catch (error) {
    console.error('获取图文失败', error)
    router.push('/posts')
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value?.validate()
  if (!valid) return

  loading.value = true
  try {
    if (isEdit.value) {
      await postApi.updatePost(Number(route.params.id), form)
      ElMessage.success('保存成功')
    } else {
      const res = await postApi.createPost(form)
      ElMessage.success('发布成功')
      router.push(`/posts/${res.data.id}`)
      return
    }
    router.push(`/posts/${route.params.id}`)
  } catch (error) {
    console.error('提交失败', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchPost()
})
</script>

<style scoped lang="scss">
.post-edit-page {
  max-width: 900px;
  margin: 0 auto;

  h2 {
    margin: 0;
  }
}
</style>
