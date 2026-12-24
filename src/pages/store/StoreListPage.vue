<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader title="门店列表" />
    <div class="space-y-3 p-4">
      <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
      <div
        v-for="store in stores"
        :key="store.id"
        class="rounded-2xl bg-white p-4 shadow-sm"
      >
        <RouterLink :to="`/stores/${store.id}`" class="block">
          <div class="flex items-start justify-between gap-2">
            <h2 class="text-base font-semibold text-gray-900">{{ store.name }}</h2>
            <span class="shrink-0 rounded-full bg-blue-50 px-2 py-0.5 text-xs text-blue-600">
              营业中
            </span>
          </div>
          <p class="mt-2 text-xs text-gray-500">{{ store.address }}</p>
          <p class="mt-1 text-xs text-gray-400">
            营业时间：{{ formatBusinessHours(store.businessHours) }}
          </p>
          <p class="mt-2 text-xs leading-5 text-gray-400">{{ store.description }}</p>
        </RouterLink>
        <div class="mt-3 flex gap-2">
          <RouterLink
            :to="`/stores/${store.id}`"
            class="flex-1 rounded-xl border border-gray-200 py-2 text-center text-xs font-medium text-gray-600 active:bg-gray-50"
          >
            门店详情
          </RouterLink>
          <RouterLink
            :to="{ path: '/booking', query: { storeId: store.id } }"
            class="flex-1 rounded-xl bg-blue-600 py-2 text-center text-xs font-medium text-white active:opacity-80"
          >
            去预约
          </RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { onMounted, ref } from 'vue';
  import AppHeader from '@/components/AppHeader.vue';
  import { getRepositories } from '@/repositories';
  import type { Store } from '@/types';
  import { formatBusinessHours } from '@/utils/date';

  const stores = ref<Store[]>([]);
  const loading = ref(true);

  onMounted(async () => {
    try {
      stores.value = await getRepositories().stores.list();
    } finally {
      loading.value = false;
    }
  });
</script>
