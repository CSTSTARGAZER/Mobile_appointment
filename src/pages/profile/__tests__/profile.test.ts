import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import ProfilePage from '@/pages/profile/ProfilePage.vue';
import { setRepositories } from '@/repositories';
import { findButton, mountWithRouter, setupTestEnv } from '@/test-utils';

const routes = [
  { path: '/', name: 'home', component: { template: '<div>home</div>' } },
  { path: '/profile', name: 'profile', component: ProfilePage },
  { path: '/login', name: 'login', component: { template: '<div>login</div>' } },
  { path: '/vehicles', name: 'vehicles', component: { template: '<div>vehicles</div>' } },
  { path: '/appointments', name: 'appointments', component: { template: '<div>appointments</div>' } },
  { path: '/services', name: 'services', component: { template: '<div>services</div>' } },
  { path: '/stores', name: 'stores', component: { template: '<div>stores</div>' } },
];

describe('ProfilePage', () => {
  beforeEach(() => {
    setupTestEnv();
  });

  afterEach(() => {
    setRepositories(null);
  });

  it('shows user info and logs out after confirmation', async () => {
    const { wrapper, router, pinia } = await mountWithRouter(ProfilePage, {
      path: '/profile',
      routes,
      loggedIn: true,
    });

    expect(wrapper.text()).toContain('演示用户');
    expect(wrapper.text()).toContain('13800138000');

    await findButton(wrapper, '退出登录').trigger('click');
    expect(wrapper.text()).toContain('确定要退出当前账号吗');
    await findButton(wrapper, '确定退出').trigger('click');

    await vi.waitFor(() => expect(router.currentRoute.value.path).toBe('/login'));
    const { useAuthStore } = await import('@/stores/auth');
    expect(useAuthStore(pinia).user).toBeNull();
  });
});
