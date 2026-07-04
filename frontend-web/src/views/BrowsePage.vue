<script setup>
import { ref, onMounted } from 'vue'
import { useCollectionStore } from '@/stores/collection'
import NoteCard from '@/components/NoteCard.vue'
import { useRouter } from 'vue-router'

const store = useCollectionStore()
const router = useRouter()

const categories = [
  { slug: 'all', label: '全部' },
  { slug: 'work', label: '工作项目' },
  { slug: 'industry', label: '行业资讯' },
  { slug: 'tech', label: '技术参考' },
  { slug: 'personal', label: '个人思考' },
  { slug: 'other', label: '其他' },
]

const activeCat = ref('all')
const searchQuery = ref('')

function selectCat(slug) {
  activeCat.value = slug
  store.fetchList(slug)
}

function onSearch() {
  if (!searchQuery.value.trim()) {
    store.fetchList(activeCat.value)
    return
  }
  // TODO: integrate with search API
}

onMounted(() => {
  store.fetchList()
})
</script>

<template>
  <div class="page-layout">
    <header class="page-header">
      <div class="search-box" @click="router.push('/')">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        <span>搜索我的知识库…</span>
      </div>
      <div class="cat-chips">
        <button
          v-for="cat in categories"
          :key="cat.slug"
          class="cat-chip"
          :class="{ active: activeCat === cat.slug }"
          @click="selectCat(cat.slug)"
        >{{ cat.label }}</button>
      </div>
    </header>

    <div class="note-grid">
      <router-link
        v-for="item in store.items"
        :key="item.id"
        :to="`/collection/${item.id}`"
        class="note-link"
      >
        <NoteCard :item="item" />
      </router-link>

      <div v-if="store.items.length === 0 && !store.loading" class="empty-state">
        <p class="text-sm" style="color:var(--color-ink-muted)">这里还没有收藏</p>
        <p class="text-xs mt-1" style="color:var(--color-ink-faint)">回到对话页去添加第一条吧</p>
      </div>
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
  padding: 1rem 1rem 0.75rem;
  background: var(--color-paper);
}

.search-box {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 1.25rem;
  margin-bottom: 0.75rem;
  color: var(--color-ink-faint);
  font-size: 0.875rem;
  cursor: pointer;
}

.search-box svg { width: 1.125rem; height: 1.125rem; flex-shrink: 0; }

.cat-chips {
  display: flex;
  gap: 0.5rem;
  overflow-x: auto;
}

.cat-chips::-webkit-scrollbar { display: none; }

.cat-chip {
  font-size: 0.8125rem;
  padding: 0.25rem 0.875rem;
  border-radius: 1.25rem;
  border: 1px solid var(--color-hairline);
  background: var(--color-surface);
  color: var(--color-ink-soft);
  white-space: nowrap;
  cursor: pointer;
  flex-shrink: 0;
  font-family: var(--font-sans);
}

.cat-chip.active {
  background: var(--color-ink);
  color: var(--color-surface);
  border-color: var(--color-ink);
}

.note-grid {
  flex: 1;
  overflow-y: auto;
  padding: 0.75rem 1rem 1.5rem;
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.75rem;
}

@media (min-width: 400px) {
  .note-grid { grid-template-columns: 1fr 1fr; }
}

.note-link { text-decoration: none; color: inherit; }

.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 4rem 1rem;
}
</style>
