<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()
</script>

<template>
  <div class="page-layout">
    <main class="landing-body">
      <div class="hero">
        <div class="hero-icon">
          <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8h14M5 8a2 2 0 110-4h14a2 2 0 110 4M5 8v10a2 2 0 002 2h10a2 2 0 002-2V8m-9 4h4"/></svg>
        </div>
        <h1 class="text-3xl font-bold">收好</h1>
        <p class="text-lg" style="color:var(--color-ink-muted);margin-top:0.5rem">你的个人知识库</p>
      </div>

      <div class="feature-list">
        <div class="feature-item">
          <div class="feature-icon" style="background:var(--color-accent-surface);color:var(--color-accent)">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
          </div>
          <div>
            <h3 class="text-sm font-semibold">链接、文件、语音，一丢就行</h3>
            <p class="text-xs" style="color:var(--color-ink-muted);margin-top:0.125rem">发过来就能自动整理，不用手动分类</p>
          </div>
        </div>
        <div class="feature-item">
          <div class="feature-icon" style="background:var(--color-success-bg);color:var(--color-success)">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
          </div>
          <div>
            <h3 class="text-sm font-semibold">跟你的知识库对话</h3>
            <p class="text-xs" style="color:var(--color-ink-muted);margin-top:0.125rem">问什么 AI 帮你找到相关笔记，提炼答案，引用原文</p>
          </div>
        </div>
      </div>

      <button class="cta-btn" @click="router.push('/')">开始使用</button>
      <p class="text-xs text-center mt-3" style="color:var(--color-ink-faint)">不用注册，点一下就能体验</p>
    </main>
  </div>
</template>

<style scoped>
.page-layout {
  display: flex;
  flex-direction: column;
  height: 100%;
  flex: 1;
}

.landing-body {
  flex: 1;
  overflow-y: auto;
  padding: 2rem 1.25rem;
  display: flex;
  flex-direction: column;
}

.hero {
  text-align: center;
  padding: 2rem 0 1.5rem;
}

.hero-icon {
  width: 3.5rem; height: 3.5rem;
  margin: 0 auto 1rem;
  background: var(--color-accent-surface);
  border-radius: 1.125rem;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--color-accent);
}

.feature-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-bottom: 2rem;
}

.feature-item {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 1rem;
  background: var(--color-surface);
  border: 1px solid var(--color-hairline);
  border-radius: 0.875rem;
}

.feature-icon {
  width: 2.25rem; height: 2.25rem;
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.feature-icon svg { width: 1.25rem; height: 1.25rem; }

.cta-btn {
  width: 100%;
  padding: 0.875rem;
  border-radius: 0.875rem;
  border: none;
  background: var(--color-accent);
  color: #fff;
  font-size: 1rem;
  font-weight: 590;
  font-family: var(--font-sans);
  cursor: pointer;
  box-shadow: 0 1px 3px rgba(217, 119, 6, 0.12);
}
</style>
