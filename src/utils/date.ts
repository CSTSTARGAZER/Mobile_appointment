function pad(value: number): string {
  return String(value).padStart(2, '0');
}

export function formatDate(date: Date): string {
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
}

export function todayString(): string {
  return formatDate(new Date());
}

export function addDays(date: Date, days: number): Date {
  const result = new Date(date);
  result.setDate(result.getDate() + days);
  return result;
}

export function dateStringFromToday(offsetDays: number): string {
  return formatDate(addDays(new Date(), offsetDays));
}

export function isValidDateString(value: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const [year, month, day] = value.split('-').map(Number);
  if (!year || !month || !day) return false;
  const date = new Date(year, month - 1, day);
  return date.getFullYear() === year && date.getMonth() === month - 1 && date.getDate() === day;
}

const WEEKDAYS = ['周日', '周一', '周二', '周三', '周四', '周五', '周六'];

export function formatDateLabel(value: string): string {
  if (!isValidDateString(value)) return value;
  const [year, month, day] = value.split('-').map(Number);
  const date = new Date(year!, month! - 1, day!);
  return `${month}月${day}日 ${WEEKDAYS[date.getDay()]}`;
}

export interface DateOption {
  value: string;
  day: string;
  date: string;
}

export function getNextDateOptions(days = 7): DateOption[] {
  const weekdays = ['周日', '周一', '周二', '周三', '周四', '周五', '周六'];
  return Array.from({ length: days }, (_, index) => {
    const value = dateStringFromToday(index);
    const [year, month, day] = value.split('-').map(Number);
    const date = new Date(year!, month! - 1, day!);
    const dayLabel = index === 0 ? '今天' : index === 1 ? '明天' : weekdays[date.getDay()]!;
    return { value, day: dayLabel, date: `${month}/${day}` };
  });
}

export function formatBusinessHours(businessHours: string): string {
  return businessHours
    .split(',')
    .map((range) => range.trim())
    .filter(Boolean)
    .join('、');
}
