import { flushPromises } from '@vue/test-utils';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import BookingPage from '@/pages/appointment/BookingPage.vue';
import { setRepositories } from '@/repositories';
import type { Repositories } from '@/repositories/types';
import { findButton, mountWithRouter, setupTestEnv } from '@/test-utils';

const routes = [
  { path: '/', name: 'home', component: { template: '<div>home</div>' } },
  { path: '/booking', name: 'booking', component: BookingPage },
  { path: '/appointments/:id', name: 'appointment-detail', component: { template: '<div>detail</div>' } },
  { path: '/vehicles/new', name: 'vehicle-new', component: { template: '<div>new</div>' } },
];

describe('BookingPage', () => {
  let repos: Repositories;

  beforeEach(() => {
    repos = setupTestEnv();
  });

  afterEach(() => {
    setRepositories(null);
  });

  it('completes the booking flow and creates a pending appointment', async () => {
    const { wrapper, router } = await mountWithRouter(BookingPage, {
      path: '/booking?storeId=1',
      routes,
      loggedIn: true,
    });

    await vi.waitFor(() => expect(wrapper.text()).toContain('基础小保养'));
    await findButton(wrapper, '基础小保养').trigger('click');
    await findButton(wrapper, '下一步').trigger('click');
    await flushPromises();

    expect(wrapper.text()).toContain('请选择预约车辆');
    await findButton(wrapper, '大众 朗逸').trigger('click');
    await findButton(wrapper, '下一步').trigger('click');
    await flushPromises();

    expect(wrapper.text()).toContain('选择预约日期');
    await findButton(wrapper, '今天').trigger('click');
    await vi.waitFor(() => expect(wrapper.text()).toContain('09:00-11:00'));
    await findButton(wrapper, '09:00-11:00').trigger('click');
    await findButton(wrapper, '下一步').trigger('click');
    await flushPromises();

    expect(wrapper.text()).toContain('确认预约信息');
    await wrapper.find('#remark').setValue('请提前电话联系');
    await findButton(wrapper, '提交预约').trigger('click');

    await vi.waitFor(() =>
      expect(router.currentRoute.value.path).toBe('/appointments/5'),
    );
    expect(router.currentRoute.value.query.created).toBe('1');

    const created = await repos.appointments.findById(5);
    expect(created?.status).toBe('pending');
    expect(created?.remark).toBe('请提前电话联系');
    expect(created?.startTime).toBe('09:00');
  });

  it('marks occupied slots as unavailable and blocks booking without a slot', async () => {
    const { wrapper } = await mountWithRouter(BookingPage, {
      path: '/booking?storeId=1&serviceId=1',
      routes,
      loggedIn: true,
    });

    await vi.waitFor(() => expect(wrapper.text()).toContain('请选择预约车辆'));
    await findButton(wrapper, '大众 朗逸').trigger('click');
    await findButton(wrapper, '下一步').trigger('click');
    await flushPromises();

    await findButton(wrapper, '明天').trigger('click');
    await vi.waitFor(() => expect(wrapper.text()).toContain('已约满'));

    const fullSlot = findButton(wrapper, '09:00-11:00');
    expect(fullSlot.attributes('disabled')).toBeDefined();
    await findButton(wrapper, '下一步').trigger('click');
    expect(wrapper.text()).toContain('请选择预约时段');
    expect(wrapper.text()).not.toContain('确认预约信息');
  });
});
