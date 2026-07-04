<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import BottomNav from '@/components/BottomNav.vue'

const route = useRoute()
const showNav = computed(() => {
  const tab = route.meta?.tab
  return tab !== undefined && tab >= 0
})
</script>

<template>
  <div class="app-shell">
    <router-view v-slot="{ Component }">
      <transition name="page" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>
    <BottomNav v-if="showNav" />
  </div>
</template>

<style scoped>
.app-shell {
  display: flex;
  flex-direction: column;
  height: 100%;
  max-width: 480px;
  margin: 0 auto;
  background: var(--color-paper);
}

@media (min-width: 769px) {
  .app-shell {
    border-left: 1px solid var(--color-hairline);
    border-right: 1px solid var(--color-hairline);
    box-shadow: 0 4px 32px rgba(28, 25, 23, 0.06);
  }
}

.page-enter-active,
.page-leave-active {
  transition: opacity 0.2s var(--ease-out-expo), transform 0.2s var(--ease-out-expo);
}
.page-enter-from { opacity: 0; transform: translateY(6px); }
.page-leave-to { opacity: 0; transform: translateY(-6px); }
</style>
