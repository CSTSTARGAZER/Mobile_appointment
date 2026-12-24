import { mount } from '@vue/test-utils';
import { createPinia } from 'pinia';
import { createMemoryHistory, createRouter } from 'vue-router';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import LoginPage from '@/pages/auth/LoginPage.vue';
import RegisterPage from '@/pages/auth/RegisterPage.vue';
import { setRepositories } from '@/repositories';
import { createMockRepositories } from '@/repositories/mock';
import { useAuthStore } from '@/stores/auth';

function createTestRouter() {
  return createRouter({
    history: createMemoryHistory(),
    routes: [
      { path: '/', name: 'home', component: { template: '<div>home</div>' } },
      { path: '/login', name: 'login', component: LoginPage },
      { path: '/register', name: 'register', component: RegisterPage },
    ],
  });
}

async function mountPage(component: typeof LoginPage, path: string) {
  const pinia = createPinia();
  const router = createTestRouter();
  await router.push(path);
  await router.isReady();
  const wrapper = mount(component, {
    global: { plugins: [pinia, router] },
  });
  return { wrapper, router, pinia };
}

describe('auth pages', () => {
  beforeEach(() => {
    setRepositories(createMockRepositories({ seed: true }));
  });

  afterEach(() => {
    setRepositories(null);
  });

  it('logs in with demo account and redirects home', async () => {
    const { wrapper, router, pinia } = await mountPage(LoginPage, '/login');
    await wrapper.find('button:not([type="submit"])').trigger('click');
    expect((wrapper.find('#phone').element as HTMLInputElement).value).toBe('13800138000');

    await wrapper.find('form').trigger('submit');
    await vi.waitFor(() => expect(router.currentRoute.value.path).toBe('/'));
    expect(useAuthStore(pinia).user?.nickname).toBe('演示用户');
  });

  it('shows error message for wrong password', async () => {
    const { wrapper, router } = await mountPage(LoginPage, '/login');
    await wrapper.find('#phone').setValue('13800138000');
    await wrapper.find('#password').setValue('wrong-pass');
    await wrapper.find('form').trigger('submit');
    await vi.waitFor(() => expect(wrapper.text()).toContain('手机号或密码错误'));
    expect(router.currentRoute.value.path).toBe('/login');
  });

  it('registers a new user after confirming password', async () => {
    const { wrapper, router, pinia } = await mountPage(RegisterPage, '/register');
    await wrapper.find('#phone').setValue('13900139000');
    await wrapper.find('#nickname').setValue('新用户');
    await wrapper.find('#password').setValue('secret1');
    await wrapper.find('#confirm').setValue('secret2');
    await wrapper.find('form').trigger('submit');
    expect(wrapper.text()).toContain('两次输入的密码不一致');

    await wrapper.find('#confirm').setValue('secret1');
    await wrapper.find('form').trigger('submit');
    await vi.waitFor(() => expect(router.currentRoute.value.path).toBe('/'));
    expect(useAuthStore(pinia).user?.phone).toBe('13900139000');
  });
});
