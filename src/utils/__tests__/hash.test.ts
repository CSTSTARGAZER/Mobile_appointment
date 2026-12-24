import { afterEach, describe, expect, it, vi } from 'vitest';
import { DEMO_PASSWORD_HASH } from '@/db/seed';
import { sha256 } from '@/utils/hash';
import { sha256Sync } from '@/utils/sha256';

describe('sha256', () => {
  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it('matches known SHA-256 test vectors', () => {
    expect(sha256Sync('')).toBe(
      'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
    );
    expect(sha256Sync('abc')).toBe(
      'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad',
    );
    expect(sha256Sync('123456')).toBe(DEMO_PASSWORD_HASH);
  });

  it('handles messages longer than one block', async () => {
    const longText = '汽车保养预约-'.repeat(20);
    expect(sha256Sync(longText)).toBe(await sha256(longText));
  });

  it('uses Web Crypto when available', async () => {
    expect(await sha256('123456')).toBe(DEMO_PASSWORD_HASH);
  });

  it('falls back to pure JS implementation when crypto.subtle is unavailable', async () => {
    vi.stubGlobal('crypto', {});
    expect(await sha256('123456')).toBe(DEMO_PASSWORD_HASH);
  });
});
