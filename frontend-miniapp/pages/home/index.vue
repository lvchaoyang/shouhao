<template>
  <view class="page">
    <!-- Header -->
    <view class="header">
      <text class="header-title">收好</text>
      <navigator url="/pages/browse/index" class="header-link">全部收藏 →</navigator>
    </view>

    <!-- Chat messages -->
    <scroll-view class="messages" scroll-y :scroll-into-view="scrollTo">
      <view v-if="messages.length === 0" class="welcome">
        <view class="welcome-icon">💬</view>
        <view class="welcome-title">丢过来，我帮你收好</view>
        <view class="welcome-sub">链接、文字、文件，发给我就能自动整理。也可以直接问我问题，帮你翻笔记。</view>
        <view class="welcome-hints">
          <text class="hint-chip" @tap="quickSend('收藏一个链接')">🔗 收藏链接</text>
          <text class="hint-chip" @tap="quickSend('搜索设计灵感')">🔍 搜索笔记</text>
          <text class="hint-chip" @tap="quickSend('记一段文字')">📝 记笔记</text>
        </view>
      </view>

      <!-- Message bubbles -->
      <view v-for="msg in messages" :key="msg.id" :id="'msg-' + msg.id" class="msg-row" :class="msg.role">
        <view v-if="msg.role === 'thinking'" class="thinking">正在思考…</view>
        <view v-else-if="msg.role === 'user'" class="bubble bubble-user">{{ msg.text }}</view>
        <view v-else class="bubble-ai-wrap">
          <view class="bubble bubble-ai">{{ msg.text }}</view>
          <!-- Sources -->
          <view v-if="msg.sources && msg.sources.length" class="sources">
            <view v-for="(src, i) in msg.sources" :key="src.id" class="source-card" @tap="openSource(src)">
              <text class="source-idx">[{{ i + 1 }}]</text>
              <text class="source-title">{{ src.title }}</text>
            </view>
          </view>
        </view>
      </view>

      <view id="bottom-anchor"></view>
    </scroll-view>

    <!-- Input -->
    <view class="input-area">
      <view class="input-row">
        <input
          v-model="inputText"
          class="input-field"
          placeholder="粘贴链接、问问题、写想法…"
          :disabled="loading"
          @confirm="send"
        />
        <button v-if="inputText" class="send-btn" @tap="send" :disabled="loading">↑</button>
        <button v-else class="input-btn" @tap="startVoice">🎤</button>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      messages: [],
      inputText: '',
      loading: false,
      scrollTo: '',
    }
  },
  methods: {
    quickSend(text) {
      this.inputText = text
      this.send()
    },
    async send() {
      const text = this.inputText.trim()
      if (!text) return
      this.inputText = ''

      this.messages.push({ id: Date.now(), role: 'user', text })
      this.messages.push({ id: Date.now() + 1, role: 'thinking' })
      this.scrollTo = 'bottom-anchor'
      this.loading = true

      // TODO: call /v1/ask API
      setTimeout(() => {
        this.messages = this.messages.filter(m => m.role !== 'thinking')
        this.messages.push({
          id: Date.now() + 2,
          role: 'ai',
          text: '这是 RAG 问答的模拟响应。实际部署后会基于你的知识库生成答案。',
          sources: [
            { id: '1', title: '本周竞品动态汇总', collection_url: '/pages/detail/index?id=1' },
          ],
        })
        this.scrollTo = 'bottom-anchor'
        this.loading = false
      }, 1500)
    },
    openSource(src) {
      if (src.collection_url) {
        uni.navigateTo({ url: src.collection_url })
      }
    },
    startVoice() {
      // TODO: uni.getRecorderManager()
      uni.showToast({ title: '语音功能开发中', icon: 'none' })
    },
  },
}
</script>

<style scoped>
.page { display: flex; flex-direction: column; height: 100vh; background: var(--color-paper); }

.header { display: flex; align-items: center; justify-content: space-between; padding: 12px 16px; background: var(--color-surface); border-bottom: 1px solid var(--color-hairline); }
.header-title { font-size: 18px; font-weight: 600; }
.header-link { font-size: 12px; color: var(--color-accent); background: var(--color-accent-surface); padding: 4px 12px; border-radius: 16px; }

.messages { flex: 1; padding: 12px 16px; }
.welcome { text-align: center; padding: 40px 12px; }
.welcome-icon { font-size: 48px; margin-bottom: 12px; }
.welcome-title { font-size: 20px; font-weight: 600; margin-bottom: 8px; }
.welcome-sub { font-size: 14px; color: var(--color-ink-muted); line-height: 1.6; max-width: 280px; margin: 0 auto; }
.welcome-hints { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin-top: 20px; }
.hint-chip { font-size: 14px; padding: 8px 16px; background: var(--color-surface); border: 1px solid var(--color-hairline); border-radius: 20px; color: var(--color-ink-muted); }

.msg-row { margin-bottom: 16px; display: flex; }
.msg-row.user { justify-content: flex-end; }
.msg-row.ai { justify-content: flex-start; flex-direction: column; }

.bubble { max-width: 80%; padding: 10px 14px; font-size: 14px; line-height: 1.6; border-radius: 16px; }
.bubble-user { background: var(--color-accent); color: #fff; border-bottom-right-radius: 4px; }
.bubble-ai { background: var(--color-surface); border: 1px solid var(--color-hairline); border-bottom-left-radius: 4px; }

.thinking { font-size: 14px; color: var(--color-ink-muted); padding: 8px 0; }

.sources { margin-top: 8px; background: var(--color-surface); border: 1px solid var(--color-hairline); border-radius: 12px; padding: 8px; }
.source-card { display: flex; align-items: center; gap: 6px; padding: 6px 8px; border-radius: 8px; }
.source-card:active { background: var(--color-accent-surface); }
.source-idx { font-size: 12px; color: var(--color-accent); font-weight: 600; }
.source-title { font-size: 13px; color: var(--color-ink); flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

.input-area { padding: 8px 12px; padding-bottom: max(8px, env(safe-area-inset-bottom)); background: var(--color-surface); border-top: 1px solid var(--color-hairline); }
.input-row { display: flex; align-items: center; gap: 8px; background: #F5F0EB; border-radius: 24px; padding: 4px 4px 4px 14px; }
.input-field { flex: 1; height: 36px; font-size: 14px; border: none; background: transparent; }
.send-btn { width: 32px; height: 32px; border-radius: 50%; background: var(--color-accent); color: #fff; border: none; font-size: 16px; line-height: 32px; text-align: center; padding: 0; }
.input-btn { width: 32px; height: 32px; border-radius: 50%; background: transparent; border: none; font-size: 18px; line-height: 32px; text-align: center; padding: 0; }
</style>
