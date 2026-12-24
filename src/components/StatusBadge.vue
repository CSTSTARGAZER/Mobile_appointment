<template>
  <span
    class="inline-flex shrink-0 items-center rounded-full px-2 py-0.5 text-xs font-medium"
    :class="styleClass"
  >
    {{ label }}
  </span>
</template>

<script setup lang="ts">
  import { computed } from 'vue';
  import type { AppointmentStatus } from '@/types';
  import { STATUS_LABELS } from '@/services/appointments';

  const props = defineProps<{ status: AppointmentStatus }>();

  const styleMap: Record<AppointmentStatus, string> = {
    pending: 'bg-amber-50 text-amber-600',
    confirmed: 'bg-blue-50 text-blue-600',
    completed: 'bg-emerald-50 text-emerald-600',
    cancelled: 'bg-gray-100 text-gray-500',
  };

  const label = computed(() => STATUS_LABELS[props.status]);
  const styleClass = computed(() => styleMap[props.status]);
</script>
