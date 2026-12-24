<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader title="预约详情" />

    <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
    <EmptyState v-else-if="!appointment" title="预约不存在" description="请返回预约列表查看" />

    <div v-else class="space-y-4 p-4">
      <p
        v-if="showCreated"
        class="rounded-xl bg-emerald-50 px-4 py-3 text-xs leading-5 text-emerald-600"
      >
        预约提交成功，门店确认后会更新预约状态。
      </p>
      <p v-if="message" class="rounded-xl bg-blue-50 px-4 py-3 text-xs text-blue-600">
        {{ message }}
      </p>
      <p v-if="error" class="rounded-xl bg-red-50 px-4 py-3 text-xs text-red-500">
        {{ error }}
      </p>

      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <div class="flex items-center justify-between">
          <StatusBadge :status="appointment.status" />
          <span class="text-xs text-gray-400">{{ statusHint }}</span>
        </div>
        <h2 class="mt-3 text-lg font-semibold text-gray-900">
          {{ service?.name ?? '未知服务' }}
        </h2>
        <p class="mt-1 text-xs text-gray-400">
          {{ service?.category }} · 约 {{ service?.durationMin }} 分钟
        </p>
        <p class="mt-3 flex justify-between text-sm">
          <span class="text-gray-400">服务价格</span>
          <span class="font-semibold text-blue-600">¥{{ service?.price ?? 0 }}</span>
        </p>
      </section>

      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <dl class="space-y-3 text-sm">
          <div class="flex justify-between gap-4">
            <dt class="shrink-0 text-gray-400">门店</dt>
            <dd class="text-right text-gray-800">{{ store?.name ?? '未知门店' }}</dd>
          </div>
          <div class="flex justify-between gap-4">
            <dt class="shrink-0 text-gray-400">地址</dt>
            <dd class="text-right text-gray-600">{{ store?.address ?? '-' }}</dd>
          </div>
          <div class="flex justify-between gap-4">
            <dt class="shrink-0 text-gray-400">电话</dt>
            <dd class="text-right text-blue-600">{{ store?.phone ?? '-' }}</dd>
          </div>
          <div class="flex justify-between gap-4">
            <dt class="shrink-0 text-gray-400">车辆</dt>
            <dd class="text-right text-gray-800">
              {{ vehicle ? `${vehicle.brand} ${vehicle.model}（${vehicle.plateNo}）` : '-' }}
            </dd>
          </div>
          <div class="flex justify-between gap-4">
            <dt class="shrink-0 text-gray-400">预约时间</dt>
            <dd class="text-right text-gray-800">
              {{ formatDateLabel(appointment.date) }} {{ appointment.startTime }}-{{
                appointment.endTime
              }}
            </dd>
          </div>
          <div v-if="appointment.remark" class="flex justify-between gap-4">
            <dt class="shrink-0 text-gray-400">备注</dt>
            <dd class="text-right text-gray-600">{{ appointment.remark }}</dd>
          </div>
        </dl>
      </section>

      <div v-if="canModify" class="flex gap-3">
        <button
          type="button"
          class="flex-1 rounded-xl border border-blue-200 bg-white py-3 text-sm font-medium text-blue-600 active:bg-blue-50"
          @click="openReschedule"
        >
          改期
        </button>
        <button
          type="button"
          class="flex-1 rounded-xl border border-red-200 bg-white py-3 text-sm font-medium text-red-500 active:bg-red-50"
          @click="cancelDialogOpen = true"
        >
          取消预约
        </button>
      </div>
    </div>

    <ConfirmDialog
      :open="cancelDialogOpen"
      title="取消预约"
      message="取消后该时段将被释放，确定要取消本次预约吗？"
      confirm-text="确定取消"
      cancel-text="再想想"
      danger
      @confirm="handleCancel"
      @cancel="cancelDialogOpen = false"
    />

    <div
      v-if="rescheduleOpen"
      class="fixed inset-0 z-50 flex items-end justify-center bg-black/40 sm:items-center sm:px-6"
      role="dialog"
      aria-modal="true"
      @click.self="closeReschedule"
    >
      <div class="max-h-[85vh] w-full max-w-md overflow-y-auto rounded-t-2xl bg-white p-5 sm:rounded-2xl">
        <h2 class="text-base font-semibold text-gray-900">修改预约时间</h2>
        <p class="mt-1 text-xs text-gray-400">门店：{{ store?.name }}</p>

        <p class="mt-4 mb-2 text-sm text-gray-500">选择新的日期</p>
        <div class="flex gap-2 overflow-x-auto pb-1">
          <button
            v-for="option in dateOptions"
            :key="option.value"
            type="button"
            class="flex w-16 shrink-0 flex-col items-center rounded-xl border py-2"
            :class="
              rescheduleDate === option.value
                ? 'border-blue-500 bg-blue-50 text-blue-600'
                : 'border-gray-100 bg-gray-50 text-gray-600'
            "
            @click="selectRescheduleDate(option.value)"
          >
            <span class="text-xs font-medium">{{ option.day }}</span>
            <span class="mt-0.5 text-[11px] opacity-70">{{ option.date }}</span>
          </button>
        </div>

        <p class="mt-4 mb-2 text-sm text-gray-500">选择新的时段</p>
        <p v-if="rescheduleLoading" class="py-4 text-center text-xs text-gray-400">
          正在查询可预约时段...
        </p>
        <div v-else class="grid grid-cols-2 gap-2">
          <button
            v-for="slot in rescheduleSlots"
            :key="slot.startTime"
            type="button"
            :disabled="!slot.available"
            class="rounded-xl border py-3 text-sm font-medium"
            :class="
              !slot.available
                ? 'cursor-not-allowed border-gray-100 bg-gray-100 text-gray-300'
                : rescheduleStartTime === slot.startTime
                  ? 'border-blue-500 bg-blue-600 text-white'
                  : 'border-gray-100 bg-gray-50 text-gray-700'
            "
            @click="rescheduleStartTime = slot.startTime"
          >
            <span>{{ slot.startTime }}-{{ slot.endTime }}</span>
            <span v-if="!slot.available" class="mt-0.5 block text-[11px]">已约满</span>
          </button>
        </div>

        <p
          v-if="rescheduleError"
          class="mt-3 rounded-lg bg-red-50 px-3 py-2 text-xs text-red-500"
        >
          {{ rescheduleError }}
        </p>

        <div class="mt-5 flex gap-3">
          <button
            type="button"
            class="flex-1 rounded-xl border border-gray-200 py-2.5 text-sm font-medium text-gray-600 active:bg-gray-50"
            @click="closeReschedule"
          >
            取消
          </button>
          <button
            type="button"
            :disabled="rescheduleSaving"
            class="flex-1 rounded-xl bg-blue-600 py-2.5 text-sm font-medium text-white active:opacity-80 disabled:opacity-60"
            @click="handleReschedule"
          >
            {{ rescheduleSaving ? '保存中...' : '确认改期' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { computed, onMounted, ref } from 'vue';
  import { useRoute } from 'vue-router';
  import AppHeader from '@/components/AppHeader.vue';
  import ConfirmDialog from '@/components/ConfirmDialog.vue';
  import EmptyState from '@/components/EmptyState.vue';
  import StatusBadge from '@/components/StatusBadge.vue';
  import { getRepositories } from '@/repositories';
  import {
    canModifyAppointment,
    cancelAppointment,
    listAvailableSlots,
    rescheduleAppointment,
  } from '@/services/appointments';
  import { useAuthStore } from '@/stores/auth';
  import type {
    Appointment,
    AppointmentStatus,
    Service,
    SlotAvailability,
    Store,
    Vehicle,
  } from '@/types';
  import { formatDateLabel, getNextDateOptions, todayString } from '@/utils/date';

  const statusHints: Record<AppointmentStatus, string> = {
    pending: '等待门店确认',
    confirmed: '门店已确认，请按时到店',
    completed: '服务已完成',
    cancelled: '预约已取消',
  };

  const repos = getRepositories();
  const route = useRoute();
  const auth = useAuthStore();

  const appointment = ref<Appointment | null>(null);
  const store = ref<Store | null>(null);
  const service = ref<Service | null>(null);
  const vehicle = ref<Vehicle | null>(null);
  const loading = ref(true);
  const error = ref('');
  const message = ref('');

  const cancelDialogOpen = ref(false);
  const rescheduleOpen = ref(false);
  const rescheduleDate = ref('');
  const rescheduleStartTime = ref('');
  const rescheduleSlots = ref<SlotAvailability[]>([]);
  const rescheduleLoading = ref(false);
  const rescheduleSaving = ref(false);
  const rescheduleError = ref('');

  const showCreated = computed(() => route.query.created === '1');
  const canModify = computed(
    () => appointment.value != null && canModifyAppointment(appointment.value.status),
  );
  const statusHint = computed(() =>
    appointment.value ? statusHints[appointment.value.status] : '',
  );
  const dateOptions = computed(() => getNextDateOptions(7));

  async function loadAppointment() {
    const id = Number(route.params.id);
    const found = await repos.appointments.findById(id);
    if (!found || !auth.user || found.userId !== auth.user.id) {
      appointment.value = null;
      return;
    }
    appointment.value = found;
    const [storeData, serviceData, vehicleData] = await Promise.all([
      repos.stores.findById(found.storeId),
      repos.services.findById(found.serviceId),
      repos.vehicles.findById(found.vehicleId),
    ]);
    store.value = storeData;
    service.value = serviceData;
    vehicle.value = vehicleData;
  }

  async function handleCancel() {
    if (!appointment.value || !auth.user) return;
    cancelDialogOpen.value = false;
    error.value = '';
    try {
      appointment.value = await cancelAppointment(
        repos,
        auth.user.id,
        appointment.value.id,
      );
      message.value = '预约已取消';
    } catch (err) {
      error.value = err instanceof Error ? err.message : '取消失败，请稍后重试';
    }
  }

  async function loadRescheduleSlots() {
    if (!appointment.value) return;
    rescheduleLoading.value = true;
    rescheduleError.value = '';
    try {
      rescheduleSlots.value = await listAvailableSlots(
        repos,
        appointment.value.storeId,
        rescheduleDate.value,
        appointment.value.id,
      );
    } catch (err) {
      rescheduleError.value = err instanceof Error ? err.message : '时段查询失败';
    } finally {
      rescheduleLoading.value = false;
    }
  }

  async function openReschedule() {
    if (!appointment.value) return;
    const today = todayString();
    rescheduleDate.value =
      appointment.value.date >= today ? appointment.value.date : today;
    rescheduleStartTime.value = '';
    rescheduleError.value = '';
    rescheduleOpen.value = true;
    await loadRescheduleSlots();
  }

  function closeReschedule() {
    if (rescheduleSaving.value) return;
    rescheduleOpen.value = false;
  }

  async function selectRescheduleDate(value: string) {
    if (rescheduleDate.value === value) return;
    rescheduleDate.value = value;
    rescheduleStartTime.value = '';
    await loadRescheduleSlots();
  }

  async function handleReschedule() {
    if (!appointment.value || !auth.user) return;
    rescheduleError.value = '';
    if (!rescheduleStartTime.value) {
      rescheduleError.value = '请选择新的预约时段';
      return;
    }
    rescheduleSaving.value = true;
    try {
      appointment.value = await rescheduleAppointment(
        repos,
        auth.user.id,
        appointment.value.id,
        { date: rescheduleDate.value, startTime: rescheduleStartTime.value },
      );
      rescheduleOpen.value = false;
      error.value = '';
      message.value = '改期成功';
    } catch (err) {
      rescheduleError.value = err instanceof Error ? err.message : '改期失败，请稍后重试';
    } finally {
      rescheduleSaving.value = false;
    }
  }

  onMounted(async () => {
    try {
      await loadAppointment();
    } finally {
      loading.value = false;
    }
  });
</script>
