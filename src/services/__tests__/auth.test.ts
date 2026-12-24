import { beforeEach, describe, expect, it } from 'vitest';
import { createMockRepositories } from '@/repositories/mock';
import type { Repositories } from '@/repositories/types';
import {
  loginUser,
  logoutUser,
  registerUser,
  restoreSession,
  validatePhone,
} from '@/services/auth';
import { DEMO_PASSWORD, DEMO_PHONE } from '@/db/seed';

describe('auth service', () => {
  let repos: Repositories;

  beforeEach(() => {
    repos = createMockRepositories({ seed: false });
  });

  it('validates phone numbers', () => {
    expect(validatePhone(' 13800138000 ')).toBe('13800138000');
    expect(() => validatePhone('12345')).toThrow('请输入正确的 11 位手机号');
    expect(() => validatePhone('23800138000')).toThrow('请输入正确的 11 位手机号');
  });

  it('registers a new user, hashes password and starts session', async () => {
    const user = await registerUser(repos, {
      phone: '13900139000',
      password: 'secret1',
      nickname: '小明',
    });
    expect(user.phone).toBe('13900139000');
    expect(user.nickname).toBe('小明');
    expect('passwordHash' in user).toBe(false);

    const record = await repos.users.findByPhone('13900139000');
    expect(record?.passwordHash).not.toBe('secret1');
    expect(record?.passwordHash).toHaveLength(64);
    expect(await repos.session.getUserId()).toBe(user.id);
  });

  it('uses default nickname when omitted', async () => {
    const user = await registerUser(repos, { phone: '13900139001', password: 'secret1' });
    expect(user.nickname).toBe('用户9001');
  });

  it('rejects invalid phone, short password and duplicate phone', async () => {
    await expect(
      registerUser(repos, { phone: '123', password: 'secret1' }),
    ).rejects.toThrow('请输入正确的 11 位手机号');
    await expect(
      registerUser(repos, { phone: '13900139002', password: '123' }),
    ).rejects.toThrow('密码长度至少为 6 位');

    await registerUser(repos, { phone: '13900139003', password: 'secret1' });
    await expect(
      registerUser(repos, { phone: '13900139003', password: 'secret2' }),
    ).rejects.toThrow('该手机号已注册');
  });

  it('logs in with correct credentials and rejects wrong ones', async () => {
    await registerUser(repos, { phone: '13900139004', password: 'secret1' });
    await logoutUser(repos);
    expect(await repos.session.getUserId()).toBeNull();

    await expect(
      loginUser(repos, { phone: '13900139004', password: 'wrong' }),
    ).rejects.toThrow('手机号或密码错误');
    await expect(
      loginUser(repos, { phone: '13900139999', password: 'secret1' }),
    ).rejects.toThrow('手机号或密码错误');

    const user = await loginUser(repos, { phone: '13900139004', password: 'secret1' });
    expect(user.phone).toBe('13900139004');
    expect(await repos.session.getUserId()).toBe(user.id);
  });

  it('restores and clears session', async () => {
    const user = await registerUser(repos, { phone: '13900139005', password: 'secret1' });
    const restored = await restoreSession(repos);
    expect(restored?.id).toBe(user.id);

    await logoutUser(repos);
    expect(await restoreSession(repos)).toBeNull();
  });

  it('logs in with seeded demo account', async () => {
    const seeded = createMockRepositories({ seed: true });
    const user = await loginUser(seeded, { phone: DEMO_PHONE, password: DEMO_PASSWORD });
    expect(user.nickname).toBe('演示用户');
  });
});
