import { flushPromises } from '@vue/test-utils';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import AppointmentDetailPage from '@/pages/appointment/AppointmentDetailPage.vue';
import { setRepositories } from '@/repositories';
import type { Repositories } from '@/repositories/types';
import { findButton, mountWithRouter, setupTestEnv } from '@/test-utils';

const routes = [
  { path: '/', name: 'home', component: { template: '<div>home</div>' } },
  { path: '/appointments', name: 'appointments', component: { template: '<div>list</div>' } },
  {
    path: '/appointments/:id',
    name: 'appointment-detail',
    component: AppointmentDetailPage,
  },
];

describe('AppointmentDetailPage', () => {
  let repos: Repositories;

  beforeEach(() => {
    repos = setupTestEnv();
  });

  afterEach(() => {
    setRepositories(null);
  });

  it('cancels a pending appointment after confirmation', async () => {
    const { wrapper } = await mountWithRouter(AppointmentDetailPage, {
      path: '/appointments/1',
      routes,
      loggedIn: true,
    });

    await vi.waitFor(() => expect(wrapper.text()).toContain('城东旗舰店'));
    await findButton(wrapper, '取消预约').trigger('click');
    expect(wrapper.text()).toContain('确定要取消本次预约吗');
    await findButton(wrapper, '确定取消').trigger('click');

    await vi.waitFor(() => expect(wrapper.text()).toContain('预约已取消'));
    expect((await repos.appointments.findById(1))?.status).toBe('cancelled');
    expect(wrapper.text()).not.toContain('改期');
  });

  it('reschedules an appointment with conflict-checked slots', async () => {
    const { wrapper } = await mountWithRouter(AppointmentDetailPage, {
      path: '/appointments/1',
      routes,
      loggedIn: true,
    });

    await vi.waitFor(() => expect(wrapper.text()).toContain('城东旗舰店'));
    await findButton(wrapper, '改期').trigger('click');
    await vi.waitFor(() => expect(wrapper.text()).toContain('修改预约时间'));
    await vi.waitFor(() => expect(wrapper.text()).toContain('11:00-13:00'));

    await findButton(wrapper, '11:00-13:00').trigger('click');
    await findButton(wrapper, '确认改期').trigger('click');

    await vi.waitFor(() => expect(wrapper.text()).toContain('改期成功'));
    const updated = await repos.appointments.findById(1);
    expect(updated?.startTime).toBe('11:00');
    expect(updated?.endTime).toBe('13:00');
  });

  it('shows success banner for newly created appointments', async () => {
    const { wrapper } = await mountWithRouter(AppointmentDetailPage, {
      path: '/appointments/1?created=1',
      routes,
      loggedIn: true,
    });

    await vi.waitFor(() => expect(wrapper.text()).toContain('城东旗舰店'));
    expect(wrapper.text()).toContain('预约提交成功');
  });
});
