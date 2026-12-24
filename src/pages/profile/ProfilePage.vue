<template>
  <div>
    <header class="bg-white px-4 pt-[calc(2rem+env(safe-area-inset-top))] pb-4">
      <h1 class="text-xl font-bold text-gray-900">我的</h1>
      <div class="mt-4 flex items-center gap-3">
        <div
          class="flex h-14 w-14 items-center justify-center rounded-full bg-blue-600 text-xl font-semibold text-white"
        >
          {{ avatarText }}
        </div>
        <div class="min-w-0">
          <p class="truncate text-base font-semibold text-gray-900">
            {{ auth.user?.nickname ?? '未登录' }}
          </p>
          <p class="mt-0.5 text-xs text-gray-400">{{ auth.user?.phone ?? '' }}</p>
        </div>
      </div>
    </header>

    <div class="space-y-4 p-4">
      <section class="overflow-hidden rounded-2xl bg-white shadow-sm">
        <RouterLink
          v-for="item in menuItems"
          :key="item.to"
          :to="item.to"
          class="flex items-center justify-between border-b border-gray-50 px-4 py-3.5 text-sm text-gray-700 last:border-b-0 active:bg-gray-50"
        >
          <span>{{ item.label }}</span>
          <span class="text-gray-300">&gt;</span>
        </RouterLink>
      </section>

      <section class="rounded-2xl bg-white p-4 shadow-sm">
        <p class="text-sm font-medium text-gray-700">关于</p>
        <p class="mt-1 text-xs leading-5 text-gray-400">
          汽车保养预约 APP · 课程设计演示版本。数据保存在本机，仅用于展示预约流程。
        </p>
      </section>

      <button
        type="button"
        class="w-full rounded-xl border border-red-200 bg-white py-3 text-sm font-medium text-red-500 active:bg-red-50"
        @click="logoutDialogOpen = true"
      >
        退出登录
      </button>
    </div>

    <ConfirmDialog
      :open="logoutDialogOpen"
      title="退出登录"
      message="确定要退出当前账号吗？"
      confirm-text="确定退出"
      cancel-text="取消"
      danger
      @confirm="handleLogout"
      @cancel="logoutDialogOpen = false"
    />
  </div>
</template>

<script setup lang="ts">
  import { computed, ref } from 'vue';
  import { useRouter } from 'vue-router';
  import ConfirmDialog from '@/components/ConfirmDialog.vue';
  import { useAuthStore } from '@/stores/auth';

  const auth = useAuthStore();
  const router = useRouter();
  const logoutDialogOpen = ref(false);

  const menuItems = [
    { label: '我的车辆', to: '/vehicles' },
    { label: '我的预约', to: '/appointments' },
    { label: '服务项目', to: '/services' },
    { label: '门店列表', to: '/stores' },
  ];

  const avatarText = computed(() => auth.user?.nickname.slice(0, 1) ?? '车');

  async function handleLogout() {
    logoutDialogOpen.value = false;
    await auth.logout();
    await router.replace('/login');
  }
</script>
