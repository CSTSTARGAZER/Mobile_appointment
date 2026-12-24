import { sha256Sync } from '@/utils/sha256';

function toHex(buffer: ArrayBuffer): string {
  return Array.from(new Uint8Array(buffer))
    .map((byte) => byte.toString(16).padStart(2, '0'))
    .join('');
}

export async function sha256(text: string): Promise<string> {
  const subtle = typeof crypto !== 'undefined' ? crypto.subtle : undefined;
  if (subtle?.digest) {
    try {
      const data = new TextEncoder().encode(text);
      const digest = await subtle.digest('SHA-256', data);
      return toHex(digest);
    } catch {
      // 某些 WebView 环境下 Web Crypto 不可用，回退到纯 JS 实现
    }
  }
  return sha256Sync(text);
}
