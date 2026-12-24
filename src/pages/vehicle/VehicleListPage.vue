<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader title="我的车辆">
      <template #right>
        <RouterLink
          to="/vehicles/new"
          class="flex h-8 w-8 items-center justify-center rounded-full bg-blue-600 text-xl leading-none text-white active:opacity-80"
          aria-label="添加车辆"
        >
          +
        </RouterLink>
      </template>
    </AppHeader>

    <div class="space-y-3 p-4">
      <p v-if="error" class="rounded-xl bg-red-50 px-4 py-3 text-xs text-red-500">{{ error }}</p>
      <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
      <EmptyState
        v-else-if="vehicles.length === 0"
        title="还没有添加车辆"
        description="添加爱车信息后即可预约保养"
      >
        <RouterLink
          to="/vehicles/new"
          class="inline-block rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-medium text-white"
        >
          添加车辆
        </RouterLink>
      </EmptyState>

      <div v-else class="space-y-3">
        <div v-for="vehicle in vehicles" :key="vehicle.id" class="rounded-2xl bg-white p-4 shadow-sm">
          <div class="flex items-center justify-between gap-2">
            <p class="text-base font-semibold text-gray-900">
              {{ vehicle.brand }} {{ vehicle.model }}
            </p>
            <span class="rounded-md bg-blue-50 px-2 py-0.5 text-xs font-medium text-blue-600">
              {{ vehicle.plateNo }}
            </span>
          </div>
          <p class="mt-2 text-xs text-gray-400">当前里程：{{ vehicle.mileage }} km</p>
          <div class="mt-3 flex gap-2">
            <RouterLink
              :to="`/vehicles/${vehicle.id}/edit`"
              class="flex-1 rounded-xl border border-gray-200 py-2 text-center text-xs font-medium text-gray-600 active:bg-gray-50"
            >
              编辑
            </RouterLink>
            <button
              type="button"
              class="flex-1 rounded-xl border border-red-200 py-2 text-xs font-medium text-red-500 active:bg-red-50"
              @click="deletingId = vehicle.id"
            >
              删除
            </button>
          </div>
        </div>
      </div>
    </div>

    <ConfirmDialog
      :open="deletingId !== null"
      title="删除车辆"
      message="删除后该车辆将无法用于预约，确定要删除吗？"
      confirm-text="确定删除"
      cancel-text="取消"
      danger
      @confirm="handleDelete"
      @cancel="deletingId = null"
    />
  </div>
</template>

<script setup lang="ts">
  import { onMounted, ref } from 'vue';
  import AppHeader from '@/components/AppHeader.vue';
  import ConfirmDialog from '@/components/ConfirmDialog.vue';
  import EmptyState from '@/components/EmptyState.vue';
  import { getRepositories } from '@/repositories';
  import { deleteVehicle, listVehicles } from '@/services/vehicles';
  import { useAuthStore } from '@/stores/auth';
  import type { Vehicle } from '@/types';

  const auth = useAuthStore();
  const vehicles = ref<Vehicle[]>([]);
  const loading = ref(true);
  const error = ref('');
  const deletingId = ref<number | null>(null);

  async function loadVehicles() {
    if (!auth.user) return;
    vehicles.value = await listVehicles(getRepositories(), auth.user.id);
  }

  async function handleDelete() {
    if (!auth.user || deletingId.value == null) return;
    const id = deletingId.value;
    deletingId.value = null;
    error.value = '';
    try {
      await deleteVehicle(getRepositories(), auth.user.id, id);
      await loadVehicles();
    } catch (err) {
      error.value = err instanceof Error ? err.message : '删除失败，请稍后重试';
    }
  }

  onMounted(async () => {
    try {
      await loadVehicles();
    } finally {
      loading.value = false;
    }
  });
</script>
