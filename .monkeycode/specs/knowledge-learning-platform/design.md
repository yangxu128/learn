# 知识学习交流平台

Feature Name: knowledge-learning-platform
Updated: 2026-02-27

## Description

知识学习交流平台是一个全栈Web应用，提供内容管理、在线学习、练习测试、模拟考试和用户管理功能。系统采用前后端分离架构，前端使用Vue 3 + Element Plus，后端使用Python FastAPI + SQLite。

## Architecture

### 系统架构图

```mermaid
graph TD
    subgraph "Frontend Layer"
        A[Vue 3 Application]
        B[Element Plus UI]
        C[Pinia Store]
        D[Vue Router]
    end

    subgraph "API Gateway"
        E[FastAPI Server]
        F[JWT Authentication]
        G[Rate Limiter]
    end

    subgraph "Service Layer"
        H[User Service]
        I[Course Service]
        J[Content Service]
        K[Exercise Service]
        L[Exam Service]
        M[Discussion Service]
    end

    subgraph "Data Layer"
        N[(SQLite Database)]
        P[File Storage]
    end

    A --> E
    B --> A
    C --> A
    D --> A
    E --> F
    F --> G
    G --> H
    G --> I
    G --> J
    G --> K
    G --> L
    G --> M
    H --> N
    I --> N
    J --> N
    J --> P
    K --> N
    L --> N
    M --> N
```

### 技术栈

| 层级 | 技术选型 | 说明 |
|------|----------|------|
| 前端框架 | Vue 3 + TypeScript | 响应式框架，组合式API |
| UI组件库 | Element Plus | 企业级组件库 |
| 状态管理 | Pinia | Vue 3推荐的状态管理 |
| 路由 | Vue Router 4 | 单页应用路由 |
| HTTP客户端 | Axios | HTTP请求库 |
| 后端框架 | FastAPI | Python高性能Web框架 |
| ORM | SQLAlchemy | Python ORM框架 |
| 数据库 | SQLite 3 | 轻量级嵌入式数据库 |
| 数据验证 | Pydantic | 数据模型验证 |
| 文件存储 | 本地存储 | 课程内容文件 |
| 认证 | JWT | 无状态认证 |

## Components and Interfaces

### 前端组件结构

```
src/
├── views/                    # 页面组件
│   ├── auth/                 # 认证相关页面
│   │   ├── Login.vue
│   │   └── Register.vue
│   ├── course/               # 课程相关页面
│   │   ├── CourseList.vue
│   │   ├── CourseDetail.vue
│   │   └── CourseLearn.vue
│   ├── exercise/             # 练习相关页面
│   │   ├── ExerciseList.vue
│   │   └── ExercisePractice.vue
│   ├── exam/                 # 考试相关页面
│   │   ├── ExamList.vue
│   │   ├── ExamDetail.vue
│   │   └── ExamTaking.vue
│   ├── discussion/           # 交流区页面
│   │   ├── QuestionList.vue
│   │   └── QuestionDetail.vue
│   └── admin/                # 管理后台页面
│       ├── UserManage.vue
│       ├── CourseManage.vue
│       ├── ContentManage.vue
│       ├── QuestionBank.vue
│       └── ExamPaperManage.vue
├── components/               # 可复用组件
│   ├── layout/               # 布局组件
│   │   ├── AppHeader.vue
│   │   ├── AppSidebar.vue
│   │   └── AppFooter.vue
│   ├── course/               # 课程组件
│   │   ├── CourseCard.vue
│   │   └── ChapterList.vue
│   ├── exercise/             # 练习组件
│   │   ├── QuestionDisplay.vue
│   │   └── AnswerResult.vue
│   └── common/               # 通用组件
│       ├── Pagination.vue
│       ├── SearchBar.vue
│       └── FileUpload.vue
├── stores/                   # Pinia状态管理
│   ├── user.ts
│   ├── course.ts
│   ├── exercise.ts
│   └── exam.ts
├── api/                      # API接口封装
│   ├── auth.ts
│   ├── course.ts
│   ├── exercise.ts
│   ├── exam.ts
│   └── discussion.ts
├── router/                   # 路由配置
│   └── index.ts
├── utils/                    # 工具函数
│   ├── request.ts            # Axios封装
│   ├── auth.ts               # 认证工具
│   └── validators.ts         # 表单验证
└── types/                    # TypeScript类型定义
    ├── user.ts
    ├── course.ts
    ├── exercise.ts
    └── exam.ts
```

