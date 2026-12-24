<template>
  <div>
    <header
      class="sticky top-0 z-20 bg-white px-4 pt-[calc(2rem+env(safe-area-inset-top))] pb-3"
    >
      <h1 class="text-xl font-bold text-gray-900">我的预约</h1>
      <div class="mt-3 flex gap-2 overflow-x-auto pb-1">
        <button
          v-for="item in filters"
          :key="item.value"
          type="button"
          class="shrink-0 rounded-full px-3 py-1.5 text-xs font-medium"
          :class="
            filter === item.value
              ? 'bg-blue-600 text-white'
              : 'bg-gray-100 text-gray-500'
          "
          @click="filter = item.value"
        >
          {{ item.label }}
        </button>
      </div>
    </header>

    <div class="px-4 pt-3">
      <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
      <EmptyState
        v-else-if="filteredAppointments.length === 0"
        :title="appointments.length === 0 ? '还没有预约记录' : '暂无该状态的预约'"
        :description="appointments.length === 0 ? '选择门店和服务，立即预约保养' : undefined"
      >
        <RouterLink
          v-if="appointments.length === 0"
          to="/booking"
          class="inline-block rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-medium text-white"
        >
          去预约
        </RouterLink>
      </EmptyState>

      <div v-else class="space-y-3 pb-4">
        <RouterLink
          v-for="appointment in filteredAppointments"
          :key="appointment.id"
          :to="`/appointments/${appointment.id}`"
          class="block rounded-2xl bg-white p-4 shadow-sm active:bg-gray-50"
        >
          <div class="flex items-center justify-between gap-2">
            <p class="truncate text-sm font-semibold text-gray-900">
              {{ storeName(appointment.storeId) }}
            </p>
            <StatusBadge :status="appointment.status" />
          </div>
          <p class="mt-2 text-sm text-gray-700">
            {{ serviceName(appointment.serviceId) }}
          </p>
          <p class="mt-2 text-xs text-gray-500">
            {{ formatDateLabel(appointment.date) }} {{ appointment.startTime }}-{{
              appointment.endTime
            }}
          </p>
          <p class="mt-1 text-xs text-gray-400">
            车辆：{{ vehicleLabel(appointment.vehicleId) }}
          </p>
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { computed, onMounted, ref } from 'vue';
  import EmptyState from '@/components/EmptyState.vue';
  import StatusBadge from '@/components/StatusBadge.vue';
  import { getRepositories } from '@/repositories';
  import { STATUS_LABELS } from '@/services/appointments';
  import { useAuthStore } from '@/stores/auth';
  import type { Appointment, AppointmentStatus, Service, Store, Vehicle } from '@/types';
  import { formatDateLabel } from '@/utils/date';

  type FilterValue = 'all' | AppointmentStatus;

  const auth = useAuthStore();
  const appointments = ref<Appointment[]>([]);
  const stores = ref<Store[]>([]);
  const services = ref<Service[]>([]);
  const vehicles = ref<Vehicle[]>([]);
  const loading = ref(true);
  const filter = ref<FilterValue>('all');

  const filters: Array<{ label: string; value: FilterValue }> = [
    { label: '全部', value: 'all' },
    { label: STATUS_LABELS.pending, value: 'pending' },
    { label: STATUS_LABELS.confirmed, value: 'confirmed' },
    { label: STATUS_LABELS.completed, value: 'completed' },
    { label: STATUS_LABELS.cancelled, value: 'cancelled' },
  ];

  const filteredAppointments = computed(() =>
    filter.value === 'all'
      ? appointments.value
      : appointments.value.filter((item) => item.status === filter.value),
  );

  function storeName(id: number) {
    return stores.value.find((store) => store.id === id)?.name ?? '未知门店';
  }

  function serviceName(id: number) {
    return services.value.find((service) => service.id === id)?.name ?? '未知服务';
  }

  function vehicleLabel(id: number) {
    const vehicle = vehicles.value.find((item) => item.id === id);
    return vehicle ? `${vehicle.brand} ${vehicle.model} · ${vehicle.plateNo}` : '未知车辆';
  }

  onMounted(async () => {
    try {
      if (!auth.user) return;
      const repos = getRepositories();
      const [appointmentList, storeList, serviceList, vehicleList] = await Promise.all([
        repos.appointments.listByUser(auth.user.id),
        repos.stores.list(),
        repos.services.list(),
        repos.vehicles.listByUser(auth.user.id),
      ]);
      appointments.value = appointmentList;
      stores.value = storeList;
      services.value = serviceList;
      vehicles.value = vehicleList;
    } finally {
      loading.value = false;
    }
  });
</script>
