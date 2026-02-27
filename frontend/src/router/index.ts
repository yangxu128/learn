import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      component: () => import('@/views/Layout.vue'),
      children: [
        {
          path: '',
          name: 'Home',
          component: () => import('@/views/Home.vue')
        },
        {
          path: 'posts',
          name: 'PostList',
          component: () => import('@/views/posts/PostList.vue')
        },
        {
          path: 'posts/:id',
          name: 'PostDetail',
          component: () => import('@/views/posts/PostDetail.vue')
        },
        {
          path: 'posts/create',
          name: 'PostCreate',
          component: () => import('@/views/posts/PostEdit.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'posts/:id/edit',
          name: 'PostEdit',
          component: () => import('@/views/posts/PostEdit.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'user/:id',
          name: 'UserProfile',
          component: () => import('@/views/user/UserProfile.vue')
        },
        {
          path: 'notifications',
          name: 'Notifications',
          component: () => import('@/views/user/Notifications.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'favorites',
          name: 'Favorites',
          component: () => import('@/views/user/Favorites.vue'),
          meta: { requiresAuth: true }
        }
      ]
    },
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/auth/Login.vue')
    },
    {
      path: '/register',
      name: 'Register',
      component: () => import('@/views/auth/Register.vue')
    }
  ]
})

router.beforeEach(async (to, from, next) => {
  const userStore = useUserStore()
  
  if (userStore.token && !userStore.user) {
    await userStore.fetchCurrentUser()
  }
  
  if (to.meta.requiresAuth && !userStore.user) {
    next({ name: 'Login', query: { redirect: to.fullPath } })
  } else {
    next()
  }
})

export default router
