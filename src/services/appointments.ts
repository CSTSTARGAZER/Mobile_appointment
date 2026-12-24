import type { Repositories } from '@/repositories/types';
import type {
  Appointment,
  AppointmentInput,
  AppointmentStatus,
  RescheduleInput,
  SlotAvailability,
} from '@/types';
import { isValidDateString, todayString } from '@/utils/date';
import { generateSlots } from '@/services/slots';

export const STATUS_LABELS: Record<AppointmentStatus, string> = {
  pending: '待确认',
  confirmed: '已确认',
  completed: '已完成',
  cancelled: '已取消',
};

export function canModifyAppointment(status: AppointmentStatus): boolean {
  return status === 'pending' || status === 'confirmed';
}

export async function listAvailableSlots(
  repos: Repositories,
  storeId: number,
  date: string,
  excludeAppointmentId?: number,
): Promise<SlotAvailability[]> {
  const store = await repos.stores.findById(storeId);
  if (!store) throw new Error('门店不存在');
  const slots = generateSlots(store.businessHours);
  const result: SlotAvailability[] = [];
  for (const slot of slots) {
    const count = await repos.appointments.countActiveAtSlot(
      storeId,
      date,
      slot.startTime,
      excludeAppointmentId,
    );
    result.push({ ...slot, available: count === 0 });
  }
  return result;
}

export async function createAppointment(
  repos: Repositories,
  userId: number,
  input: AppointmentInput,
): Promise<Appointment> {
  const vehicle = await repos.vehicles.findById(input.vehicleId);
  if (!vehicle || vehicle.userId !== userId) {
    throw new Error('请选择有效的车辆');
  }
  const store = await repos.stores.findById(input.storeId);
  if (!store) throw new Error('门店不存在');
  const service = await repos.services.findById(input.serviceId);
  if (!service) throw new Error('服务项目不存在');
  const offered = await repos.stores.offersService(input.storeId, input.serviceId);
  if (!offered) throw new Error('该门店暂不提供此服务');
  if (!isValidDateString(input.date)) throw new Error('请选择预约日期');
  if (input.date < todayString()) throw new Error('不能预约过去的日期');

  const slot = generateSlots(store.businessHours).find(
    (item) => item.startTime === input.startTime,
  );
  if (!slot) throw new Error('请选择有效的预约时段');

  const conflict = await repos.appointments.countActiveAtSlot(
    input.storeId,
    input.date,
    input.startTime,
  );
  if (conflict > 0) throw new Error('该时段已被预约，请选择其他时段');

  const remark = (input.remark ?? '').trim();
  if (remark.length > 200) throw new Error('备注不能超过 200 字');

  return repos.appointments.create({
    userId,
    vehicleId: input.vehicleId,
    storeId: input.storeId,
    serviceId: input.serviceId,
    date: input.date,
    startTime: slot.startTime,
    endTime: slot.endTime,
    status: 'pending',
    remark,
    createdAt: new Date().toISOString(),
  });
}

export async function cancelAppointment(
  repos: Repositories,
  userId: number,
  appointmentId: number,
): Promise<Appointment> {
  const appointment = await repos.appointments.findById(appointmentId);
  if (!appointment || appointment.userId !== userId) {
    throw new Error('预约不存在');
  }
  if (!canModifyAppointment(appointment.status)) {
    throw new Error('当前状态的预约不可取消');
  }
  await repos.appointments.updateStatus(appointmentId, 'cancelled');
  return { ...appointment, status: 'cancelled' };
}

export async function rescheduleAppointment(
  repos: Repositories,
  userId: number,
  appointmentId: number,
  input: RescheduleInput,
): Promise<Appointment> {
  const appointment = await repos.appointments.findById(appointmentId);
  if (!appointment || appointment.userId !== userId) {
    throw new Error('预约不存在');
  }
  if (!canModifyAppointment(appointment.status)) {
    throw new Error('当前状态的预约不可改期');
  }
  const store = await repos.stores.findById(appointment.storeId);
  if (!store) throw new Error('门店不存在');
  if (!isValidDateString(input.date)) throw new Error('请选择预约日期');
  if (input.date < todayString()) throw new Error('不能预约过去的日期');

  const slot = generateSlots(store.businessHours).find(
    (item) => item.startTime === input.startTime,
  );
  if (!slot) throw new Error('请选择有效的预约时段');

  const conflict = await repos.appointments.countActiveAtSlot(
    appointment.storeId,
    input.date,
    input.startTime,
    appointment.id,
  );
  if (conflict > 0) throw new Error('该时段已被预约，请选择其他时段');

  await repos.appointments.reschedule(
    appointment.id,
    input.date,
    slot.startTime,
    slot.endTime,
  );
  return {
    ...appointment,
    date: input.date,
    startTime: slot.startTime,
    endTime: slot.endTime,
  };
}
