<template>
  <div>
    <div
      class="bg-gradient-to-br from-blue-600 to-blue-500 px-5 pt-[calc(2.5rem+env(safe-area-inset-top))] pb-16 text-white"
    >
      <p class="text-sm text-blue-100">你好，{{ auth.user?.nickname ?? '车主' }}</p>
      <h1 class="mt-1 text-2xl font-bold">今天也要好好养车</h1>
      <div class="mt-5 grid grid-cols-2 gap-3">
        <RouterLink
          to="/booking"
          class="rounded-2xl bg-white/15 p-4 backdrop-blur active:bg-white/25"
        >
          <p class="text-base font-semibold">预约保养</p>
          <p class="mt-1 text-xs text-blue-100">选门店、选时段</p>
        </RouterLink>
        <RouterLink
          to="/vehicles"
          class="rounded-2xl bg-white/15 p-4 backdrop-blur active:bg-white/25"
        >
          <p class="text-base font-semibold">我的车辆</p>
          <p class="mt-1 text-xs text-blue-100">管理爱车信息</p>
        </RouterLink>
      </div>
    </div>

    <div class="-mt-8 space-y-4 px-4 pb-4">
      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <div class="mb-3 flex items-center justify-between">
          <h2 class="text-base font-semibold text-gray-900">服务分类</h2>
          <RouterLink to="/services" class="text-xs text-blue-600">全部服务 &gt;</RouterLink>
        </div>
        <div class="grid grid-cols-2 gap-2">
          <RouterLink
            v-for="category in categories"
            :key="category.name"
            :to="{ path: '/services', query: { category: category.name } }"
            class="rounded-xl bg-gray-50 px-3 py-3 active:bg-gray-100"
          >
            <p class="text-sm font-medium text-gray-800">{{ category.name }}</p>
            <p class="mt-0.5 text-xs text-gray-400">{{ category.count }} 项服务</p>
          </RouterLink>
        </div>
      </section>

      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <div class="mb-3 flex items-center justify-between">
          <h2 class="text-base font-semibold text-gray-900">推荐门店</h2>
          <RouterLink to="/stores" class="text-xs text-blue-600">全部门店 &gt;</RouterLink>
        </div>
        <div class="space-y-3">
          <RouterLink
            v-for="store in stores.slice(0, 3)"
            :key="store.id"
            :to="`/stores/${store.id}`"
            class="block rounded-xl border border-gray-100 p-3 active:bg-gray-50"
          >
            <div class="flex items-center justify-between">
              <p class="text-sm font-medium text-gray-900">{{ store.name }}</p>
              <span class="text-xs text-blue-600">查看 &gt;</span>
            </div>
            <p class="mt-1 text-xs text-gray-500">{{ store.address }}</p>
            <p class="mt-1 text-xs text-gray-400">
              营业时间 {{ formatBusinessHours(store.businessHours) }}
            </p>
          </RouterLink>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { computed, onMounted, ref } from 'vue';
  import { getRepositories } from '@/repositories';
  import { useAuthStore } from '@/stores/auth';
  import type { Service, Store } from '@/types';
  import { formatBusinessHours } from '@/utils/date';

  const auth = useAuthStore();
  const stores = ref<Store[]>([]);
  const services = ref<Service[]>([]);

  const categories = computed(() => {
    const map = new Map<string, number>();
    for (const service of services.value) {
      map.set(service.category, (map.get(service.category) ?? 0) + 1);
    }
    return Array.from(map.entries()).map(([name, count]) => ({ name, count }));
  });

  onMounted(async () => {
    const repos = getRepositories();
    const [storeList, serviceList] = await Promise.all([
      repos.stores.list(),
      repos.services.list(),
    ]);
    stores.value = storeList;
    services.value = serviceList;
  });
</script>
