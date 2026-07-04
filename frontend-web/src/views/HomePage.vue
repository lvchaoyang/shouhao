<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { useChatStore } from '@/stores/chat'
import { useCollectionStore } from '@/stores/collection'
import ChatBubble from '@/components/ChatBubble.vue'
import ChatInput from '@/components/ChatInput.vue'
import { useRouter } from 'vue-router'

const chat = useChatStore()
const collection = useCollectionStore()
const router = useRouter()

const input = ref('')
const messagesEl = ref(null)

function scrollToBottom() {
  nextTick(() => {
    if (messagesEl.value) {
      messagesEl.value.scrollTop = messagesEl.value.scrollHeight
    }
  })
}

async function send() {
  const text = input.value.trim()
  if (!text) return
  input.value = ''
  scrollToBottom()
  await chat.sendMessage(text)
  scrollToBottom()
}

function onSourceClick(source) {
  if (source.collection_url) {
    router.push(source.collection_url)
  }
}

onMounted(async () => {
  await collection.fetchList()
})
</script>

<template>
  <div class="page-layout">
    <!-- Header -->
    <header class="page-header">
      <h1 class="text-lg font-semibold">收好</h1>
      <router-link to="/browse" class="text-xs font-medium px-3 py-1.5 rounded-full" style="background:var(--color-accent-surface);color:var(--color-accent)">
        全部收藏 →
      </router-link>
    </header>

    <div class="chat-body">
      <!-- Messages -->
      <div class="messages" ref="messagesEl">
        <!-- Welcome -->
        <div v-if="chat.messages.length === 0" class="welcome">
          <div class="welcome-icon">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
            </svg>
          </div>
          <div class="welcome-title">丢过来，我帮你收好</div>
          <div class="welcome-sub">链接、文字、文件，发给我就能自动整理。<br>也可以直接问我"上次那个设计灵感"，帮你找出来。</div>
          <div class="welcome-hints">
            <span class="hint-chip" @click="input = '收藏一个链接'; send()">🔗 收藏链接</span>
            <span class="hint-chip" @click="input = '搜索设计灵感'; send()">🔍 搜索笔记</span>
            <span class="hint-chip" @click="input = '记一段文字'; send()">📝 记笔记</span>
          </div>
        </div>

        <!-- Chat bubbles -->
        <template v-for="msg in chat.messages" :key="msg.id">
          <ChatBubble
            v-bind="msg"
            @source-click="onSourceClick"
          />
        </template>
      </div>

      <!-- Recent notes -->
      <div v-if="collection.items.length" class="recent-section">
        <div class="section-label">最近收藏</div>
        <div class="recent-scroll">
          <div
            v-for="item in collection.items.slice(0, 5)"
            :key="item.id"
            class="recent-card"
            @click="router.push(`/collection/${item.id}`)"
          >
            <div class="recent-type">{{ item.source_type === 'link' ? '链接' : '笔记' }}</div>
            <div class="recent-title">{{ item.title }}</div>
            <div class="recent-meta">{{ item.category?.name || item.ai_category || '未分类' }}</div>
          </div>
        </div>
      </div>

      <!-- Input -->
      <ChatInput
        v-model="input"
        :loading="chat.loading"
        @send="send"
        @attach="() => {}"
        @voice="() => {}"
      />
    </div>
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
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.75rem 1rem;
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-hairline);
}

.chat-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.messages {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

/* Welcome */
.welcome {
  text-align: center;
  padding: 2rem 1rem;
}

.welcome-icon {
  width: 3.5rem; height: 3.5rem;
  margin: 0 auto 1rem;
  background: var(--color-accent-surface);
  border-radius: 1.75rem;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--color-accent);
}

.welcome-title {
  font-size: 1.25rem;
  font-weight: 590;
  margin-bottom: 0.5rem;
}

.welcome-sub {
  font-size: 0.875rem;
  color: var(--color-ink-soft);
  line-height: 1.65;
  max-width: 18rem;
  margin: 0 auto;
}

.welcome-hints {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  justify-content: center;
  margin-top: 1.5rem;
}

.hint-chip {
  font-size: 0.875rem;
  padding: 0.5rem 1rem;
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 1.25rem;
  color: var(--color-ink-soft);
  cursor: pointer;
  white-space: nowrap;
}

.hint-chip:active {
  background: var(--color-accent-surface);
  border-color: var(--color-accent-muted);
  color: var(--color-accent);
}

/* Recent notes */
.recent-section {
  flex-shrink: 0;
  padding: 0 1rem 0.5rem;
}

.section-label {
  font-size: 0.6875rem;
  font-weight: 510;
  color: var(--color-ink-muted);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  margin-bottom: 0.5rem;
}

.recent-scroll {
  display: flex;
  gap: 0.625rem;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
}

.recent-scroll::-webkit-scrollbar { height: 0; }

.recent-card {
  flex-shrink: 0;
  width: 9rem;
  padding: 0.75rem;
  background: var(--color-warm-bg);
  border-radius: 0.75rem;
  cursor: pointer;
  scroll-snap-align: start;
  transition: background 0.15s var(--ease-out-quart);
}

.recent-card:active { background: var(--color-divider); }

.recent-type { font-size: 0.625rem; color: var(--color-ink-muted); margin-bottom: 0.25rem; }
.recent-title { font-size: 0.8125rem; font-weight: 510; color: var(--color-ink); line-height: 1.35; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.recent-meta { font-size: 0.625rem; color: var(--color-ink-faint); margin-top: 0.25rem; }
</style>
