<template>
  <div class="flex flex-col items-center justify-center px-6 py-14 text-center">
    <div class="mb-3 flex h-14 w-14 items-center justify-center rounded-full bg-gray-100 text-gray-400">
      <svg
        viewBox="0 0 24 24"
        class="h-7 w-7"
        fill="none"
        stroke="currentColor"
        stroke-width="1.8"
        stroke-linecap="round"
        stroke-linejoin="round"
      >
        <path d="M4 7h16v13H4zM4 11h16M8 4v4M16 4v4" />
      </svg>
    </div>
    <p class="text-sm font-medium text-gray-700">{{ title }}</p>
    <p v-if="description" class="mt-1 text-xs text-gray-400">{{ description }}</p>
    <div v-if="$slots.default" class="mt-4">
      <slot />
    </div>
  </div>
</template>

<script setup lang="ts">
  defineProps<{
    title: string;
    description?: string;
  }>();
</script>
