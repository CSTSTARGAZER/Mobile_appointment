<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader title="服务项目" />
    <div class="space-y-3 p-4">
      <div class="rounded-2xl bg-white p-3 shadow-sm">
        <label class="mb-1 block text-xs text-gray-400" for="store-filter">按门店筛选</label>
        <select
          id="store-filter"
          v-model="storeFilter"
          class="w-full rounded-xl border border-gray-200 bg-white px-3 py-2.5 text-sm text-gray-700 outline-none focus:border-blue-500"
        >
          <option value="all">全部门店</option>
          <option v-for="store in stores" :key="store.id" :value="String(store.id)">
            {{ store.name }}
          </option>
        </select>
      </div>

      <div class="flex flex-wrap gap-2">
        <button
          v-for="category in categoryOptions"
          :key="category"
          type="button"
          class="rounded-full px-3 py-1.5 text-xs font-medium"
          :class="
            categoryFilter === category
              ? 'bg-blue-600 text-white'
              : 'bg-white text-gray-500 shadow-sm'
          "
          @click="categoryFilter = category"
        >
          {{ category }}
        </button>
      </div>

      <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
      <EmptyState
        v-else-if="filteredServices.length === 0"
        title="暂无符合条件的服务"
        description="换个门店或分类试试"
      />
      <RouterLink
        v-for="service in filteredServices"
        :key="service.id"
        :to="`/services/${service.id}`"
        class="block rounded-2xl bg-white p-4 shadow-sm active:bg-gray-50"
      >
        <div class="flex items-start justify-between gap-2">
          <div>
            <p class="text-base font-semibold text-gray-900">{{ service.name }}</p>
            <p class="mt-1 text-xs text-gray-400">
              {{ service.category }} · 约 {{ service.durationMin }} 分钟
            </p>
          </div>
          <span class="shrink-0 text-base font-semibold text-blue-600">¥{{ service.price }}</span>
        </div>
        <p class="mt-2 text-xs leading-5 text-gray-500">{{ service.description }}</p>
      </RouterLink>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { computed, onMounted, ref, watch } from 'vue';
  import { useRoute } from 'vue-router';
  import AppHeader from '@/components/AppHeader.vue';
  import EmptyState from '@/components/EmptyState.vue';
  import { getRepositories } from '@/repositories';
  import type { Service, Store } from '@/types';

  const route = useRoute();
  const stores = ref<Store[]>([]);
  const services = ref<Service[]>([]);
  const storeServiceIds = ref<Set<number> | null>(null);
  const loading = ref(true);

  const storeFilter = ref(
    typeof route.query.storeId === 'string' ? route.query.storeId : 'all',
  );
  const categoryFilter = ref(
    typeof route.query.category === 'string' ? route.query.category : '全部',
  );

  const categoryOptions = computed(() => {
    const names = Array.from(new Set(services.value.map((service) => service.category)));
    return ['全部', ...names];
  });

  const filteredServices = computed(() =>
    services.value.filter((service) => {
      const matchStore = !storeServiceIds.value || storeServiceIds.value.has(service.id);
      const matchCategory =
        categoryFilter.value === '全部' || service.category === categoryFilter.value;
      return matchStore && matchCategory;
    }),
  );

  async function loadStoreServices() {
    if (storeFilter.value === 'all') {
      storeServiceIds.value = null;
      return;
    }
    const list = await getRepositories().stores.listServices(Number(storeFilter.value));
    storeServiceIds.value = new Set(list.map((service) => service.id));
  }

  watch(storeFilter, loadStoreServices);

  onMounted(async () => {
    try {
      const repos = getRepositories();
      const [storeList, serviceList] = await Promise.all([
        repos.stores.list(),
        repos.services.list(),
      ]);
      stores.value = storeList;
      services.value = serviceList;
      await loadStoreServices();
    } finally {
      loading.value = false;
    }
  });
</script>
