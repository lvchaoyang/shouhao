import axios from 'axios'

const api = axios.create({
  baseURL: '/v1',
  timeout: 30000,
  headers: { 'Content-Type': 'application/json' },
})

// Request interceptor — attach JWT
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Response interceptor — handle 401
api.interceptors.response.use(
  (res) => res,
  async (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('access_token')
      window.location.hash = '#/landing'
    }
    return Promise.reject(err)
  },
)

// ---- Auth ----
export const authAPI = {
  sendCode: (phone) => api.post('/auth/send-code', { phone }),
  login: (phone, code) => api.post('/auth/login', { phone, code }),
  wxLogin: (code) => api.post('/auth/wx-login', { code }),
  refresh: () => api.post('/auth/refresh'),
  logout: () => api.post('/auth/logout'),
}

// ---- Ingest ----
export const ingestAPI = {
  submitLink: (url, note) => api.post('/ingest/link', { url, note }),
  submitText: (content) => api.post('/ingest/text', { content }),
  uploadFile: (formData) => api.post('/ingest/file', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  getStatus: (taskId) => api.get(`/ingest/${taskId}/status`),
}

// ---- Collections ----
export const collectionAPI = {
  list: (params) => api.get('/collections', { params }),
  get: (id) => api.get(`/collections/${id}`),
  update: (id, data) => api.patch(`/collections/${id}`, data),
  delete: (id) => api.delete(`/collections/${id}`),
  search: (q, topK = 10) => api.get('/search', { params: { q, top_k: topK } }),
  ask: (question, topK = 5, mode = 'generate') => api.post('/ask', { question, top_k: topK, mode }),
  export: (id, format = 'markdown') => api.post(`/collections/${id}/export`, { format }),
}

// ---- User ----
export const userAPI = {
  getProfile: () => api.get('/user/profile'),
  updateProfile: (data) => api.patch('/user/profile', data),
  getStats: () => api.get('/user/stats'),
  getQuota: () => api.get('/user/quota'),
}

// ---- Payment ----
export const paymentAPI = {
  createOrder: (planType) => api.post('/payment/order', { plan_type: planType }),
  getSubscription: () => api.get('/payment/subscription'),
  cancel: () => api.post('/payment/cancel'),
}

export default api
