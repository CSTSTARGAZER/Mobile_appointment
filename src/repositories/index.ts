import type { Repositories } from '@/repositories/types';
import { createLocalStorageSession, createMockRepositories } from '@/repositories/mock';
import { createSqliteRepositories } from '@/repositories/sqlite';

let current: Repositories | null = null;

export function isTauriRuntime(): boolean {
  return typeof window !== 'undefined' && '__TAURI_INTERNALS__' in window;
}

export async function initRepositories(): Promise<Repositories> {
  if (current) return current;

  if (isTauriRuntime()) {
    try {
      current = await createSqliteRepositories();
      return current;
    } catch (error) {
      console.warn('SQLite 初始化失败，回退到本地模拟数据', error);
    }
  }

  current = createMockRepositories({
    persistKey: 'car_appt_mock_db',
    session: createLocalStorageSession(),
  });
  return current;
}

export function getRepositories(): Repositories {
  if (!current) throw new Error('数据层尚未初始化');
  return current;
}

export function setRepositories(repositories: Repositories | null): void {
  current = repositories;
}
