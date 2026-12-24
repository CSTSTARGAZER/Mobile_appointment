<template>
  <div class="mx-auto flex min-h-screen max-w-md flex-col bg-white px-6 pt-12 pb-10">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-gray-900">注册账号</h1>
      <p class="mt-1 text-sm text-gray-400">注册后即可预约门店保养服务</p>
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
        <label class="mb-1 block text-sm text-gray-600" for="nickname">昵称（选填）</label>
        <input
          id="nickname"
          v-model="nickname"
          type="text"
          autocomplete="nickname"
          maxlength="20"
          placeholder="不填将自动生成"
          class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
        />
      </div>
      <div>
        <label class="mb-1 block text-sm text-gray-600" for="password">密码</label>
        <input
          id="password"
          v-model="password"
          type="password"
          autocomplete="new-password"
          placeholder="至少 6 位"
          class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
        />
      </div>
      <div>
        <label class="mb-1 block text-sm text-gray-600" for="confirm">确认密码</label>
        <input
          id="confirm"
          v-model="confirmPassword"
          type="password"
          autocomplete="new-password"
          placeholder="请再次输入密码"
          class="w-full rounded-xl border border-gray-200 px-4 py-3 text-sm outline-none focus:border-blue-500"
        />
      </div>
      <p v-if="error" class="rounded-lg bg-red-50 px-3 py-2 text-xs text-red-500">{{ error }}</p>
      <button
        type="submit"
        :disabled="loading"
        class="w-full rounded-xl bg-blue-600 py-3 text-sm font-medium text-white active:opacity-80 disabled:opacity-60"
      >
        {{ loading ? '注册中...' : '注册并登录' }}
      </button>
    </form>

    <div class="mt-4 flex items-center justify-between text-sm">
      <span class="text-gray-400">已有账号？</span>
      <RouterLink to="/login" class="font-medium text-blue-600">返回登录</RouterLink>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { ref } from 'vue';
  import { useRouter } from 'vue-router';
  import { useAuthStore } from '@/stores/auth';

  const auth = useAuthStore();
  const router = useRouter();

  const phone = ref('');
  const nickname = ref('');
  const password = ref('');
  const confirmPassword = ref('');
  const error = ref('');
  const loading = ref(false);

  async function handleSubmit() {
    error.value = '';
    if (password.value !== confirmPassword.value) {
      error.value = '两次输入的密码不一致';
      return;
    }
    loading.value = true;
    try {
      await auth.register({
        phone: phone.value,
        password: password.value,
        nickname: nickname.value,
      });
      await router.replace('/');
    } catch (err) {
      error.value = err instanceof Error ? err.message : '注册失败，请稍后重试';
    } finally {
      loading.value = false;
    }
  }
</script>
