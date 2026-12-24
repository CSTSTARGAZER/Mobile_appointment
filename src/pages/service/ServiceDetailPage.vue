<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader title="服务详情" />
    <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
    <EmptyState v-else-if="!service" title="服务项目不存在" description="请返回服务列表重新选择" />
    <div v-else class="space-y-4 p-4">
      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <span class="inline-block rounded-full bg-blue-50 px-2 py-0.5 text-xs text-blue-600">
          {{ service.category }}
        </span>
        <h2 class="mt-2 text-xl font-semibold text-gray-900">{{ service.name }}</h2>
        <div class="mt-3 flex items-baseline gap-3">
          <span class="text-2xl font-bold text-blue-600">¥{{ service.price }}</span>
          <span class="text-xs text-gray-400">预计 {{ service.durationMin }} 分钟</span>
        </div>
        <p class="mt-3 text-sm leading-6 text-gray-500">{{ service.description }}</p>
      </section>

      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <h3 class="mb-3 text-base font-semibold text-gray-900">可选门店</h3>
        <p v-if="stores.length === 0" class="text-xs text-gray-400">暂无门店提供该服务</p>
        <div class="space-y-3">
          <div
            v-for="store in stores"
            :key="store.id"
            class="rounded-xl border border-gray-100 p-3"
          >
            <p class="text-sm font-medium text-gray-900">{{ store.name }}</p>
            <p class="mt-1 text-xs text-gray-500">{{ store.address }}</p>
            <p class="mt-1 text-xs text-gray-400">
              营业时间 {{ formatBusinessHours(store.businessHours) }}
            </p>
            <RouterLink
              :to="{ path: '/booking', query: { storeId: store.id, serviceId: service.id } }"
              class="mt-3 block rounded-lg bg-blue-50 py-2 text-center text-xs font-medium text-blue-600 active:bg-blue-100"
            >
              预约此门店
            </RouterLink>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { onMounted, ref } from 'vue';
  import { useRoute } from 'vue-router';
  import AppHeader from '@/components/AppHeader.vue';
  import EmptyState from '@/components/EmptyState.vue';
  import { getRepositories } from '@/repositories';
  import type { Service, Store } from '@/types';
  import { formatBusinessHours } from '@/utils/date';

  const route = useRoute();
  const service = ref<Service | null>(null);
  const stores = ref<Store[]>([]);
  const loading = ref(true);

  onMounted(async () => {
    try {
      const repos = getRepositories();
      const id = Number(route.params.id);
      service.value = await repos.services.findById(id);
      if (service.value) {
        const allStores = await repos.stores.list();
        const checks = await Promise.all(
          allStores.map(async (store) => ({
            store,
            offered: await repos.stores.offersService(store.id, id),
          })),
        );
        stores.value = checks.filter((item) => item.offered).map((item) => item.store);
      }
    } finally {
      loading.value = false;
    }
  });
</script>
