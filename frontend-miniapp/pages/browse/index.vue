<template>
  <view class="page">
    <view class="header">
      <view class="search-box" @tap="goHome">
        <text class="search-icon">🔍</text>
        <text class="search-placeholder">搜索我的知识库…</text>
      </view>
      <scroll-view class="cat-row" scroll-x>
        <text
          v-for="cat in categories"
          :key="cat.slug"
          class="cat-chip"
          :class="{ active: activeCat === cat.slug }"
          @tap="selectCat(cat.slug)"
        >{{ cat.label }}</text>
      </scroll-view>
    </view>

    <scroll-view class="grid" scroll-y>
      <navigator
        v-for="item in items"
        :key="item.id"
        :url="'/pages/detail/index?id=' + item.id"
        class="note-card"
      >
        <text class="card-type">{{ item.source_type === 'link' ? '链接' : '笔记' }}</text>
        <text class="card-title">{{ item.title }}</text>
        <text v-if="item.ai_summary" class="card-excerpt">{{ item.ai_summary }}</text>
        <view class="card-footer">
          <text class="card-tag">{{ item.category?.name || item.ai_category || '未分类' }}</text>
        </view>
      </navigator>

      <view v-if="items.length === 0" class="empty">
        <text class="empty-text">这里还没有收藏</text>
        <text class="empty-sub">回到对话页去添加第一条吧</text>
      </view>
    </scroll-view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      activeCat: 'all',
      categories: [
        { slug: 'all', label: '全部' },
        { slug: 'work', label: '工作项目' },
        { slug: 'industry', label: '行业资讯' },
        { slug: 'tech', label: '技术参考' },
        { slug: 'personal', label: '个人思考' },
        { slug: 'other', label: '其他' },
      ],
      items: [],
    }
  },
  onShow() {
    this.loadItems()
  },
  methods: {
    async loadItems() {
      // TODO: call /v1/collections API
      // Mock data for now
      this.items = [
        { id: 1, title: '2026 年大语言模型发展趋势解读', source_type: 'link', ai_summary: '文章分析了 LLM 的关键趋势…', category: { name: '技术参考' } },
        { id: 2, title: 'Q2 产品路线图评审会议纪要', source_type: 'file', ai_summary: '会议确认了 Q2 三个核心目标…', category: { name: '工作项目' } },
        { id: 3, title: '关于用户增长策略的一些思考', source_type: 'text', ai_summary: '老用户邀请奖励从现金改成 AI 额度…', category: { name: '个人思考' } },
        { id: 4, title: 'AIGC 在电商领域的落地实践', source_type: 'link', ai_summary: '三个头部电商平台的 AIGC 应用案例…', category: { name: '行业资讯' } },
      ]
    },
    selectCat(slug) {
      this.activeCat = slug
      this.loadItems()
    },
    goHome() {
      uni.switchTab({ url: '/pages/home/index' })
    },
  },
}
</script>

<style scoped>
.page { display: flex; flex-direction: column; height: 100vh; background: var(--color-paper); }

.header { padding: 12px 16px; background: var(--color-paper); }
.search-box { display: flex; align-items: center; gap: 8px; padding: 10px 14px; background: var(--color-surface); border: 1px solid var(--color-hairline); border-radius: 20px; margin-bottom: 10px; }
.search-icon { font-size: 16px; }
.search-placeholder { font-size: 14px; color: #A8A29E; }

.cat-row { white-space: nowrap; display: flex; gap: 8px; }
.cat-chip { font-size: 13px; padding: 4px 14px; border-radius: 20px; border: 1px solid var(--color-hairline); background: var(--color-surface); color: var(--color-ink-muted); display: inline-block; }
.cat-chip.active { background: #1C1917; color: #fff; border-color: #1C1917; }

.grid { flex: 1; padding: 12px 16px; }
.note-card { display: block; background: var(--color-surface); border: 1px solid var(--color-hairline); border-radius: 14px; padding: 14px; margin-bottom: 10px; text-decoration: none; color: inherit; }
.note-card:active { background: #F5F0EB; }
.card-type { font-size: 11px; color: var(--color-ink-muted); text-transform: uppercase; }
.card-title { font-size: 14px; font-weight: 600; margin-top: 4px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card-excerpt { font-size: 12px; color: var(--color-ink-muted); margin-top: 4px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card-footer { margin-top: 8px; }
.card-tag { font-size: 10px; padding: 2px 8px; background: var(--color-accent-surface); color: var(--color-accent); border-radius: 4px; }

.empty { text-align: center; padding: 60px 16px; }
.empty-text { font-size: 14px; color: var(--color-ink-muted); }
.empty-sub { font-size: 12px; color: #A8A29E; margin-top: 4px; display: block; }
</style>
