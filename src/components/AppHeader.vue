<template>
  <header
    class="sticky top-0 z-20 flex min-h-12 items-center border-b border-gray-100 bg-white px-2 pt-[env(safe-area-inset-top)]"
  >
    <div class="flex h-9 w-9 items-center justify-center">
      <button
        v-if="showBack"
        type="button"
        class="flex h-9 w-9 items-center justify-center rounded-full text-gray-600 active:bg-gray-100"
        aria-label="返回"
        @click="goBack"
      >
        <svg viewBox="0 0 24 24" class="h-5 w-5" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M15 18l-6-6 6-6" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
      </button>
    </div>
    <h1 class="flex-1 truncate text-center text-base font-semibold text-gray-900">
      {{ title }}
    </h1>
    <div class="flex h-9 w-9 items-center justify-center">
      <slot name="right" />
    </div>
  </header>
</template>

<script setup lang="ts">
  import { useRouter } from 'vue-router';

  withDefaults(
    defineProps<{
      title: string;
      showBack?: boolean;
    }>(),
    { showBack: true },
  );

  const router = useRouter();

  function goBack() {
    if (window.history.length > 1) {
      router.back();
    } else {
      router.push('/');
    }
  }
</script>
