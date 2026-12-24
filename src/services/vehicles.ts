import type { Repositories } from '@/repositories/types';
import type { Vehicle, VehicleInput } from '@/types';

export function validateVehicleInput(input: VehicleInput): VehicleInput {
  const brand = input.brand.trim();
  const model = input.model.trim();
  const plateNo = input.plateNo.trim().toUpperCase();
  if (!brand) throw new Error('请输入车辆品牌');
  if (!model) throw new Error('请输入车辆型号');
  if (!plateNo) throw new Error('请输入车牌号');
  if (!Number.isFinite(input.mileage) || input.mileage < 0 || !Number.isInteger(input.mileage)) {
    throw new Error('里程需为非负整数');
  }
  return { brand, model, plateNo, mileage: input.mileage };
}

export async function listVehicles(repos: Repositories, userId: number): Promise<Vehicle[]> {
  return repos.vehicles.listByUser(userId);
}

export async function createVehicle(
  repos: Repositories,
  userId: number,
  input: VehicleInput,
): Promise<Vehicle> {
  const data = validateVehicleInput(input);
  return repos.vehicles.create({
    userId,
    ...data,
    createdAt: new Date().toISOString(),
  });
}

export async function updateVehicle(
  repos: Repositories,
  userId: number,
  vehicleId: number,
  input: VehicleInput,
): Promise<Vehicle> {
  const existing = await repos.vehicles.findById(vehicleId);
  if (!existing || existing.userId !== userId) {
    throw new Error('车辆不存在');
  }
  const data = validateVehicleInput(input);
  return repos.vehicles.update(vehicleId, data);
}

export async function deleteVehicle(
  repos: Repositories,
  userId: number,
  vehicleId: number,
): Promise<void> {
  const existing = await repos.vehicles.findById(vehicleId);
  if (!existing || existing.userId !== userId) {
    throw new Error('车辆不存在');
  }
  await repos.vehicles.remove(vehicleId);
}
