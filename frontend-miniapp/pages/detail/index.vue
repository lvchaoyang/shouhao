<template>
  <view class="page">
    <view class="detail-body">
      <text class="detail-type">{{ item.source_type === 'link' ? '链接' : '笔记' }}</text>
      <text class="detail-title">{{ item.title }}</text>

      <view v-if="item.source_url" class="source-link">
        <text>查看原文 →</text>
      </view>

      <view v-if="item.ai_summary" class="summary-box">
        <view class="summary-label">✅ AI 生成摘要</view>
        <text class="summary-text">{{ item.ai_summary }}</text>
      </view>

      <view class="meta-row">
        <text class="meta-tag" style="background:var(--color-accent-surface);color:var(--color-accent)">
          {{ item.category?.name || item.ai_category || '未分类' }}
        </text>
        <text v-for="tag in (item.ai_tags || [])" :key="tag" class="meta-tag">#{{ tag }}</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      item: { title: '加载中…', source_type: 'link' },
    }
  },
  onLoad(options) {
    const id = options.id
    // TODO: call /v1/collections/:id API
    // Mock
    this.item = {
      id,
      title: '2026 年大语言模型发展趋势解读',
      source_type: 'link',
      source_url: 'https://mp.weixin.qq.com/s/xxx',
      ai_summary: '文章从模型规模、训练效率、推理成本三个维度分析了 2026 年 LLM 的关键趋势。开源模型与闭源模型的差距正在缩小，MoE 架构成为主流选择。',
      ai_tags: ['AI', 'LLM', '趋势'],
      category: { name: '技术参考' },
    }
  },
}
</script>

<style scoped>
.page { display: flex; flex-direction: column; height: 100vh; background: var(--color-paper); }

.detail-body { padding: 16px; display: flex; flex-direction: column; gap: 14px; }
.detail-type { font-size: 12px; color: var(--color-ink-muted); text-transform: uppercase; }
.detail-title { font-size: 18px; font-weight: 600; line-height: 1.4; }

.source-link { font-size: 14px; color: var(--color-accent); background: var(--color-accent-surface); padding: 10px 14px; border-radius: 10px; }

.summary-box { background: var(--color-success-bg); border: 1px solid #A7F3D0; border-radius: 14px; padding: 14px; }
.summary-label { font-size: 12px; font-weight: 600; color: var(--color-success); margin-bottom: 6px; }
.summary-text { font-size: 14px; color: var(--color-ink-soft); line-height: 1.6; }

.meta-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.meta-tag { font-size: 12px; padding: 4px 10px; background: #F5F0EB; border-radius: 6px; color: var(--color-ink-soft); }
</style>
