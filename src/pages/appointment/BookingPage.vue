<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-28">
    <AppHeader title="预约保养" />

    <div class="flex items-start justify-between px-3 py-3">
      <div
        v-for="(label, index) in stepLabels"
        :key="label"
        class="flex flex-1 flex-col items-center gap-1"
      >
        <span
          class="flex h-6 w-6 items-center justify-center rounded-full text-xs font-medium"
          :class="
            step > index + 1
              ? 'bg-blue-600 text-white'
              : step === index + 1
                ? 'bg-blue-100 text-blue-600'
                : 'bg-gray-200 text-gray-400'
          "
        >
          {{ index + 1 }}
        </span>
        <span
          class="text-[11px]"
          :class="step >= index + 1 ? 'text-gray-700' : 'text-gray-400'"
        >
          {{ label }}
        </span>
      </div>
    </div>

    <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>

    <div v-else class="space-y-3 px-4">
      <!-- 步骤 1：选择门店 -->
      <template v-if="step === 1">
        <p class="text-sm text-gray-500">请选择预约门店</p>
        <button
          v-for="store in stores"
          :key="store.id"
          type="button"
          class="block w-full rounded-2xl border p-4 text-left"
          :class="
            booking.storeId === store.id
              ? 'border-blue-500 bg-blue-50'
              : 'border-gray-100 bg-white'
          "
          @click="selectStore(store.id)"
        >
          <div class="flex items-center justify-between">
            <span class="text-sm font-semibold text-gray-900">{{ store.name }}</span>
            <span v-if="booking.storeId === store.id" class="text-xs font-medium text-blue-600">
              已选择
            </span>
          </div>
          <p class="mt-1 text-xs text-gray-500">{{ store.address }}</p>
          <p class="mt-1 text-xs text-gray-400">
            营业时间 {{ formatBusinessHours(store.businessHours) }}
          </p>
        </button>
      </template>

      <!-- 步骤 2：选择服务 -->
      <template v-else-if="step === 2">
        <p class="text-sm text-gray-500">
          当前门店：{{ selectedStore?.name }}，请选择服务项目
        </p>
        <EmptyState
          v-if="availableServices.length === 0"
          title="该门店暂无可预约服务"
          description="请返回上一步选择其他门店"
        />
        <button
          v-for="service in availableServices"
          :key="service.id"
          type="button"
          class="block w-full rounded-2xl border p-4 text-left"
          :class="
            booking.serviceId === service.id
              ? 'border-blue-500 bg-blue-50'
              : 'border-gray-100 bg-white'
          "
          @click="booking.serviceId = service.id"
        >
          <div class="flex items-start justify-between gap-2">
            <div>
              <p class="text-sm font-semibold text-gray-900">{{ service.name }}</p>
              <p class="mt-1 text-xs text-gray-400">
                {{ service.category }} · 约 {{ service.durationMin }} 分钟
              </p>
            </div>
            <span class="shrink-0 text-sm font-semibold text-blue-600">¥{{ service.price }}</span>
          </div>
          <p class="mt-2 text-xs leading-5 text-gray-500">{{ service.description }}</p>
        </button>
      </template>

      <!-- 步骤 3：选择车辆 -->
      <template v-else-if="step === 3">
        <div class="flex items-center justify-between">
          <p class="text-sm text-gray-500">请选择预约车辆</p>
          <RouterLink to="/vehicles/new?redirect=/booking" class="text-xs text-blue-600">
            + 添加车辆
          </RouterLink>
        </div>
        <EmptyState
          v-if="vehicles.length === 0"
          title="还没有车辆"
          description="请先添加车辆后再预约"
        >
          <RouterLink
            to="/vehicles/new?redirect=/booking"
            class="inline-block rounded-xl bg-blue-600 px-5 py-2.5 text-sm font-medium text-white"
          >
            添加车辆
          </RouterLink>
        </EmptyState>
        <button
          v-for="vehicle in vehicles"
          :key="vehicle.id"
          type="button"
          class="block w-full rounded-2xl border p-4 text-left"
          :class="
            booking.vehicleId === vehicle.id
              ? 'border-blue-500 bg-blue-50'
              : 'border-gray-100 bg-white'
          "
          @click="booking.vehicleId = vehicle.id"
        >
          <div class="flex items-center justify-between">
            <p class="text-sm font-semibold text-gray-900">
              {{ vehicle.brand }} {{ vehicle.model }}
            </p>
            <span v-if="booking.vehicleId === vehicle.id" class="text-xs font-medium text-blue-600">
              已选择
            </span>
          </div>
          <p class="mt-1 text-xs text-gray-500">
            {{ vehicle.plateNo }} · 当前里程 {{ vehicle.mileage }} km
          </p>
        </button>
      </template>

      <!-- 步骤 4：选择日期和时段 -->
      <template v-else-if="step === 4">
        <div>
          <p class="mb-2 text-sm text-gray-500">选择预约日期</p>
          <div class="flex gap-2 overflow-x-auto pb-1">
            <button
              v-for="option in dateOptions"
              :key="option.value"
              type="button"
              class="flex w-16 shrink-0 flex-col items-center rounded-xl border py-2"
              :class="
                booking.date === option.value
                  ? 'border-blue-500 bg-blue-50 text-blue-600'
                  : 'border-gray-100 bg-white text-gray-600'
              "
              @click="selectDate(option.value)"
            >
              <span class="text-xs font-medium">{{ option.day }}</span>
              <span class="mt-0.5 text-[11px] opacity-70">{{ option.date }}</span>
            </button>
          </div>
        </div>

        <div>
          <p class="mb-2 text-sm text-gray-500">选择预约时段</p>
          <p v-if="!booking.date" class="rounded-xl bg-white p-4 text-xs text-gray-400">
            请先选择日期
          </p>
          <p
            v-else-if="slotsLoading"
            class="rounded-xl bg-white p-4 text-center text-xs text-gray-400"
          >
            正在查询可预约时段...
          </p>
          <div v-else class="grid grid-cols-2 gap-2">
            <button
              v-for="slot in availableSlots"
              :key="slot.startTime"
              type="button"
              :disabled="!slot.available"
              class="rounded-xl border py-3 text-sm font-medium"
              :class="
                !slot.available
                  ? 'cursor-not-allowed border-gray-100 bg-gray-100 text-gray-300'
                  : booking.startTime === slot.startTime
                    ? 'border-blue-500 bg-blue-600 text-white'
                    : 'border-gray-100 bg-white text-gray-700'
              "
              @click="booking.startTime = slot.startTime"
            >
              <span>{{ slot.startTime }}-{{ slot.endTime }}</span>
              <span v-if="!slot.available" class="mt-0.5 block text-[11px]">已约满</span>
            </button>
          </div>
        </div>
      </template>

      <!-- 步骤 5：确认信息 -->
      <template v-else>
        <section class="rounded-2xl bg-white p-4 shadow-sm">
          <h2 class="mb-3 text-base font-semibold text-gray-900">确认预约信息</h2>
          <dl class="space-y-3 text-sm">
            <div class="flex justify-between gap-4">
              <dt class="shrink-0 text-gray-400">门店</dt>
              <dd class="text-right text-gray-800">{{ selectedStore?.name }}</dd>
            </div>
            <div class="flex justify-between gap-4">
              <dt class="shrink-0 text-gray-400">服务</dt>
              <dd class="text-right text-gray-800">
                {{ selectedService?.name }}（¥{{ selectedService?.price }}）
              </dd>
            </div>
            <div class="flex justify-between gap-4">
              <dt class="shrink-0 text-gray-400">车辆</dt>
              <dd class="text-right text-gray-800">
                {{ selectedVehicle?.brand }} {{ selectedVehicle?.model }}
                （{{ selectedVehicle?.plateNo }}）
              </dd>
            </div>
            <div class="flex justify-between gap-4">
              <dt class="shrink-0 text-gray-400">时间</dt>
              <dd class="text-right text-gray-800">
                {{ formatDateLabel(booking.date) }} {{ booking.startTime }}-{{
                  selectedSlot?.endTime
                }}
              </dd>
            </div>
          </dl>
        </section>

        <section class="rounded-2xl bg-white p-4 shadow-sm">
          <label class="mb-2 block text-sm font-medium text-gray-700" for="remark">
            备注（选填）
          </label>
          <textarea
            id="remark"
            v-model="booking.remark"
            rows="3"
            maxlength="200"
            placeholder="例如：车辆有异响、需要提前联系等"
            class="w-full resize-none rounded-xl border border-gray-200 p-3 text-sm outline-none focus:border-blue-500"
          ></textarea>
        </section>
      </template>
    </div>

    <div
      class="fixed inset-x-0 bottom-0 z-30 mx-auto max-w-md border-t border-gray-100 bg-white px-4 pt-3 pb-[calc(0.75rem+env(safe-area-inset-bottom))]"
    >
      <p v-if="error" class="mb-2 rounded-lg bg-red-50 px-3 py-2 text-xs text-red-500">
        {{ error }}
      </p>
      <div class="flex gap-3">
        <button
          v-if="step > 1"
          type="button"
          class="flex-1 rounded-xl border border-gray-200 py-3 text-sm font-medium text-gray-600 active:bg-gray-50"
          @click="prevStep"
        >
          上一步
        </button>
        <button
          type="button"
          :disabled="submitting"
          class="flex-1 rounded-xl bg-blue-600 py-3 text-sm font-medium text-white active:opacity-80 disabled:opacity-60"
          @click="nextStep"
        >
          {{ step === 5 ? (submitting ? '提交中...' : '提交预约') : '下一步' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { computed, onMounted, ref } from 'vue';
  import { useRoute, useRouter } from 'vue-router';
  import AppHeader from '@/components/AppHeader.vue';
  import EmptyState from '@/components/EmptyState.vue';
  import { getRepositories } from '@/repositories';
  import { createAppointment, listAvailableSlots } from '@/services/appointments';
  import { useAuthStore } from '@/stores/auth';
  import { useBookingStore } from '@/stores/booking';
  import type { Service, SlotAvailability, Store, Vehicle } from '@/types';
  import {
    dateStringFromToday,
    formatBusinessHours,
    formatDateLabel,
    getNextDateOptions,
  } from '@/utils/date';

  const stepLabels = ['门店', '服务', '车辆', '时间', '确认'];

  const repos = getRepositories();
  const route = useRoute();
  const router = useRouter();
  const auth = useAuthStore();
  const booking = useBookingStore();

  const step = ref(1);
  const loading = ref(true);
  const submitting = ref(false);
  const slotsLoading = ref(false);
  const error = ref('');

  const stores = ref<Store[]>([]);
  const services = ref<Service[]>([]);
  const availableServices = ref<Service[]>([]);
  const vehicles = ref<Vehicle[]>([]);
  const availableSlots = ref<SlotAvailability[]>([]);

  const selectedStore = computed(
    () => stores.value.find((store) => store.id === booking.storeId) ?? null,
  );
  const selectedService = computed(
    () => services.value.find((service) => service.id === booking.serviceId) ?? null,
  );
  const selectedVehicle = computed(
    () => vehicles.value.find((vehicle) => vehicle.id === booking.vehicleId) ?? null,
  );
  const selectedSlot = computed(
    () => availableSlots.value.find((slot) => slot.startTime === booking.startTime) ?? null,
  );

  const dateOptions = computed(() => getNextDateOptions(7));

  async function loadSlots() {
    if (!booking.storeId || !booking.date) {
      availableSlots.value = [];
      return;
    }
    slotsLoading.value = true;
    try {
      availableSlots.value = await listAvailableSlots(repos, booking.storeId, booking.date);
    } catch (err) {
      error.value = err instanceof Error ? err.message : '时段查询失败';
    } finally {
      slotsLoading.value = false;
    }
  }

  async function selectStore(storeId: number) {
    error.value = '';
    booking.storeId = storeId;
    booking.startTime = '';
    availableSlots.value = [];
    const list = await repos.stores.listServices(storeId);
    availableServices.value = list;
    if (booking.serviceId != null && !list.some((service) => service.id === booking.serviceId)) {
      booking.serviceId = null;
    }
    if (booking.date) {
      await loadSlots();
    }
  }

  async function selectDate(value: string) {
    error.value = '';
    if (booking.date === value) return;
    booking.date = value;
    booking.startTime = '';
    await loadSlots();
  }

  function prevStep() {
    error.value = '';
    if (step.value > 1) step.value -= 1;
  }

  async function nextStep() {
    error.value = '';
    if (step.value === 1) {
      if (!booking.storeId) {
        error.value = '请选择门店';
        return;
      }
      step.value = 2;
    } else if (step.value === 2) {
      if (!booking.serviceId) {
        error.value = '请选择服务项目';
        return;
      }
      step.value = 3;
    } else if (step.value === 3) {
      if (!booking.vehicleId) {
        error.value = '请选择车辆';
        return;
      }
      step.value = 4;
    } else if (step.value === 4) {
      if (!booking.date) {
        error.value = '请选择预约日期';
        return;
      }
      if (!booking.startTime) {
        error.value = '请选择预约时段';
        return;
      }
      step.value = 5;
    } else {
      await submit();
    }
  }

  async function submit() {
    if (!auth.user) return;
    submitting.value = true;
    try {
      const created = await createAppointment(repos, auth.user.id, {
        storeId: booking.storeId!,
        serviceId: booking.serviceId!,
        vehicleId: booking.vehicleId!,
        date: booking.date,
        startTime: booking.startTime,
        remark: booking.remark,
      });
      booking.reset();
      await router.replace({
        path: `/appointments/${created.id}`,
        query: { created: '1' },
      });
    } catch (err) {
      error.value = err instanceof Error ? err.message : '提交失败，请稍后重试';
    } finally {
      submitting.value = false;
    }
  }

  onMounted(async () => {
    try {
      const [storeList, serviceList, vehicleList] = await Promise.all([
        repos.stores.list(),
        repos.services.list(),
        auth.user ? repos.vehicles.listByUser(auth.user.id) : Promise.resolve([]),
      ]);
      stores.value = storeList;
      services.value = serviceList;
      vehicles.value = vehicleList;

      if (
        booking.vehicleId != null &&
        !vehicleList.some((vehicle) => vehicle.id === booking.vehicleId)
      ) {
        booking.vehicleId = null;
      }
      if (booking.date && booking.date < dateStringFromToday(0)) {
        booking.date = '';
        booking.startTime = '';
      }

      const queryStoreId = Number(route.query.storeId);
      const queryServiceId = Number(route.query.serviceId);
      if (Number.isFinite(queryStoreId) && storeList.some((store) => store.id === queryStoreId)) {
        await selectStore(queryStoreId);
      } else if (
        booking.storeId != null &&
        storeList.some((store) => store.id === booking.storeId)
      ) {
        await selectStore(booking.storeId);
      }
      if (Number.isFinite(queryServiceId) && serviceList.some((s) => s.id === queryServiceId)) {
        if (
          booking.storeId == null ||
          availableServices.value.some((service) => service.id === queryServiceId)
        ) {
          booking.serviceId = queryServiceId;
        }
      }
      if (booking.storeId && booking.serviceId && booking.vehicleId) {
        step.value = 4;
      } else if (booking.storeId && booking.serviceId) {
        step.value = 3;
      } else if (booking.storeId) {
        step.value = 2;
      }
    } finally {
      loading.value = false;
    }
  });
</script>
