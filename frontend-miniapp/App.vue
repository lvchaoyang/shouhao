<script>
export default {
  onLaunch() {
    console.log('收好 小程序启动')
  },
}
</script>

<style>
/* 全局样式 — 与 Web 版共享 Design Token */
page {
  --color-ink: #1C1917;
  --color-ink-muted: #78716C;
  --color-paper: #FAFAF9;
  --color-surface: #FFFFFF;
  --color-accent: #D97706;
  --color-accent-surface: #FFFBEB;
  --color-hairline: #F0EFED;
  --color-success: #059669;
  --color-success-bg: #ECFDF5;
  --font-sans: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", system-ui, sans-serif;

  background: var(--color-paper);
  color: var(--color-ink);
  font-family: var(--font-sans);
  font-size: 16px;
  -webkit-font-smoothing: antialiased;
}
</style>
