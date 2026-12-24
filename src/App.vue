<template>
  <main class="flex h-screen w-full flex-col items-center bg-gray-100">
    <h1 class="mt-20 text-4xl font-bold whitespace-nowrap md:text-5xl">Vite + Tauri + Vue</h1>

    <div class="my-15 flex h-15 gap-10 text-white md:h-20">
      <img
        src="/vite.svg"
        alt="Vite logo"
        class="transition duration-700 hover:drop-shadow-[0_0_2em_#747bff]"
      />
      <img
        src="/tauri.svg"
        alt="Tauri logo"
        class="transition duration-700 hover:drop-shadow-[0_0_2em_#24c8db]"
      />
      <img
        src="@/assets/vue.svg"
        alt="Vue logo"
        class="transition duration-700 hover:drop-shadow-[0_0_2em_#249b73]"
      />
    </div>

    <form
      class="mb-5"
      @submit.prevent="sayHi"
    >
      <input
        v-model="name"
        autocomplete="off"
        placeholder="请输入..."
        class="mr-1 rounded-lg border border-gray-300 bg-white px-3 py-2 transition outline-none focus:border-gray-500"
      />
      <button
        type="submit"
        class="cursor-pointer rounded-lg border border-gray-200 bg-gray-200 px-3 py-2 transition duration-300 hover:border-gray-500 hover:bg-gray-100 active:scale-90"
      >
        点击
      </button>
    </form>
    <p>{{ greetMsg }}</p>
  </main>
</template>

<script setup lang="ts">
  import { invoke } from '@tauri-apps/api/core';
  import { ref } from 'vue';

  const greetMsg = ref('');
  const name = ref('');

  async function sayHi() {
    greetMsg.value = await invoke<string>('say_hi', { name: name.value });
  }
</script>
