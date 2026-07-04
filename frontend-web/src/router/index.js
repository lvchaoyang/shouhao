import { createRouter, createWebHashHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('@/views/HomePage.vue'),
    meta: { title: '对话', tab: 0 },
  },
  {
    path: '/browse',
    name: 'browse',
    component: () => import('@/views/BrowsePage.vue'),
    meta: { title: '发现', tab: 1 },
  },
  {
    path: '/collection/:id',
    name: 'collection-detail',
    component: () => import('@/views/DetailPage.vue'),
    meta: { title: '收藏详情', tab: -1 },
  },
  {
    path: '/profile',
    name: 'profile',
    component: () => import('@/views/ProfilePage.vue'),
    meta: { title: '我的', tab: 2 },
  },
  {
    path: '/landing',
    name: 'landing',
    component: () => import('@/views/LandingPage.vue'),
    meta: { title: '收好', tab: -1 },
  },
]

const router = createRouter({
  history: createWebHashHistory(),
  routes,
})

export default router
