import type { Repositories } from '@/repositories/types';
import type { LoginInput, RegisterInput, User, UserRecord } from '@/types';
import { sha256 } from '@/utils/hash';

const PHONE_PATTERN = /^1[3-9]\d{9}$/;

function toPublicUser(record: UserRecord): User {
  return {
    id: record.id,
    phone: record.phone,
    nickname: record.nickname,
    createdAt: record.createdAt,
  };
}

export function validatePhone(phone: string): string {
  const value = phone.trim();
  if (!PHONE_PATTERN.test(value)) {
    throw new Error('请输入正确的 11 位手机号');
  }
  return value;
}

export async function registerUser(repos: Repositories, input: RegisterInput): Promise<User> {
  const phone = validatePhone(input.phone);
  if (input.password.length < 6) {
    throw new Error('密码长度至少为 6 位');
  }
  const existing = await repos.users.findByPhone(phone);
  if (existing) {
    throw new Error('该手机号已注册');
  }
  const nickname = input.nickname?.trim() || `用户${phone.slice(-4)}`;
  const record = await repos.users.create({
    phone,
    passwordHash: await sha256(input.password),
    nickname,
    createdAt: new Date().toISOString(),
  });
  await repos.session.setUserId(record.id);
  return toPublicUser(record);
}

export async function loginUser(repos: Repositories, input: LoginInput): Promise<User> {
  const phone = validatePhone(input.phone);
  if (!input.password) {
    throw new Error('请输入密码');
  }
  const record = await repos.users.findByPhone(phone);
  if (!record || record.passwordHash !== (await sha256(input.password))) {
    throw new Error('手机号或密码错误');
  }
  await repos.session.setUserId(record.id);
  return toPublicUser(record);
}

export async function restoreSession(repos: Repositories): Promise<User | null> {
  const userId = await repos.session.getUserId();
  if (userId == null) return null;
  const record = await repos.users.findById(userId);
  if (!record) {
    await repos.session.setUserId(null);
    return null;
  }
  return toPublicUser(record);
}

export async function logoutUser(repos: Repositories): Promise<void> {
  await repos.session.setUserId(null);
}
