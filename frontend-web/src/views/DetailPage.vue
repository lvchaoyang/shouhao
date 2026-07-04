<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { collectionAPI } from '@/api'

const route = useRoute()
const router = useRouter()
const item = ref(null)

onMounted(async () => {
  const id = route.params.id
  try {
    const { data } = await collectionAPI.get(id)
    item.value = data
  } catch {
    router.push('/browse')
  }
})
</script>

<template>
  <div class="page-layout">
    <header class="detail-header">
      <button class="back-btn" @click="router.back()">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M15 19l-7-7 7-7"/></svg>
      </button>
      <h1 class="detail-title">{{ item?.title || '加载中…' }}</h1>
    </header>

    <main v-if="item" class="detail-body">
      <!-- Source link -->
      <a v-if="item.source_url" :href="item.source_url" target="_blank" class="source-link">
        {{ item.source_type === 'link' ? '查看原文' : '下载文件' }}
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
      </a>

      <!-- AI Summary -->
      <div v-if="item.ai_summary" class="summary-box">
        <div class="summary-label">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
          AI 生成摘要
        </div>
        <p class="summary-text">{{ item.ai_summary }}</p>
      </div>

      <!-- Tags & Category -->
      <div class="meta-row">
        <span class="meta-tag" style="background:var(--color-accent-surface);color:var(--color-accent)">
          {{ item.category?.name || item.ai_category || '未分类' }}
        </span>
        <span v-for="tag in (item.ai_tags || [])" :key="tag" class="meta-tag">
          #{{ tag }}
        </span>
        <span class="meta-date">{{ item.created_at ? new Date(item.created_at).toLocaleDateString('zh-CN') : '' }}</span>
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

.detail-header {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-hairline);
}

.back-btn {
  width: 2rem; height: 2rem;
  border-radius: 0.5rem;
  border: none;
  background: transparent;
  color: var(--color-ink-muted);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.back-btn svg { width: 1.25rem; height: 1.25rem; }

.detail-title {
  font-size: 0.9375rem;
  font-weight: 590;
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.detail-body {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.source-link {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  font-size: 0.875rem;
  font-weight: 510;
  padding: 0.625rem 1rem;
  background: var(--color-accent-surface);
  color: var(--color-accent);
  border-radius: 0.625rem;
  text-decoration: none;
  width: fit-content;
}

.source-link svg { width: 0.875rem; height: 0.875rem; }

.summary-box {
  background: var(--color-success-bg);
  border: 1px solid #A7F3D0;
  border-radius: 0.875rem;
  padding: 1rem;
}

.summary-label {
  display: flex;
  align-items: center;
  gap: 0.375rem;
  font-size: 0.75rem;
  font-weight: 510;
  color: var(--color-success);
  margin-bottom: 0.5rem;
}

.summary-label svg { width: 1rem; height: 1rem; }

.summary-text {
  font-size: 0.875rem;
  color: var(--color-ink-soft);
  line-height: 1.65;
}

.meta-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem;
}

.meta-tag {
  font-size: 0.75rem;
  padding: 0.25rem 0.625rem;
  background: var(--color-warm-bg);
  color: var(--color-ink-soft);
  border-radius: 0.375rem;
}

.meta-date {
  font-size: 0.75rem;
  color: var(--color-ink-faint);
  margin-left: auto;
}
</style>