### 后端组件结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI应用入口
│   ├── config.py               # 配置文件
│   ├── database.py             # 数据库连接
│   ├── models/                 # SQLAlchemy数据模型
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── course.py
│   │   ├── chapter.py
│   │   ├── content.py
│   │   ├── question.py
│   │   ├── exam_paper.py
│   │   ├── exam_record.py
│   │   └── discussion.py
│   ├── schemas/                # Pydantic数据模式
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── course.py
│   │   ├── exercise.py
│   │   └── exam.py
│   ├── routers/                # API路由
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── courses.py
│   │   ├── chapters.py
│   │   ├── contents.py
│   │   ├── questions.py
│   │   ├── exercises.py
│   │   ├── exams.py
│   │   └── discussions.py
│   ├── services/               # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── user_service.py
│   │   ├── course_service.py
│   │   ├── content_service.py
│   │   ├── question_service.py
│   │   ├── exercise_service.py
│   │   ├── exam_service.py
│   │   └── discussion_service.py
│   ├── utils/                  # 工具函数
│   │   ├── __init__.py
│   │   ├── jwt_handler.py
│   │   ├── password_handler.py
│   │   └── file_handler.py
│   └── middlewares/            # 中间件
│       ├── __init__.py
│       ├── auth_middleware.py
│       └── rate_limit_middleware.py
├── uploads/                    # 上传文件目录
├── data/                       # SQLite数据库目录
│   └── app.db
├── tests/                      # 测试文件
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_courses.py
│   └── test_exams.py
├── requirements.txt            # Python依赖
└── alembic/                    # 数据库迁移
    └── versions/
