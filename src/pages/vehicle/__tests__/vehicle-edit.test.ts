import { flushPromises } from '@vue/test-utils';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import VehicleEditPage from '@/pages/vehicle/VehicleEditPage.vue';
import { setRepositories } from '@/repositories';
import type { Repositories } from '@/repositories/types';
import { mountWithRouter, setupTestEnv } from '@/test-utils';

const routes = [
  { path: '/', name: 'home', component: { template: '<div>home</div>' } },
  { path: '/vehicles', name: 'vehicles', component: { template: '<div>list</div>' } },
  { path: '/vehicles/new', name: 'vehicle-new', component: VehicleEditPage },
  { path: '/vehicles/:id/edit', name: 'vehicle-edit', component: VehicleEditPage },
  { path: '/booking', name: 'booking', component: { template: '<div>booking</div>' } },
];

describe('VehicleEditPage', () => {
  let repos: Repositories;

  beforeEach(() => {
    repos = setupTestEnv();
  });

  afterEach(() => {
    setRepositories(null);
  });

  it('creates a vehicle and redirects to the target page', async () => {
    const { wrapper, router } = await mountWithRouter(VehicleEditPage, {
      path: '/vehicles/new?redirect=/vehicles',
      routes,
      loggedIn: true,
    });

    await wrapper.find('#brand').setValue('丰田');
    await wrapper.find('#model').setValue('凯美瑞');
    await wrapper.find('#plateNo').setValue('京c11111');
    await wrapper.find('#mileage').setValue('8000');
    await wrapper.find('form').trigger('submit');

    await vi.waitFor(() => expect(router.currentRoute.value.path).toBe('/vehicles'));
    const vehicles = await repos.vehicles.listByUser(1);
    const created = vehicles.find((item) => item.plateNo === '京C11111');
    expect(created).toBeTruthy();
    expect(created?.mileage).toBe(8000);
  });

  it('shows validation errors and loads existing vehicle for editing', async () => {
    const { wrapper, router } = await mountWithRouter(VehicleEditPage, {
      path: '/vehicles/1/edit',
      routes,
      loggedIn: true,
    });

    await vi.waitFor(() =>
      expect((wrapper.find('#brand').element as HTMLInputElement).value).toBe('大众'),
    );
    expect((wrapper.find('#plateNo').element as HTMLInputElement).value).toBe('京A12345');

    await wrapper.find('#mileage').setValue('');
    await wrapper.find('form').trigger('submit');
    expect(wrapper.text()).toContain('请输入当前里程');

    await wrapper.find('#mileage').setValue('35000');
    await wrapper.find('form').trigger('submit');
    await vi.waitFor(() => expect(router.currentRoute.value.path).toBe('/vehicles'));
    expect((await repos.vehicles.findById(1))?.mileage).toBe(35000);
    await flushPromises();
  });
});
