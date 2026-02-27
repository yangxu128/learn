<template>
  <div class="practice-page">
    <el-card v-if="!started">
      <template #header>
        <span>开始练习</span>
      </template>
      <el-form :model="form" label-width="100px">
        <el-form-item label="题目数量">
          <el-input-number v-model="form.question_count" :min="5" :max="50" />
        </el-form-item>
        <el-form-item label="难度">
          <el-select v-model="form.difficulty" placeholder="全部难度" clearable>
            <el-option label="简单" :value="1" />
            <el-option label="中等" :value="2" />
            <el-option label="困难" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="startPractice" :loading="loading">
            开始练习
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card v-else>
      <template #header>
        <div class="practice-header">
          <span>练习 ({{ currentIndex + 1 }}/{{ questions.length }})</span>
          <el-button type="primary" @click="submitPractice" :loading="submitting">
            提交
          </el-button>
        </div>
      </template>
      
      <div class="question-container" v-if="currentQuestion">
        <div class="question-content">
          <el-tag>{{ questionTypeLabel(currentQuestion.question_type) }}</el-tag>
          <el-tag type="info">{{ difficultyLabel(currentQuestion.difficulty) }}</el-tag>
          <span class="score">({{ currentQuestion.score }}分)</span>
          <div class="content" v-html="currentQuestion.content"></div>
        </div>
        
        <div class="answer-section">
          <el-radio-group v-if="currentQuestion.question_type === 1" v-model="answers[currentQuestion.id]">
            <el-radio v-for="(opt, key) in currentQuestion.options" :key="key" :label="key">
              {{ key }}. {{ opt }}
            </el-radio>
          </el-radio-group>
          
          <el-checkbox-group v-else-if="currentQuestion.question_type === 2" v-model="multiAnswers[currentQuestion.id]">
            <el-checkbox v-for="(opt, key) in currentQuestion.options" :key="key" :label="key">
              {{ key }}. {{ opt }}
            </el-checkbox>
          </el-checkbox-group>
          
          <el-radio-group v-else-if="currentQuestion.question_type === 3" v-model="answers[currentQuestion.id]">
            <el-radio label="T">正确</el-radio>
            <el-radio label="F">错误</el-radio>
          </el-radio-group>
          
          <el-input v-else-if="currentQuestion.question_type === 4" v-model="answers[currentQuestion.id]" placeholder="请输入答案" />
        </div>
        
        <div class="navigation">
          <el-button @click="prevQuestion" :disabled="currentIndex === 0">上一题</el-button>
          <el-button @click="nextQuestion" :disabled="currentIndex === questions.length - 1">下一题</el-button>
        </div>
      </div>
    </el-card>

    <el-dialog v-model="showResult" title="练习结果" width="600px">
      <div class="result-content">
        <div class="score-display">
          <span class="score">{{ result?.score }}</span>
          <span class="total">/{{ result?.total_score }}</span>
        </div>
        <div class="stats">
          <span>正确: {{ result?.correct_count }}题</span>
          <span>总数: {{ result?.total_count }}题</span>
        </div>
      </div>
      <template #footer>
        <el-button type="primary" @click="resetPractice">再来一次</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { practiceApi } from '@/api/course'
import type { Question, ExamResult } from '@/types/course'

const route = useRoute()
const router = useRouter()
const loading = ref(false)
const submitting = ref(false)
const started = ref(false)
const showResult = ref(false)
const recordId = ref<number | null>(null)
const questions = ref<Question[]>([])
const currentIndex = ref(0)
const answers = ref<Record<number, string>>({})
const multiAnswers = ref<Record<number, string[]>>({})
const result = ref<ExamResult | null>(null)

const form = reactive({
  question_count: 10,
  difficulty: undefined as number | undefined,
  chapter_id: route.query.chapter_id ? Number(route.query.chapter_id) : undefined
})

const currentQuestion = computed(() => questions.value[currentIndex.value])

const questionTypeLabel = (type: number) => {
  const labels: Record<number, string> = {
    1: '单选题',
    2: '多选题',
    3: '判断题',
    4: '填空题',
    5: '简答题'
  }
  return labels[type] || '未知'
}

const difficultyLabel = (level: number) => {
  const labels: Record<number, string> = {
    1: '简单',
    2: '中等',
    3: '困难'
  }
  return labels[level] || '未知'
}

const startPractice = async () => {
  loading.value = true
  try {
    const res = await practiceApi.startPractice({
      question_count: form.question_count,
      difficulty: form.difficulty,
      chapter_id: form.chapter_id
    })
    recordId.value = res.data.record_id
    questions.value = res.data.questions
    started.value = true
  } catch (error) {
    console.error('开始练习失败', error)
  } finally {
    loading.value = false
  }
}

const prevQuestion = () => {
  if (currentIndex.value > 0) {
    currentIndex.value--
  }
}

const nextQuestion = () => {
  if (currentIndex.value < questions.value.length - 1) {
    currentIndex.value++
  }
}

const submitPractice = async () => {
  submitting.value = true
  try {
    const answerList = questions.value.map(q => ({
      question_id: q.id,
      answer: q.question_type === 2 
        ? (multiAnswers.value[q.id] || []).join(',')
        : (answers.value[q.id] || '')
    }))
    
    const res = await practiceApi.submitPractice(recordId.value!, answerList)
    result.value = res.data
    showResult.value = true
  } catch (error) {
    console.error('提交失败', error)
  } finally {
    submitting.value = false
  }
}

const resetPractice = () => {
  started.value = false
  showResult.value = false
  questions.value = []
  answers.value = {}
  multiAnswers.value = {}
  currentIndex.value = 0
  result.value = null
  recordId.value = null
}
</script>

<style scoped lang="scss">
.practice-page {
  max-width: 800px;
  margin: 0 auto;
}

.practice-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.question-container {
  .question-content {
    margin-bottom: 24px;

    .el-tag {
      margin-right: 8px;
    }

    .score {
      margin-left: 8px;
      color: #999;
    }

    .content {
      margin-top: 16px;
      font-size: 16px;
      line-height: 1.8;
    }
  }

  .answer-section {
    margin-bottom: 24px;
    padding: 16px;
    background: #f9f9f9;
    border-radius: 8px;

    .el-radio-group, .el-checkbox-group {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
  }

  .navigation {
    display: flex;
    justify-content: center;
    gap: 16px;
  }
}

.result-content {
  text-align: center;
  padding: 20px;

  .score-display {
    margin-bottom: 16px;

    .score {
      font-size: 48px;
      font-weight: bold;
      color: #409eff;
    }

    .total {
      font-size: 24px;
      color: #999;
    }
  }

  .stats {
    display: flex;
    justify-content: center;
    gap: 24px;
    color: #666;
  }
}
</style>
