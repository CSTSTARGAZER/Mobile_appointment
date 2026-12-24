<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader title="门店详情" />
    <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
    <EmptyState v-else-if="!store" title="门店不存在" description="请返回门店列表重新选择" />
    <div v-else class="space-y-4 p-4">
      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <h2 class="text-lg font-semibold text-gray-900">{{ store.name }}</h2>
        <p class="mt-2 text-sm leading-6 text-gray-500">{{ store.description }}</p>
        <div class="mt-4 space-y-2 text-sm text-gray-600">
          <p class="flex gap-2">
            <span class="shrink-0 text-gray-400">地址</span>
            <span>{{ store.address }}</span>
          </p>
          <p class="flex gap-2">
            <span class="shrink-0 text-gray-400">电话</span>
            <a :href="`tel:${store.phone}`" class="text-blue-600">{{ store.phone }}</a>
          </p>
          <p class="flex gap-2">
            <span class="shrink-0 text-gray-400">营业时间</span>
            <span>{{ formatBusinessHours(store.businessHours) }}</span>
          </p>
        </div>
        <RouterLink
          :to="{ path: '/booking', query: { storeId: store.id } }"
          class="mt-4 block w-full rounded-xl bg-blue-600 py-3 text-center text-sm font-medium text-white active:opacity-80"
        >
          预约本店服务
        </RouterLink>
      </section>

      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <h3 class="mb-3 text-base font-semibold text-gray-900">可预约服务</h3>
        <div class="space-y-3">
          <div
            v-for="service in services"
            :key="service.id"
            class="rounded-xl border border-gray-100 p-3"
          >
            <div class="flex items-start justify-between gap-2">
              <div>
                <p class="text-sm font-medium text-gray-900">{{ service.name }}</p>
                <p class="mt-1 text-xs text-gray-400">
                  {{ service.category }} · 约 {{ service.durationMin }} 分钟
                </p>
              </div>
              <span class="shrink-0 text-sm font-semibold text-blue-600">
                ¥{{ service.price }}
              </span>
            </div>
            <p class="mt-2 text-xs leading-5 text-gray-500">{{ service.description }}</p>
            <RouterLink
              :to="{ path: '/booking', query: { storeId: store.id, serviceId: service.id } }"
              class="mt-3 block rounded-lg bg-blue-50 py-2 text-center text-xs font-medium text-blue-600 active:bg-blue-100"
            >
              预约此服务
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
  const store = ref<Store | null>(null);
  const services = ref<Service[]>([]);
  const loading = ref(true);

  onMounted(async () => {
    try {
      const repos = getRepositories();
      const id = Number(route.params.id);
      store.value = await repos.stores.findById(id);
      if (store.value) {
        services.value = await repos.stores.listServices(id);
      }
    } finally {
      loading.value = false;
    }
  });
</script>
