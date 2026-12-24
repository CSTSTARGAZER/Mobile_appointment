import { createRouter, createWebHashHistory, type RouteRecordRaw } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const routes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'login',
    component: () => import('@/pages/auth/LoginPage.vue'),
    meta: { guestOnly: true },
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/pages/auth/RegisterPage.vue'),
    meta: { guestOnly: true },
  },
  {
    path: '/',
    component: () => import('@/layouts/TabLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'home',
        component: () => import('@/pages/home/HomePage.vue'),
      },
      {
        path: 'appointments',
        name: 'appointments',
        component: () => import('@/pages/appointment/AppointmentListPage.vue'),
      },
      {
        path: 'profile',
        name: 'profile',
        component: () => import('@/pages/profile/ProfilePage.vue'),
      },
    ],
  },
  {
    path: '/booking',
    name: 'booking',
    component: () => import('@/pages/appointment/BookingPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/appointments/:id',
    name: 'appointment-detail',
    component: () => import('@/pages/appointment/AppointmentDetailPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/vehicles',
    name: 'vehicles',
    component: () => import('@/pages/vehicle/VehicleListPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/vehicles/new',
    name: 'vehicle-new',
    component: () => import('@/pages/vehicle/VehicleEditPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/vehicles/:id/edit',
    name: 'vehicle-edit',
    component: () => import('@/pages/vehicle/VehicleEditPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/stores',
    name: 'stores',
    component: () => import('@/pages/store/StoreListPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/stores/:id',
    name: 'store-detail',
    component: () => import('@/pages/store/StoreDetailPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/services',
    name: 'services',
    component: () => import('@/pages/service/ServiceListPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/services/:id',
    name: 'service-detail',
    component: () => import('@/pages/service/ServiceDetailPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/',
  },
];

const router = createRouter({
  history: createWebHashHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
});

router.beforeEach((to) => {
  const auth = useAuthStore();
  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    return { name: 'login', query: { redirect: to.fullPath } };
  }
  if (to.meta.guestOnly && auth.isLoggedIn) {
    return { name: 'home' };
  }
  return true;
});

export default router;
