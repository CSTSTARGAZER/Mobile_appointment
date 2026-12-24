import { createPinia } from 'pinia';
import { createApp } from 'vue';

import '@/styles/index.css';

import App from './App.vue';
import router from './router';
import { initRepositories } from './repositories';
import { useAuthStore } from './stores/auth';

async function bootstrap() {
  const app = createApp(App);
  const pinia = createPinia();
  app.use(pinia);

  await initRepositories();
  const auth = useAuthStore(pinia);
  await auth.restore();

  app.use(router);
  app.mount('#app');
}

void bootstrap();
