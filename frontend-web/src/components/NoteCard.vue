<script setup>
defineProps({
  item: { type: Object, required: true },
})
</script>

<template>
  <div class="note-card">
    <div class="card-type">{{ item.source_type === 'link' ? '链接' : item.source_type === 'file' ? '文件' : item.source_type === 'voice' ? '语音' : '笔记' }}</div>
    <div class="card-title">{{ item.title }}</div>
    <div v-if="item.ai_summary" class="card-excerpt">{{ item.ai_summary }}</div>
    <div class="card-footer">
      <span class="card-tag">{{ item.category?.name || item.ai_category || '未分类' }}</span>
      <span class="card-date">{{ item.created_at ? new Date(item.created_at).toLocaleDateString('zh-CN') : '' }}</span>
    </div>
  </div>
</template>

<style scoped>
.note-card {
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 0.875rem;
  padding: 1rem;
  cursor: pointer;
  transition: all 0.15s var(--ease-out-quart);
}

.note-card:active {
  transform: scale(0.98);
  background: var(--color-warm-bg);
}

.card-type {
  font-size: 0.6875rem;
  color: var(--color-ink-muted);
  font-weight: 510;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  margin-bottom: 0.375rem;
}

.card-title {
  font-size: 0.875rem;
  font-weight: 590;
  color: var(--color-ink);
  line-height: 1.35;
  margin-bottom: 0.375rem;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-excerpt {
  font-size: 0.75rem;
  color: var(--color-ink-soft);
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  margin-bottom: 0.5rem;
}

.card-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.card-tag {
  font-size: 0.625rem;
  padding: 0.125rem 0.5rem;
  background: var(--color-accent-surface);
  color: var(--color-accent);
  border-radius: 0.25rem;
  font-weight: 510;
}

.card-date {
  font-size: 0.625rem;
  color: var(--color-ink-faint);
}
</style>
