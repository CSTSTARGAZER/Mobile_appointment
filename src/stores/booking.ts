import { ref } from 'vue';
import { defineStore } from 'pinia';

export const useBookingStore = defineStore('booking', () => {
  const storeId = ref<number | null>(null);
  const serviceId = ref<number | null>(null);
  const vehicleId = ref<number | null>(null);
  const date = ref('');
  const startTime = ref('');
  const remark = ref('');

  function reset() {
    storeId.value = null;
    serviceId.value = null;
    vehicleId.value = null;
    date.value = '';
    startTime.value = '';
    remark.value = '';
  }

  return { storeId, serviceId, vehicleId, date, startTime, remark, reset };
});