```

### API接口设计

#### 认证接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/auth/register | 用户注册 |
| POST | /api/auth/login | 用户登录 |
| POST | /api/auth/logout | 用户登出 |
| POST | /api/auth/refresh | 刷新Token |
| POST | /api/auth/forgot-password | 忘记密码 |
| POST | /api/auth/reset-password | 重置密码 |

#### 用户接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/users | 获取用户列表（管理员） |
| GET | /api/users/:id | 获取用户详情 |
| PUT | /api/users/:id | 更新用户信息 |
| DELETE | /api/users/:id | 删除用户（管理员） |
| PUT | /api/users/:id/password | 修改密码 |
| PUT | /api/users/:id/role | 分配角色（管理员） |

#### 课程接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/courses | 获取课程列表 |
| GET | /api/courses/:id | 获取课程详情 |
| POST | /api/courses | 创建课程 |
| PUT | /api/courses/:id | 更新课程 |
| DELETE | /api/courses/:id | 删除课程 |
| PUT | /api/courses/:id/publish | 发布课程 |
| PUT | /api/courses/:id/unpublish | 下架课程 |

#### 章节接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/courses/:courseId/chapters | 获取章节列表 |
| POST | /api/courses/:courseId/chapters | 创建章节 |
| PUT | /api/chapters/:id | 更新章节 |
| DELETE | /api/chapters/:id | 删除章节 |
| PUT | /api/chapters/:id/order | 调整章节顺序 |

#### 内容接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/contents | 创建内容 |
| PUT | /api/contents/:id | 更新内容 |
| DELETE | /api/contents/:id | 删除内容 |
| POST | /api/contents/upload | 上传文件 |
| PUT | /api/contents/:id/audit | 审核内容 |

#### 题库接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/questions | 获取题目列表 |
| GET | /api/questions/:id | 获取题目详情 |
| POST | /api/questions | 创建题目 |
| PUT | /api/questions/:id | 更新题目 |
| DELETE | /api/questions/:id | 删除题目 |
| POST | /api/questions/import | 批量导入题目 |

#### 练习接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/exercises/start | 开始练习 |
| GET | /api/exercises/:id | 获取练习详情 |
| POST | /api/exercises/:id/submit | 提交答案 |
| POST | /api/exercises/:id/finish | 完成练习 |
| GET | /api/exercises/history | 练习历史 |

#### 考试接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/exams | 获取考试列表 |
| GET | /api/exams/:id | 获取考试详情 |
| POST | /api/exams | 创建试卷 |
| PUT | /api/exams/:id | 更新试卷 |
| DELETE | /api/exams/:id | 删除试卷 |
| POST | /api/exams/:id/start | 开始考试 |
| POST | /api/exams/:id/submit | 提交试卷 |
| GET | /api/exams/:id/result | 获取考试成绩 |

#### 交流区接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/discussions | 获取问题列表 |
| GET | /api/discussions/:id | 获取问题详情 |
| POST | /api/discussions | 发布问题 |
| POST | /api/discussions/:id/answers | 回答问题 |
| PUT | /api/answers/:id/adopt | 采纳答案 |

#### 图文发布接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/posts | 获取图文列表 |
| GET | /api/posts/:id | 获取图文详情 |
| POST | /api/posts | 创建图文 |
| PUT | /api/posts/:id | 更新图文 |
| DELETE | /api/posts/:id | 删除图文 |
| POST | /api/posts/:id/like | 点赞图文 |
| DELETE | /api/posts/:id/like | 取消点赞 |
| POST | /api/posts/:id/favorite | 收藏图文 |
| DELETE | /api/posts/:id/favorite | 取消收藏 |

#### 评论接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/posts/:postId/comments | 获取评论列表 |
| POST | /api/posts/:postId/comments | 发表评论 |
| DELETE | /api/comments/:id | 删除评论 |
| POST | /api/comments/:id/like | 点赞评论 |
| DELETE | /api/comments/:id/like | 取消点赞 |

#### 用户关注接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/users/:id/follow | 关注用户 |
| DELETE | /api/users/:id/follow | 取消关注 |
| GET | /api/users/:id/followers | 获取粉丝列表 |
| GET | /api/users/:id/following | 获取关注列表 |
| GET | /api/users/:id/posts | 获取用户图文 |

#### 消息通知接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/notifications | 获取通知列表 |
| PUT | /api/notifications/:id/read | 标记已读 |
| PUT | /api/notifications/read-all | 全部标记已读 |
| GET | /api/notifications/unread-count | 获取未读数量 |

## Data Models

### ER图

```mermaid
erDiagram
    users ||--o{ learning_records : has
    users ||--o{ exam_records : has
    users ||--o{ discussions : creates
    users ||--o{ answers : writes
    users ||--o{ posts : publishes
    users ||--o{ comments : writes
    users ||--o{ likes : gives
    users ||--o{ favorites : has
    users ||--o{ follows : follows
    users ||--o{ notifications : receives
    users }o--|| roles : has

    courses ||--o{ chapters : contains
    courses ||--o{ learning_records : tracks
    courses }o--|| users : teaches

    chapters ||--o{ contents : contains
    chapters ||--o{ questions : relates

    exam_papers ||--o{ exam_records : generates
    exam_papers }o--o{ questions : contains

    questions }o--o{ knowledge_points : tagged

    discussions ||--o{ answers : has
    discussions }o--|| courses : relates

    posts ||--o{ comments : has
    posts ||--o{ likes : receives
    posts ||--o{ favorites : receives
    posts }o--|| users : authored

    comments ||--o{ likes : receives
    comments }o--o{ comments : replies

    users {
        bigint id PK
        string username UK
        string email UK
        string phone UK
        string password_hash
        string nickname
        string avatar
        string bio
        bigint role_id FK
        tinyint status
        int follower_count
        int following_count
        int post_count
        datetime created_at
        datetime updated_at
    }

    roles {
        bigint id PK
        string name UK
        string code UK
        json permissions
        datetime created_at
    }

    courses {
        bigint id PK
        string title
        text description
        string cover_image
        bigint teacher_id FK
        tinyint status
        int student_count
        datetime created_at
        datetime updated_at
    }

    chapters {
        bigint id PK
        bigint course_id FK
        string title
        text description
        int sort_order
        datetime created_at
    }

    contents {
        bigint id PK
        bigint chapter_id FK
        string title
        tinyint type
        text content
        string file_url
        int duration
        tinyint status
        datetime created_at
    }

    questions {
        bigint id PK
        bigint chapter_id FK
        tinyint type
        text content
        json options
        text answer
        text analysis
        int score
        tinyint difficulty
        string knowledge_tags
        tinyint status
        datetime created_at
    }

    exam_papers {
        bigint id PK
        string title
        text description
        int duration
        int total_score
        int pass_score
        int max_attempts
        json question_config
        datetime start_time
        datetime end_time
        tinyint status
        datetime created_at
    }

    exam_records {
        bigint id PK
        bigint user_id FK
        bigint exam_paper_id FK
        json answers
        int score
        tinyint status
        datetime started_at
        datetime submitted_at
    }

    learning_records {
        bigint id PK
        bigint user_id FK
        bigint course_id FK
        bigint chapter_id FK
        int progress
        int duration
        datetime last_learned_at
    }

    discussions {
        bigint id PK
        bigint user_id FK
        bigint course_id FK
        string title
        text content
        tinyint status
        int view_count
        int answer_count
        datetime created_at
    }

    answers {
        bigint id PK
        bigint discussion_id FK
        bigint user_id FK
        text content
        tinyint is_adopted
        int like_count
        datetime created_at
    }

    posts {
        bigint id PK
        bigint user_id FK
        string title
        text content
        string cover_image
        string summary
        tinyint status
        int view_count
        int like_count
        int comment_count
        int favorite_count
        datetime created_at
        datetime updated_at
    }

    comments {
        bigint id PK
        bigint post_id FK
        bigint user_id FK
        bigint parent_id FK
        text content
        int like_count
        datetime created_at
    }

    likes {
        bigint id PK
        bigint user_id FK
        bigint likeable_id FK
        string likeable_type
        datetime created_at
    }

    favorites {
        bigint id PK
        bigint user_id FK
        bigint post_id FK
        datetime created_at
    }

    follows {
        bigint id PK
        bigint follower_id FK
        bigint following_id FK
        datetime created_at
    }

    notifications {
        bigint id PK
        bigint user_id FK
        string type
        string title
        text content
        bigint related_id
        string related_type
        tinyint is_read
        datetime created_at
    }

    knowledge_points {
        bigint id PK
        string name
        string description
        bigint parent_id FK
    }
```

### 核心数据表设计

#### users 用户表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| username | VARCHAR(50) | UNIQUE, NOT NULL | 用户名 |
| email | VARCHAR(100) | UNIQUE | 邮箱 |
| phone | VARCHAR(20) | UNIQUE | 手机号 |
| password_hash | VARCHAR(255) | NOT NULL | 密码哈希 |
| nickname | VARCHAR(50) | | 昵称 |
| avatar | VARCHAR(255) | | 头像URL |
| role_id | INTEGER | FK, DEFAULT 3 | 角色ID |
| status | INTEGER | DEFAULT 1 | 状态：0禁用，1启用 |
| login_fail_count | INTEGER | DEFAULT 0 | 登录失败次数 |
| lock_until | DATETIME | | 账户锁定截止时间 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

#### courses 课程表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| title | VARCHAR(200) | NOT NULL | 课程标题 |
| description | TEXT | | 课程描述 |
| cover_image | VARCHAR(255) | | 封面图片 |
| teacher_id | INTEGER | FK | 讲师ID |
| category_id | INTEGER | FK | 分类ID |
| status | INTEGER | DEFAULT 0 | 状态：0草稿，1已发布，2已下架 |
| student_count | INTEGER | DEFAULT 0 | 学员数量 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

#### questions 题目表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| chapter_id | INTEGER | FK | 关联章节ID |
| type | INTEGER | NOT NULL | 类型：1单选，2多选，3判断，4填空，5简答 |
| content | TEXT | NOT NULL | 题目内容 |
| options | TEXT | | 选项（JSON格式） |
| answer | TEXT | NOT NULL | 正确答案 |
| analysis | TEXT | | 答案解析 |
| score | INTEGER | DEFAULT 1 | 分值 |
| difficulty | INTEGER | DEFAULT 1 | 难度：1简单，2中等，3困难 |
| knowledge_tags | VARCHAR(255) | | 知识点标签（逗号分隔） |
| status | INTEGER | DEFAULT 1 | 状态：0禁用，1启用 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### posts 图文表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| user_id | INTEGER | FK, NOT NULL | 作者ID |
| title | VARCHAR(200) | NOT NULL | 图文标题 |
| content | TEXT | NOT NULL | 图文内容（富文本HTML） |
| cover_image | VARCHAR(255) | | 封面图片 |
| summary | VARCHAR(500) | | 摘要 |
| status | INTEGER | DEFAULT 0 | 状态：0草稿，1已发布，2已删除 |
| view_count | INTEGER | DEFAULT 0 | 浏览量 |
| like_count | INTEGER | DEFAULT 0 | 点赞数 |
| comment_count | INTEGER | DEFAULT 0 | 评论数 |
| favorite_count | INTEGER | DEFAULT 0 | 收藏数 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

#### comments 评论表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| post_id | INTEGER | FK, NOT NULL | 图文ID |
| user_id | INTEGER | FK, NOT NULL | 评论者ID |
| parent_id | INTEGER | FK | 父评论ID（用于回复） |
| content | TEXT | NOT NULL | 评论内容 |
| like_count | INTEGER | DEFAULT 0 | 点赞数 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### likes 点赞表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| user_id | INTEGER | FK, NOT NULL | 用户ID |
| likeable_id | INTEGER | NOT NULL | 关联对象ID |
| likeable_type | VARCHAR(50) | NOT NULL | 关联对象类型：post, comment |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### favorites 收藏表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| user_id | INTEGER | FK, NOT NULL | 用户ID |
| post_id | INTEGER | FK, NOT NULL | 图文ID |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### follows 关注表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| follower_id | INTEGER | FK, NOT NULL | 关注者ID |
| following_id | INTEGER | FK, NOT NULL | 被关注者ID |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

#### notifications 通知表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTOINCREMENT | 主键 |
| user_id | INTEGER | FK, NOT NULL | 接收者ID |
| type | VARCHAR(50) | NOT NULL | 通知类型：comment, like, follow |
| title | VARCHAR(200) | NOT NULL | 通知标题 |
| content | TEXT | | 通知内容 |
| related_id | INTEGER | | 关联对象ID |
| related_type | VARCHAR(50) | | 关联对象类型 |
| is_read | INTEGER | DEFAULT 0 | 是否已读：0未读，1已读 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

## Correctness Properties

### 数据一致性

1. 用户角色必须存在于roles表中
2. 课程必须关联有效的讲师（用户）
3. 章节必须关联有效的课程
4. 内容必须关联有效的章节
5. 考试记录的分数必须在0到试卷总分之间
6. 学习进度必须在0到100之间
7. 评论必须关联有效的图文
8. 点赞的关联对象必须存在
9. 关注关系不能是用户自己关注自己

### 业务约束

1. 用户名、邮箱、手机号全局唯一
2. 课程下的章节顺序必须唯一
3. 试卷总分必须等于所有题目分值之和
4. 用户考试次数不能超过试卷设置的最大次数
5. 已开始的考试不能重复开始
6. 被试卷使用的题目不能删除
7. 同一用户对同一图文/评论只能点赞一次
8. 同一用户对同一图文只能收藏一次
9. 同一用户之间只能存在一条关注关系

### 状态转换

#### 课程状态

```mermaid
stateDiagram-v2
    [*] --> Draft: 创建课程
    Draft --> Published: 发布
    Published --> Unpublished: 下架
    Unpublished --> Published: 重新发布
    Draft --> [*]: 删除
    Unpublished --> [*]: 删除
```

#### 考试记录状态

```mermaid
stateDiagram-v2
    [*] --> NotStarted: 创建记录
    NotStarted --> InProgress: 开始考试
    InProgress --> Submitted: 提交试卷
    InProgress --> Submitted: 时间到自动提交
    Submitted --> [*]
```

## Error Handling

### 错误码定义

| 错误码 | 说明 |
|--------|------|
| 1001 | 用户名已存在 |
| 1002 | 邮箱已存在 |
| 1003 | 手机号已存在 |
| 1004 | 用户名或密码错误 |
| 1005 | 账户已被锁定 |
| 1006 | Token无效或已过期 |
| 2001 | 课程不存在 |
| 2002 | 课程未发布 |
| 2003 | 无权限访问课程 |
| 3001 | 考试未开始 |
| 3002 | 考试已结束 |
| 3003 | 考试次数已用完 |
| 3004 | 考试进行中 |
| 4001 | 文件类型不支持 |
| 4002 | 文件大小超限 |
| 5001 | 权限不足 |

### 错误响应格式

```json
{
  "code": 1004,
  "message": "用户名或密码错误",
  "data": null
}
```

### 异常处理策略

1. **参数验证错误**: 返回400状态码，附带详细错误信息
2. **认证授权错误**: 返回401/403状态码
3. **业务逻辑错误**: 返回200状态码，响应体中包含错误码
4. **系统错误**: 返回500状态码，记录详细日志，返回友好提示

## Test Strategy

### 单元测试

- 覆盖所有Service层的业务逻辑
- 测试用例覆盖正常流程和边界情况
- 使用pytest作为测试框架
- 目标覆盖率：80%以上

### 集成测试

- 测试API接口的正确性
- 测试数据库操作的正确性
- 使用pytest + httpx进行API测试
- 每个接口至少包含：成功用例、失败用例、权限用例

### E2E测试

- 测试关键业务流程
- 包括：注册登录流程、课程学习流程、考试流程
- 使用Playwright进行自动化测试

### 性能测试

- 使用locust进行压力测试
- 测试场景：1000并发用户访问课程列表
- 目标：响应时间<1s，错误率<1%

## References

[^1]: Vue 3 Documentation - https://vuejs.org/
[^2]: Element Plus Documentation - https://element-plus.org/
[^3]: FastAPI Documentation - https://fastapi.tiangolo.com/
[^4]: SQLAlchemy Documentation - https://docs.sqlalchemy.org/
[^5]: Pydantic Documentation - https://docs.pydantic.dev/
