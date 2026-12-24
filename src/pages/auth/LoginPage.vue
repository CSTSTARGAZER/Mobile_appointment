<template>
  <div class="mx-auto flex min-h-screen max-w-md flex-col bg-white px-6 pt-16 pb-10">
    <div class="mb-8">
      <div class="mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-blue-600 text-white">
        <svg
          viewBox="0 0 24 24"
          class="h-8 w-8"
          fill="none"
          stroke="currentColor"
          stroke-width="1.8"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <path d="M5 16l1.5-5.5A2 2 0 018.4 9h7.2a2 2 0 011.9 1.5L19 16M4 16h16v3H4zM7 19v1M17 19v1M7.5 13h.01M16.5 13h.01" />
        </svg>
      </div>
      <h1 class="text-2xl font-bold text-gray-900">汽车保养预约</h1>
      <p class="mt-1 text-sm text-gray-400">选门店、选服务，在线预约更省心</p>
    </div>

    <form class="space-y-4" @submit.prevent="handleSubmit">
      <div>
        <label class="mb-1 block text-sm text-gray-600" for="phone">手机号</label>
        <input
          id="phone"
          v-model="phone"
          type="tel"
          inputmode="numeric"
          autocomplete="username"
          maxlength="11"
          placeholder="请输入 11 位手机号"
          class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
        />
      </div>
      <div>
        <label class="mb-1 block text-sm text-gray-600" for="password">密码</label>
        <input
          id="password"
          v-model="password"
          type="password"
          autocomplete="current-password"
          placeholder="请输入密码"
          class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
        />
      </div>
      <p v-if="error" class="rounded-lg bg-red-50 px-3 py-2 text-xs text-red-500">{{ error }}</p>
      <button
        type="submit"
        :disabled="loading"
        class="w-full rounded-xl bg-blue-600 py-3 text-sm font-medium text-white active:opacity-80 disabled:opacity-60"
      >
        {{ loading ? '登录中...' : '登录' }}
      </button>
    </form>

    <div class="mt-4 flex items-center justify-between text-sm">
      <span class="text-gray-400">还没有账号？</span>
      <RouterLink to="/register" class="font-medium text-blue-600">立即注册</RouterLink>
    </div>

    <div class="mt-8 rounded-xl bg-blue-50 p-4 text-xs text-blue-700">
      <p class="font-medium">演示账号</p>
      <p class="mt-1">手机号：13800138000　密码：123456</p>
      <button
        type="button"
        class="mt-2 rounded-lg bg-white px-3 py-1.5 font-medium text-blue-600 shadow-sm active:bg-blue-100"
        @click="fillDemo"
      >
        一键填入演示账号
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { ref } from 'vue';
  import { useRoute, useRouter } from 'vue-router';
  import { useAuthStore } from '@/stores/auth';
  import { DEMO_PASSWORD, DEMO_PHONE } from '@/db/seed';

  const auth = useAuthStore();
  const route = useRoute();
  const router = useRouter();

  const phone = ref('');
  const password = ref('');
  const error = ref('');
  const loading = ref(false);

  function fillDemo() {
    phone.value = DEMO_PHONE;
    password.value = DEMO_PASSWORD;
    error.value = '';
  }

  async function handleSubmit() {
    error.value = '';
    loading.value = true;
    try {
      await auth.login({ phone: phone.value, password: password.value });
      const redirect = typeof route.query.redirect === 'string' ? route.query.redirect : '/';
      await router.replace(redirect);
    } catch (err) {
      error.value = err instanceof Error ? err.message : '登录失败，请稍后重试';
    } finally {
      loading.value = false;
    }
  }
</script>
