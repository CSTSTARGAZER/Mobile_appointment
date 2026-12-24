<template>
  <div class="mx-auto min-h-screen max-w-md bg-gray-50 pb-20">
    <RouterView />
    <TabBar />
  </div>
</template>

<script setup lang="ts">
  import TabBar from '@/components/TabBar.vue';
</script>
