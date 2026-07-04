import { defineStore } from 'pinia'
import { collectionAPI } from '@/api'

export const useCollectionStore = defineStore('collection', {
  state: () => ({
    items: [],
    total: 0,
    loading: false,
    currentCategory: 'all',
    page: 1,
  }),

  actions: {
    async fetchList(category = 'all', page = 1) {
      this.loading = true
      this.currentCategory = category
      try {
        const params = { page, page_size: 20 }
        if (category !== 'all') params.category = category
        const { data } = await collectionAPI.list(params)
        this.items = page === 1 ? data.items : [...this.items, ...data.items]
        this.total = data.total
        this.page = page
      } finally {
        this.loading = false
      }
    },

    async loadMore() {
      if (this.items.length >= this.total) return
      await this.fetchList(this.currentCategory, this.page + 1)
    },
  },
})
