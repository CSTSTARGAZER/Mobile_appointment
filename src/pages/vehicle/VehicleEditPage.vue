<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-6">
    <AppHeader :title="isEdit ? '编辑车辆' : '添加车辆'" />

    <p v-if="loading" class="py-10 text-center text-sm text-gray-400">加载中...</p>
    <EmptyState v-else-if="notFound" title="车辆不存在" description="请返回车辆列表重新选择" />

    <form v-else class="space-y-4 p-4" @submit.prevent="handleSubmit">
      <section class="space-y-4 rounded-2xl bg-white p-4 shadow-sm">
        <div>
          <label class="mb-1 block text-sm text-gray-600" for="brand">车辆品牌</label>
          <input
            id="brand"
            v-model="brand"
            type="text"
            maxlength="20"
            placeholder="例如：大众"
            class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
          />
        </div>
        <div>
          <label class="mb-1 block text-sm text-gray-600" for="model">车辆型号</label>
          <input
            id="model"
            v-model="model"
            type="text"
            maxlength="30"
            placeholder="例如：朗逸"
            class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
          />
        </div>
        <div>
          <label class="mb-1 block text-sm text-gray-600" for="plateNo">车牌号</label>
          <input
            id="plateNo"
            v-model="plateNo"
            type="text"
            maxlength="10"
            placeholder="例如：京A12345"
            class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm uppercase outline-none focus:border-blue-500"
          />
        </div>
        <div>
          <label class="mb-1 block text-sm text-gray-600" for="mileage">当前里程（km）</label>
          <input
            id="mileage"
            v-model="mileageInput"
            type="number"
            inputmode="numeric"
            min="0"
            step="1"
            placeholder="例如：32000"
            class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
          />
        </div>
      </section>

      <p v-if="error" class="rounded-xl bg-red-50 px-4 py-3 text-xs text-red-500">
        {{ error }}
      </p>

      <button
        type="submit"
        :disabled="saving"
        class="w-full rounded-xl bg-blue-600 py-3 text-sm font-medium text-white active:opacity-80 disabled:opacity-60"
      >
        {{ saving ? '保存中...' : '保存' }}
      </button>
    </form>
  </div>
</template>

<script setup lang="ts">
  import { computed, onMounted, ref } from 'vue';
  import { useRoute, useRouter } from 'vue-router';
  import AppHeader from '@/components/AppHeader.vue';
  import EmptyState from '@/components/EmptyState.vue';
  import { getRepositories } from '@/repositories';
  import { createVehicle, updateVehicle } from '@/services/vehicles';
  import { useAuthStore } from '@/stores/auth';

  const route = useRoute();
  const router = useRouter();
  const auth = useAuthStore();

  const isEdit = computed(() => route.params.id != null);
  const loading = ref(false);
  const notFound = ref(false);
  const saving = ref(false);
  const error = ref('');

  const brand = ref('');
  const model = ref('');
  const plateNo = ref('');
  const mileageInput = ref('');

  async function handleSubmit() {
    if (!auth.user) return;
    error.value = '';
    const rawMileage = String(mileageInput.value ?? '').trim();
    if (rawMileage === '') {
      error.value = '请输入当前里程';
      return;
    }
    const mileage = Number(rawMileage);
    saving.value = true;
    try {
      const repos = getRepositories();
      const input = { brand: brand.value, model: model.value, plateNo: plateNo.value, mileage };
      if (isEdit.value) {
        await updateVehicle(repos, auth.user.id, Number(route.params.id), input);
      } else {
        await createVehicle(repos, auth.user.id, input);
      }
      const redirect = typeof route.query.redirect === 'string' ? route.query.redirect : '/vehicles';
      await router.replace(redirect);
    } catch (err) {
      error.value = err instanceof Error ? err.message : '保存失败，请稍后重试';
    } finally {
      saving.value = false;
    }
  }

  onMounted(async () => {
    if (!isEdit.value || !auth.user) return;
    loading.value = true;
    try {
      const vehicle = await getRepositories().vehicles.findById(Number(route.params.id));
      if (!vehicle || vehicle.userId !== auth.user.id) {
        notFound.value = true;
        return;
      }
      brand.value = vehicle.brand;
      model.value = vehicle.model;
      plateNo.value = vehicle.plateNo;
      mileageInput.value = String(vehicle.mileage);
    } finally {
      loading.value = false;
    }
  });
</script>
