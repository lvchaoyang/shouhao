<script setup>
const props = defineProps({
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '粘贴链接、问问题、写想法…' },
  loading: { type: Boolean, default: false },
})

const emit = defineEmits(['update:modelValue', 'send', 'attach', 'voice'])

function onInput(e) {
  emit('update:modelValue', e.target.value)
  // Auto-resize
  e.target.style.height = 'auto'
  e.target.style.height = Math.min(e.target.scrollHeight, 120) + 'px'
}

function onKeydown(e) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault()
    if (props.modelValue.trim()) emit('send')
  }
}
</script>

<template>
  <div class="input-area">
    <div class="input-row">
      <button class="input-btn" @click="$emit('attach')" title="上传文件">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13"/></svg>
      </button>
      <textarea
        :value="modelValue"
        @input="onInput"
        @keydown="onKeydown"
        :placeholder="placeholder"
        rows="1"
        class="input-field"
      ></textarea>
      <button v-if="!modelValue.trim()" class="input-btn" @click="$emit('voice')" title="语音输入">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z"/></svg>
      </button>
      <button
        v-else
        class="send-btn"
        :disabled="loading"
        @click="$emit('send')"
        title="发送"
      >
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="19" x2="12" y2="5"/><polyline points="5 12 12 5 19 12"/></svg>
      </button>
    </div>
  </div>
</template>

<style scoped>
.input-area {
  padding: 0.75rem 1rem;
  padding-bottom: max(0.75rem, env(safe-area-inset-bottom, 0));
  background: var(--color-surface);
  border-top: 1px solid var(--color-hairline);
}

.input-row {
  display: flex;
  align-items: flex-end;
  gap: 0.5rem;
  background: var(--color-warm-bg);
  border: 1.5px solid var(--color-hairline);
  border-radius: 1.75rem;
  padding: 0.25rem 0.25rem 0.25rem 1rem;
  transition: border-color 0.15s var(--ease-out-quart), box-shadow 0.15s var(--ease-out-quart);
}

.input-row:focus-within {
  border-color: var(--color-accent-muted);
  box-shadow: 0 0 0 3px rgba(217, 119, 6, 0.08);
}

.input-field {
  flex: 1;
  border: none;
  background: transparent;
  font-family: var(--font-sans);
  font-size: 0.875rem;
  line-height: 1.5;
  color: var(--color-ink);
  resize: none;
  padding: 0.5rem 0;
  max-height: 6rem;
  min-height: 1.25rem;
  outline: none;
}

.input-field::placeholder { color: var(--color-ink-faint); }

.input-btn {
  width: 2.25rem; height: 2.25rem;
  border-radius: 50%;
  border: none;
  background: transparent;
  color: var(--color-ink-muted);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  flex-shrink: 0;
}

.input-btn svg { width: 1.25rem; height: 1.25rem; }
.input-btn:active { background: var(--color-divider); }

.send-btn {
  width: 2.25rem; height: 2.25rem;
  border-radius: 50%;
  border: none;
  background: var(--color-accent);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  flex-shrink: 0;
  transition: transform 0.15s var(--ease-out-quart), background 0.15s var(--ease-out-quart);
}

.send-btn svg { width: 1rem; height: 1rem; }
.send-btn:active { transform: scale(0.92); background: var(--color-accent-dark); }
.send-btn:disabled { opacity: 0.4; }
</style>
