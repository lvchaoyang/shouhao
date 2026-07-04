<script setup>
defineProps({
  role: { type: String, required: true },     // 'user' | 'ai' | 'thinking'
  text: { type: String, default: '' },
  type: { type: String, default: 'text' },    // 'text' | 'link' | 'file'
  sources: { type: Array, default: () => [] },
  file: { type: Object, default: null },
  url: { type: String, default: '' },
})

defineEmits(['source-click'])
</script>

<template>
  <div class="msg" :class="`msg-${role}`">
    <!-- Thinking indicator -->
    <template v-if="role === 'thinking'">
      <div class="thinking-dots">
        <span></span><span></span><span></span>
      </div>
      <span class="thinking-text">正在思考…</span>
    </template>

    <!-- User message -->
    <template v-else-if="role === 'user'">
      <div class="bubble bubble-user">
        <div v-if="type === 'link'" class="flex items-center gap-1.5 text-xs opacity-70 mb-1">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101"/></svg>
          链接
        </div>
        <div v-else-if="type === 'file'" class="flex items-center gap-1.5 text-xs opacity-70 mb-1">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z"/></svg>
          {{ file?.name || '文件' }}
        </div>
        <p v-else class="text-sm">{{ text }}</p>
      </div>
    </template>

    <!-- AI message -->
    <template v-else-if="role === 'ai'">
      <div class="bubble bubble-ai">
        <p class="text-sm leading-relaxed whitespace-pre-wrap">{{ text }}</p>
      </div>

      <!-- Source citations -->
      <div v-if="sources.length" class="sources">
        <div class="sources-label">📎 引用来源 ({{ sources.length }})</div>
        <div
          v-for="(src, i) in sources"
          :key="src.id"
          class="source-card"
          @click="$emit('source-click', src)"
        >
          <div class="source-header">
            <span class="source-index">[{{ i + 1 }}]</span>
            <span class="source-title">{{ src.title }}</span>
            <span class="source-relevance">{{ Math.round(src.relevance * 100) }}%</span>
          </div>
          <div v-if="src.cited_text" class="source-excerpt">{{ src.cited_text }}</div>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
.msg {
  display: flex;
  flex-direction: column;
  animation: msgIn 0.3s var(--ease-out-expo) both;
}

@keyframes msgIn {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}

.msg-user { align-items: flex-end; }
.msg-ai   { align-items: flex-start; }
.msg-thinking { align-items: flex-start; flex-direction: row; gap: 0.5rem; padding: 0.5rem 0; color: var(--color-ink-muted); font-size: 0.875rem; }

.bubble {
  max-width: 85%;
  padding: 0.75rem 1rem;
  font-size: 0.875rem;
  line-height: 1.6;
}

.bubble-user {
  background: var(--color-accent);
  color: #fff;
  border-radius: 1.25rem 1.25rem 0.375rem 1.25rem;
  box-shadow: 0 1px 3px rgba(28, 25, 23, 0.08);
}

.bubble-ai {
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 1.25rem 1.25rem 1.25rem 0.375rem;
  box-shadow: 0 1px 2px rgba(28, 25, 23, 0.04);
}

/* Thinking */
.thinking-dots { display: flex; gap: 3px; }
.thinking-dots span {
  width: 5px; height: 5px;
  background: var(--color-accent-soft);
  border-radius: 50%;
  animation: dotPulse 1.4s var(--ease-in-out) infinite;
}
.thinking-dots span:nth-child(2) { animation-delay: 0.2s; }
.thinking-dots span:nth-child(3) { animation-delay: 0.4s; }

@keyframes dotPulse {
  0%, 60%, 100% { opacity: 0.3; transform: scale(0.8); }
  30% { opacity: 1; transform: scale(1); }
}

/* Sources */
.sources {
  margin-top: 0.5rem;
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 0.875rem;
  padding: 0.625rem;
  width: 100%;
  max-width: 85%;
}

.sources-label {
  font-size: 0.75rem;
  color: var(--color-ink-muted);
  margin-bottom: 0.5rem;
}

.source-card {
  padding: 0.5rem 0.625rem;
  border-radius: 0.5rem;
  cursor: pointer;
  transition: background 0.15s var(--ease-out-quart);
}

.source-card:not(:last-child) { margin-bottom: 0.25rem; }
.source-card:active { background: var(--color-accent-surface); }

.source-header {
  display: flex;
  align-items: center;
  gap: 0.375rem;
}

.source-index { font-size: 0.75rem; color: var(--color-accent); font-weight: 590; }
.source-title { font-size: 0.8125rem; font-weight: 510; color: var(--color-ink); flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.source-relevance { font-size: 0.6875rem; color: var(--color-ink-faint); }

.source-excerpt {
  font-size: 0.75rem;
  color: var(--color-ink-muted);
  margin-top: 0.25rem;
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
