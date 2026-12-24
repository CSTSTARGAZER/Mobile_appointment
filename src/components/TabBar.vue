<template>
  <nav
    class="fixed inset-x-0 bottom-0 z-30 mx-auto flex h-16 max-w-md items-center border-t border-gray-100 bg-white pb-[env(safe-area-inset-bottom)]"
  >
    <RouterLink
      v-for="tab in tabs"
      :key="tab.name"
      :to="tab.to"
      class="flex flex-1 flex-col items-center justify-center gap-0.5 text-xs"
      :class="isActive(tab.name) ? 'text-blue-600' : 'text-gray-400'"
    >
      <svg
        viewBox="0 0 24 24"
        class="h-6 w-6"
        fill="none"
        stroke="currentColor"
        stroke-width="1.8"
        stroke-linecap="round"
        stroke-linejoin="round"
      >
        <path :d="tab.icon" />
      </svg>
      <span>{{ tab.label }}</span>
    </RouterLink>
  </nav>
</template>

<script setup lang="ts">
  import { useRoute } from 'vue-router';

  const tabs = [
    {
      name: 'home',
      label: '首页',
      to: '/',
      icon: 'M3 10.5L12 3l9 7.5M5 9.5V21h5v-6h4v6h5V9.5',
    },
    {
      name: 'appointments',
      label: '预约',
      to: '/appointments',
      icon: 'M4 6h16v15H4zM4 10h16M8 3v4M16 3v4M8 14h3M8 17h6',
    },
    {
      name: 'profile',
      label: '我的',
      to: '/profile',
      icon: 'M12 12a4 4 0 100-8 4 4 0 000 8zM4 21a8 8 0 0116 0',
    },
  ];

  const route = useRoute();

  function isActive(name: string) {
    return route.name === name;
  }
</script>
