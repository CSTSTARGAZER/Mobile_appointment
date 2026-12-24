import { flushPromises, mount, type VueWrapper } from '@vue/test-utils';
import { createPinia, type Pinia } from 'pinia';
import {
  createMemoryHistory,
  createRouter,
  type RouteRecordRaw,
  type Router,
} from 'vue-router';
import type { Component } from 'vue';
import { setRepositories } from '@/repositories';
import { createMockRepositories } from '@/repositories/mock';
import type { Repositories } from '@/repositories/types';
import { useAuthStore } from '@/stores/auth';
import { DEMO_PASSWORD, DEMO_PHONE } from '@/db/seed';

export function setupTestEnv(): Repositories {
  const repos = createMockRepositories({ seed: true });
  setRepositories(repos);
  return repos;
}

export async function loginDemo(pinia: Pinia) {
  const auth = useAuthStore(pinia);
  await auth.login({ phone: DEMO_PHONE, password: DEMO_PASSWORD });
  return auth;
}

export async function mountWithRouter(
  component: Component,
  options: {
    path: string;
    routes: RouteRecordRaw[];
    pinia?: Pinia;
    loggedIn?: boolean;
  },
): Promise<{ wrapper: VueWrapper; router: Router; pinia: Pinia }> {
  const pinia = options.pinia ?? createPinia();
  if (options.loggedIn) {
    await loginDemo(pinia);
  }
  const router = createRouter({
    history: createMemoryHistory(),
    routes: options.routes,
  });
  await router.push(options.path);
  await router.isReady();
  const wrapper = mount(component, {
    global: { plugins: [pinia, router] },
  });
  await flushPromises();
  return { wrapper, router, pinia };
}

export function findButton(wrapper: VueWrapper, text: string) {
  const button = wrapper.findAll('button').find((item) => item.text().includes(text));
  if (!button) {
    throw new Error(`未找到按钮：${text}`);
  }
  return button;
}
