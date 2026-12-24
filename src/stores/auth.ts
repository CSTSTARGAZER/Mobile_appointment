import { computed, ref } from 'vue';
import { defineStore } from 'pinia';
import type { LoginInput, RegisterInput, User } from '@/types';
import { getRepositories } from '@/repositories';
import {
  loginUser,
  logoutUser,
  registerUser,
  restoreSession,
} from '@/services/auth';

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null);
  const initialized = ref(false);

  const isLoggedIn = computed(() => user.value !== null);

  async function restore() {
    user.value = await restoreSession(getRepositories());
    initialized.value = true;
  }

  async function login(input: LoginInput) {
    user.value = await loginUser(getRepositories(), input);
  }

  async function register(input: RegisterInput) {
    user.value = await registerUser(getRepositories(), input);
  }

  async function logout() {
    await logoutUser(getRepositories());
    user.value = null;
  }

  return { user, initialized, isLoggedIn, restore, login, register, logout };
});
