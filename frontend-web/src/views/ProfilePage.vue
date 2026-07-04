<script setup>
import { ref, onMounted } from 'vue'
import { userAPI } from '@/api'

const stats = ref({ total: 0, weekly: 0, streak: 0 })
const profile = ref({ nickname: '加载中…', plan: 'free' })

onMounted(async () => {
  try {
    const [statsRes, profileRes] = await Promise.all([
      userAPI.getStats(),
      userAPI.getProfile(),
    ])
    stats.value = statsRes.data
    profile.value = profileRes.data
  } catch {
    // Offline / mock
    stats.value = { total: 47, weekly: 3, streak: 12 }
    profile.value = { nickname: '小周', plan: 'free', days_used: 47 }
  }
})
</script>

<template>
  <div class="page-layout">
    <header class="page-header">
      <h1 class="text-lg font-semibold text-center w-full">我的</h1>
    </header>

    <main class="profile-body">
      <!-- Avatar -->
      <div class="avatar-area">
        <div class="avatar">{{ profile.nickname?.charAt(0) || '?' }}</div>
        <div>
          <h2 class="text-lg font-semibold">{{ profile.nickname }}</h2>
          <p class="text-sm" style="color:var(--color-ink-muted)">
            {{ profile.plan === 'pro' ? 'Pro 会员' : '免费版' }} · 已用 {{ profile.days_used || 0 }} 天
          </p>
        </div>
      </div>

      <!-- Stats -->
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-value">{{ stats.total }}</div>
          <div class="stat-label">总收藏</div>
        </div>
        <div class="stat-card">
          <div class="stat-value" style="color:var(--color-success)">{{ stats.weekly }}</div>
          <div class="stat-label">本周新增</div>
        </div>
        <div class="stat-card">
          <div class="stat-value" style="color:var(--color-accent)">{{ stats.streak }}</div>
          <div class="stat-label">连续天数</div>
        </div>
      </div>

      <!-- Menu -->
      <div class="menu-section">
        <div class="menu-label">内容</div>
        <div class="menu-list">
          <router-link to="/browse" class="menu-item">
            <span>所有收藏</span>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><polyline points="9 18 15 12 9 6"/></svg>
          </router-link>
          <div class="menu-item">
            <span>标签管理</span>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><polyline points="9 18 15 12 9 6"/></svg>
          </div>
        </div>
      </div>

      <div class="menu-section">
        <div class="menu-label">设置</div>
        <div class="menu-list">
          <div class="menu-item"><span>账号安全</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><polyline points="9 18 15 12 9 6"/></svg></div>
          <div class="menu-item"><span>关于收好</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><polyline points="9 18 15 12 9 6"/></svg></div>
        </div>
      </div>
    </main>
  </div>
</template>

<style scoped>
.page-layout {
  display: flex;
  flex-direction: column;
  height: 100%;
  flex: 1;
}

.page-header {
  flex-shrink: 0;
  padding: 0.75rem 1rem;
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-hairline);
}

.profile-body {
  flex: 1;
  overflow-y: auto;
  padding: 1.25rem 1rem 2rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.avatar-area {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.avatar {
  width: 3.5rem; height: 3.5rem;
  border-radius: 50%;
  background: var(--color-accent-surface);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.25rem;
  font-weight: 590;
  color: var(--color-accent);
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.75rem;
}

.stat-card {
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 0.875rem;
  padding: 1rem;
  text-align: center;
}

.stat-value { font-size: 1.5rem; font-weight: 680; }
.stat-label { font-size: 0.75rem; color: var(--color-ink-muted); margin-top: 0.25rem; }

.menu-section { display: flex; flex-direction: column; }

.menu-label {
  font-size: 0.6875rem;
  font-weight: 510;
  color: var(--color-ink-muted);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  margin-bottom: 0.5rem;
  padding: 0 0.25rem;
}

.menu-list {
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 0.875rem;
  overflow: hidden;
}

.menu-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem;
  font-size: 0.875rem;
  color: var(--color-ink);
  cursor: pointer;
  text-decoration: none;
}

.menu-item:not(:last-child) { border-bottom: 1px solid var(--color-hairline); }
.menu-item:active { background: var(--color-warm-bg); }
.menu-item svg { width: 1rem; height: 1rem; color: var(--color-ink-faint); }
</style>
