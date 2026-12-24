import { beforeEach, describe, expect, it } from 'vitest';
import { createMockRepositories } from '@/repositories/mock';
import type { Repositories } from '@/repositories/types';
import {
  createVehicle,
  deleteVehicle,
  listVehicles,
  updateVehicle,
  validateVehicleInput,
} from '@/services/vehicles';

describe('vehicle service', () => {
  let repos: Repositories;

  beforeEach(() => {
    repos = createMockRepositories({ seed: true });
  });

  it('validates vehicle input', () => {
    expect(
      validateVehicleInput({ brand: ' 大众 ', model: ' 朗逸 ', plateNo: ' 京a12345 ', mileage: 100 }),
    ).toEqual({ brand: '大众', model: '朗逸', plateNo: '京A12345', mileage: 100 });

    expect(() =>
      validateVehicleInput({ brand: '', model: '朗逸', plateNo: '京A12345', mileage: 100 }),
    ).toThrow('请输入车辆品牌');
    expect(() =>
      validateVehicleInput({ brand: '大众', model: '', plateNo: '京A12345', mileage: 100 }),
    ).toThrow('请输入车辆型号');
    expect(() =>
      validateVehicleInput({ brand: '大众', model: '朗逸', plateNo: '', mileage: 100 }),
    ).toThrow('请输入车牌号');
    expect(() =>
      validateVehicleInput({ brand: '大众', model: '朗逸', plateNo: '京A12345', mileage: -1 }),
    ).toThrow('里程需为非负整数');
    expect(() =>
      validateVehicleInput({ brand: '大众', model: '朗逸', plateNo: '京A12345', mileage: 1.5 }),
    ).toThrow('里程需为非负整数');
  });

  it('creates, lists, updates and deletes vehicles for the owner', async () => {
    const created = await createVehicle(repos, 1, {
      brand: '丰田',
      model: '凯美瑞',
      plateNo: '京c11111',
      mileage: 8000,
    });
    expect(created.id).toBeGreaterThan(0);
    expect(created.plateNo).toBe('京C11111');

    const list = await listVehicles(repos, 1);
    expect(list.some((item) => item.id === created.id)).toBe(true);

    const updated = await updateVehicle(repos, 1, created.id, {
      brand: '丰田',
      model: '凯美瑞',
      plateNo: '京C11111',
      mileage: 9000,
    });
    expect(updated.mileage).toBe(9000);

    await deleteVehicle(repos, 1, created.id);
    const afterDelete = await listVehicles(repos, 1);
    expect(afterDelete.some((item) => item.id === created.id)).toBe(false);
  });

  it('rejects updating or deleting another user vehicle', async () => {
    await expect(
      updateVehicle(repos, 2, 1, {
        brand: '大众',
        model: '朗逸',
        plateNo: '京A12345',
        mileage: 1,
      }),
    ).rejects.toThrow('车辆不存在');
    await expect(deleteVehicle(repos, 2, 1)).rejects.toThrow('车辆不存在');
  });
});
