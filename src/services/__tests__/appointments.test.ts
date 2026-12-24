import { beforeEach, describe, expect, it } from 'vitest';
import { createMockRepositories } from '@/repositories/mock';
import type { Repositories } from '@/repositories/types';
import {
  cancelAppointment,
  createAppointment,
  listAvailableSlots,
  rescheduleAppointment,
} from '@/services/appointments';
import { generateSlots } from '@/services/slots';
import { dateStringFromToday } from '@/utils/date';

describe('slot generation', () => {
  it('splits business hours into 2-hour slots', () => {
    expect(generateSlots('09:00-13:00,14:00-18:00')).toEqual([
      { startTime: '09:00', endTime: '11:00' },
      { startTime: '11:00', endTime: '13:00' },
      { startTime: '14:00', endTime: '16:00' },
      { startTime: '16:00', endTime: '18:00' },
    ]);
    expect(generateSlots('08:30-12:30,13:30-17:30').map((slot) => slot.startTime)).toEqual([
      '08:30',
      '10:30',
      '13:30',
      '15:30',
    ]);
  });

  it('falls back to default slots for invalid business hours', () => {
    expect(generateSlots('invalid')).toHaveLength(4);
  });
});

describe('appointment service', () => {
  let repos: Repositories;

  beforeEach(() => {
    repos = createMockRepositories({ seed: true });
  });

  it('marks occupied slots as unavailable and ignores cancelled appointments', async () => {
    const tomorrow = dateStringFromToday(1);
    const slots = await listAvailableSlots(repos, 1, tomorrow);
    expect(slots.find((slot) => slot.startTime === '09:00')?.available).toBe(false);
    expect(slots.find((slot) => slot.startTime === '11:00')?.available).toBe(true);

    const dayAfterTomorrow = dateStringFromToday(3);
    const slotsWithCancelled = await listAvailableSlots(repos, 1, dayAfterTomorrow);
    expect(slotsWithCancelled.find((slot) => slot.startTime === '14:00')?.available).toBe(true);
  });

  it('creates a pending appointment', async () => {
    const appointment = await createAppointment(repos, 1, {
      vehicleId: 1,
      storeId: 1,
      serviceId: 1,
      date: dateStringFromToday(4),
      startTime: '11:00',
      remark: ' 请提前联系 ',
    });
    expect(appointment.status).toBe('pending');
    expect(appointment.endTime).toBe('13:00');
    expect(appointment.remark).toBe('请提前联系');
  });

  it('rejects conflicting, past, invalid slot and mismatched service bookings', async () => {
    const tomorrow = dateStringFromToday(1);
    await expect(
      createAppointment(repos, 1, {
        vehicleId: 1,
        storeId: 1,
        serviceId: 1,
        date: tomorrow,
        startTime: '09:00',
      }),
    ).rejects.toThrow('该时段已被预约，请选择其他时段');

    await expect(
      createAppointment(repos, 1, {
        vehicleId: 1,
        storeId: 1,
        serviceId: 1,
        date: dateStringFromToday(-1),
        startTime: '11:00',
      }),
    ).rejects.toThrow('不能预约过去的日期');

    await expect(
      createAppointment(repos, 1, {
        vehicleId: 1,
        storeId: 1,
        serviceId: 1,
        date: tomorrow,
        startTime: '12:00',
      }),
    ).rejects.toThrow('请选择有效的预约时段');

    await expect(
      createAppointment(repos, 1, {
        vehicleId: 1,
        storeId: 2,
        serviceId: 6,
        date: tomorrow,
        startTime: '08:30',
      }),
    ).rejects.toThrow('该门店暂不提供此服务');

    await expect(
      createAppointment(repos, 2, {
        vehicleId: 1,
        storeId: 1,
        serviceId: 1,
        date: tomorrow,
        startTime: '11:00',
      }),
    ).rejects.toThrow('请选择有效的车辆');
  });

  it('cancels pending or confirmed appointments only', async () => {
    const cancelled = await cancelAppointment(repos, 1, 1);
    expect(cancelled.status).toBe('cancelled');

    const confirmed = await cancelAppointment(repos, 1, 2);
    expect(confirmed.status).toBe('cancelled');

    await expect(cancelAppointment(repos, 1, 3)).rejects.toThrow('当前状态的预约不可取消');
    await expect(cancelAppointment(repos, 1, 4)).rejects.toThrow('当前状态的预约不可取消');
    await expect(cancelAppointment(repos, 2, 1)).rejects.toThrow('预约不存在');
  });

  it('reschedules with conflict check excluding itself', async () => {
    const tomorrow = dateStringFromToday(1);
    const rescheduled = await rescheduleAppointment(repos, 1, 1, {
      date: tomorrow,
      startTime: '09:00',
    });
    expect(rescheduled.startTime).toBe('09:00');

    const moved = await rescheduleAppointment(repos, 1, 1, {
      date: dateStringFromToday(5),
      startTime: '14:00',
    });
    expect(moved.date).toBe(dateStringFromToday(5));
    expect(moved.endTime).toBe('16:00');

    await createAppointment(repos, 1, {
      vehicleId: 2,
      storeId: 1,
      serviceId: 1,
      date: dateStringFromToday(2),
      startTime: '11:00',
    });
    await expect(
      rescheduleAppointment(repos, 1, 1, {
        date: dateStringFromToday(2),
        startTime: '11:00',
      }),
    ).rejects.toThrow('该时段已被预约，请选择其他时段');

    await expect(
      rescheduleAppointment(repos, 1, 3, {
        date: dateStringFromToday(5),
        startTime: '14:00',
      }),
    ).rejects.toThrow('当前状态的预约不可改期');
  });
});
