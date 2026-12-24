<template>
  <div
    v-if="open"
    class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 px-6"
    role="dialog"
    aria-modal="true"
    @click.self="$emit('cancel')"
  >
    <div class="w-full max-w-sm rounded-2xl bg-white p-5 shadow-xl">
      <h2 class="text-base font-semibold text-gray-900">{{ title }}</h2>
      <p v-if="message" class="mt-2 text-sm leading-6 text-gray-500">{{ message }}</p>
      <div class="mt-5 flex gap-3">
        <button
          type="button"
          class="flex-1 rounded-xl border border-gray-200 py-2.5 text-sm font-medium text-gray-600 active:bg-gray-50"
          @click="$emit('cancel')"
        >
          {{ cancelText }}
        </button>
        <button
          type="button"
          class="flex-1 rounded-xl py-2.5 text-sm font-medium text-white active:opacity-80"
          :class="danger ? 'bg-red-500' : 'bg-blue-600'"
          @click="$emit('confirm')"
        >
          {{ confirmText }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
  withDefaults(
    defineProps<{
      open: boolean;
      title: string;
      message?: string;
      confirmText?: string;
      cancelText?: string;
      danger?: boolean;
    }>(),
    {
      confirmText: '确认',
      cancelText: '取消',
      danger: false,
    },
  );

  defineEmits<{
    confirm: [];
    cancel: [];
  }>();
</script>
