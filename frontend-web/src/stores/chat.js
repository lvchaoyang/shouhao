import { defineStore } from 'pinia'
import { collectionAPI } from '@/api'

export const useChatStore = defineStore('chat', {
  state: () => ({
    messages: [],
    loading: false,
  }),

  actions: {
    addUserMessage(text, type = 'text', extra = {}) {
      this.messages.push({ role: 'user', text, type, ...extra, id: Date.now() })
    },

    addThinkingMessage() {
      const id = Date.now()
      this.messages.push({ role: 'thinking', id })
      return id
    },

    removeThinking(id) {
      this.messages = this.messages.filter(m => m.id !== id)
    },

    addAIMessage(text, extra = {}) {
      this.messages.push({ role: 'ai', text, ...extra, id: Date.now() })
    },

    async sendMessage(text) {
      this.addUserMessage(text)
      const thinkingId = this.addThinkingMessage()
      this.loading = true

      try {
        const { data } = await collectionAPI.ask(text)
        this.removeThinking(thinkingId)
        this.addAIMessage(data.answer, { sources: data.sources })
      } catch (err) {
        this.removeThinking(thinkingId)
        this.addAIMessage('抱歉，出了点问题，请稍后重试。')
      } finally {
        this.loading = false
      }
    },
  },
})
