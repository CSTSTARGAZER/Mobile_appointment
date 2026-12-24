import type { TimeSlot } from '@/types';

export const SLOT_DURATION_MIN = 120;

const DEFAULT_SLOTS: TimeSlot[] = [
  { startTime: '09:00', endTime: '11:00' },
  { startTime: '11:00', endTime: '13:00' },
  { startTime: '14:00', endTime: '16:00' },
  { startTime: '16:00', endTime: '18:00' },
];

function parseTime(value: string): number | null {
  const match = /^(\d{1,2}):(\d{2})$/.exec(value.trim());
  if (!match) return null;
  const hours = Number(match[1]);
  const minutes = Number(match[2]);
  if (hours < 0 || hours > 23 || minutes < 0 || minutes > 59) return null;
  return hours * 60 + minutes;
}

function formatTime(minutes: number): string {
  const hours = Math.floor(minutes / 60);
  const mins = minutes % 60;
  return `${String(hours).padStart(2, '0')}:${String(mins).padStart(2, '0')}`;
}

export function generateSlots(businessHours: string): TimeSlot[] {
  const slots: TimeSlot[] = [];
  for (const range of businessHours.split(',')) {
    const [startRaw, endRaw] = range.split('-');
    if (!startRaw || !endRaw) continue;
    const start = parseTime(startRaw);
    const end = parseTime(endRaw);
    if (start == null || end == null || end <= start) continue;
    for (let cursor = start; cursor + SLOT_DURATION_MIN <= end; cursor += SLOT_DURATION_MIN) {
      slots.push({
        startTime: formatTime(cursor),
        endTime: formatTime(cursor + SLOT_DURATION_MIN),
      });
    }
  }
  return slots.length > 0 ? slots : DEFAULT_SLOTS.map((slot) => ({ ...slot }));
}
