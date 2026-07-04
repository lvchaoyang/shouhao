<template>
  <view class="page">
    <view class="profile-body">
      <view class="avatar-area">
        <view class="avatar">周</view>
        <view>
          <text class="name">小周</text>
          <text class="plan">免费版 · 已用 47 天</text>
        </view>
      </view>

      <view class="stats-row">
        <view class="stat-card">
          <text class="stat-value">{{ stats.total }}</text>
          <text class="stat-label">总收藏</text>
        </view>
        <view class="stat-card">
          <text class="stat-value" style="color:var(--color-success)">{{ stats.weekly }}</text>
          <text class="stat-label">本周新增</text>
        </view>
        <view class="stat-card">
          <text class="stat-value" style="color:var(--color-accent)">{{ stats.streak }}</text>
          <text class="stat-label">连续天数</text>
        </view>
      </view>

      <view class="menu-section">
        <text class="menu-label">内容</text>
        <view class="menu-list">
          <navigator url="/pages/browse/index" class="menu-item">
            <text>所有收藏</text>
            <text class="menu-arrow">›</text>
          </navigator>
          <view class="menu-item" @tap="showToast('开发中')">
            <text>标签管理</text>
            <text class="menu-arrow">›</text>
          </view>
        </view>
      </view>

      <view class="menu-section">
        <text class="menu-label">设置</text>
        <view class="menu-list">
          <view class="menu-item" @tap="showToast('开发中')">
            <text>账号安全</text>
            <text class="menu-arrow">›</text>
          </view>
          <view class="menu-item" @tap="showToast('开发中')">
            <text>关于收好</text>
            <text class="menu-arrow">›</text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      stats: { total: 47, weekly: 3, streak: 12 },
    }
  },
  methods: {
    showToast(title) {
      uni.showToast({ title, icon: 'none' })
    },
  },
}
</script>

<style scoped>
.page { display: flex; flex-direction: column; height: 100vh; background: var(--color-paper); }

.profile-body { padding: 20px 16px; display: flex; flex-direction: column; gap: 20px; }

.avatar-area { display: flex; align-items: center; gap: 14px; }
.avatar { width: 56px; height: 56px; border-radius: 50%; background: var(--color-accent-surface); display: flex; align-items: center; justify-content: center; font-size: 20px; font-weight: 600; color: var(--color-accent); }
.name { font-size: 18px; font-weight: 600; display: block; }
.plan { font-size: 13px; color: var(--color-ink-muted); margin-top: 2px; display: block; }

.stats-row { display: flex; gap: 12px; }
.stat-card { flex: 1; background: var(--color-surface); border: 1px solid var(--color-hairline); border-radius: 14px; padding: 14px; text-align: center; }
.stat-value { font-size: 24px; font-weight: 680; display: block; }
.stat-label { font-size: 12px; color: var(--color-ink-muted); margin-top: 4px; display: block; }

.menu-section { display: flex; flex-direction: column; }
.menu-label { font-size: 11px; color: var(--color-ink-muted); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; padding: 0 4px; }
.menu-list { background: var(--color-surface); border: 1px solid var(--color-hairline); border-radius: 14px; overflow: hidden; }
.menu-item { display: flex; align-items: center; justify-content: space-between; padding: 14px; font-size: 14px; text-decoration: none; color: var(--color-ink); }
.menu-item:not(:last-child) { border-bottom: 1px solid var(--color-hairline); }
.menu-item:active { background: #F5F0EB; }
.menu-arrow { font-size: 18px; color: #A8A29E; }
</style>
