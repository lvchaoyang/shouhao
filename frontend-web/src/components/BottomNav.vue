<script setup>
import { useRoute } from 'vue-router'
import { computed } from 'vue'

const route = useRoute()
const activeTab = computed(() => route.meta?.tab ?? 0)

const tabs = [
  { path: '/', icon: 'chat', label: '对话' },
  { path: '/browse', icon: 'search', label: '发现' },
  { path: '/profile', icon: 'user', label: '我的' },
]
</script>

<template>
  <nav class="bottom-nav">
    <router-link
      v-for="tab in tabs"
      :key="tab.path"
      :to="tab.path"
      class="nav-item"
      :class="{ active: activeTab === tabs.indexOf(tab) }"
    >
      <!-- 对话 icon -->
      <svg v-if="tab.icon === 'chat'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
      </svg>
      <!-- 发现 icon -->
      <svg v-else-if="tab.icon === 'search'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
        <circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
      </svg>
      <!-- 我的 icon -->
      <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>
      </svg>
      <span class="nav-label">{{ tab.label }}</span>
    </router-link>
  </nav>
</template>

<style scoped>
.bottom-nav {
  flex-shrink: 0;
  display: flex;
  justify-content: space-around;
  height: 3.5rem;
  padding-bottom: env(safe-area-inset-bottom, 0);
  background: var(--color-surface);
  border-top: 1px solid var(--color-hairline);
}

.nav-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  min-width: 3.5rem;
  min-height: 2.75rem;
  padding: 0.25rem 0.5rem;
  color: var(--color-ink-muted);
  text-decoration: none;
  transition: color 0.15s var(--ease-out-quart);
}

.nav-item.active {
  color: var(--color-accent);
}

.nav-item svg {
  width: 1.5rem;
  height: 1.5rem;
}

.nav-label {
  font-size: 0.625rem;
  font-weight: 510;
  letter-spacing: 0.02em;
}
</style>
