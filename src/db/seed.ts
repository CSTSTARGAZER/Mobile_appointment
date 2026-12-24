import type { Appointment, Service, Store, UserRecord, Vehicle } from '@/types';
import { dateStringFromToday } from '@/utils/date';

export const DEMO_PHONE = '13800138000';
export const DEMO_PASSWORD = '123456';
// SHA-256("123456")
export const DEMO_PASSWORD_HASH = '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92';

export interface StoreServiceSeed {
  storeId: number;
  serviceId: number;
}

export interface SeedData {
  stores: Store[];
  services: Service[];
  storeServices: StoreServiceSeed[];
  users: UserRecord[];
  vehicles: Vehicle[];
  appointments: Appointment[];
}

export const SEED_STORES: Store[] = [
  {
    id: 1,
    name: '城东旗舰店',
    address: '北京市朝阳区东三环中路 88 号',
    phone: '010-88880001',
    businessHours: '09:00-13:00,14:00-18:00',
    description: '综合保养、轮胎、洗车一站式服务，环境舒适，工位充足。',
  },
  {
    id: 2,
    name: '城西快捷店',
    address: '北京市海淀区中关村大街 66 号',
    phone: '010-88880002',
    businessHours: '08:30-12:30,13:30-17:30',
    description: '社区快保门店，预约到店免排队，适合基础保养。',
  },
  {
    id: 3,
    name: '城南养护中心',
    address: '北京市丰台区南四环西路 18 号',
    phone: '010-88880003',
    businessHours: '09:00-13:00,14:00-18:00',
    description: '专注发动机与变速箱深度养护，技师经验丰富。',
  },
  {
    id: 4,
    name: '城北新能源店',
    address: '北京市昌平区回龙观西大街 9 号',
    phone: '010-88880004',
    businessHours: '09:00-13:00,14:00-18:00',
    description: '新能源与传统车型均可保养，提供三电检测服务。',
  },
];

export const SEED_SERVICES: Service[] = [
  {
    id: 1,
    name: '基础小保养',
    category: '常规保养',
    price: 299,
    durationMin: 60,
    description: '更换机油、机油滤芯，检查胎压、灯光与全车油液。',
  },
  {
    id: 2,
    name: '空调系统清洗',
    category: '常规保养',
    price: 199,
    durationMin: 45,
    description: '空调管路清洗、空调滤芯更换，去除异味。',
  },
  {
    id: 3,
    name: '刹车系统检查',
    category: '安全检测',
    price: 159,
    durationMin: 40,
    description: '检查刹车片、刹车盘磨损情况，检测刹车油含水量。',
  },
  {
    id: 4,
    name: '轮胎更换与动平衡',
    category: '轮胎服务',
    price: 480,
    durationMin: 60,
    description: '四条轮胎更换与动平衡，含旧胎回收。',
  },
  {
    id: 5,
    name: '四轮定位',
    category: '轮胎服务',
    price: 220,
    durationMin: 60,
    description: '调整四轮定位参数，改善跑偏与轮胎偏磨。',
  },
  {
    id: 6,
    name: '发动机深度养护',
    category: '深度养护',
    price: 699,
    durationMin: 120,
    description: '发动机内部清洗、积碳清理与保护剂添加。',
  },
  {
    id: 7,
    name: '变速箱油更换',
    category: '深度养护',
    price: 899,
    durationMin: 120,
    description: '循环机更换变速箱油，恢复换挡平顺性。',
  },
  {
    id: 8,
    name: '全车精洗',
    category: '清洁美容',
    price: 99,
    durationMin: 30,
    description: '车身精洗、内饰吸尘与玻璃清洁。',
  },
  {
    id: 9,
    name: '新能源三电检测',
    category: '安全检测',
    price: 259,
    durationMin: 60,
    description: '电池、电机、电控系统健康检测与报告解读。',
  },
];

export const SEED_STORE_SERVICES: StoreServiceSeed[] = [
  { storeId: 1, serviceId: 1 },
  { storeId: 1, serviceId: 2 },
  { storeId: 1, serviceId: 3 },
  { storeId: 1, serviceId: 4 },
  { storeId: 1, serviceId: 5 },
  { storeId: 1, serviceId: 8 },
  { storeId: 2, serviceId: 1 },
  { storeId: 2, serviceId: 2 },
  { storeId: 2, serviceId: 3 },
  { storeId: 2, serviceId: 4 },
  { storeId: 2, serviceId: 8 },
  { storeId: 3, serviceId: 1 },
  { storeId: 3, serviceId: 3 },
  { storeId: 3, serviceId: 6 },
  { storeId: 3, serviceId: 7 },
  { storeId: 4, serviceId: 1 },
  { storeId: 4, serviceId: 2 },
  { storeId: 4, serviceId: 3 },
  { storeId: 4, serviceId: 4 },
  { storeId: 4, serviceId: 8 },
  { storeId: 4, serviceId: 9 },
];

export function buildSeedData(): SeedData {
  const now = new Date().toISOString();
  return {
    stores: SEED_STORES.map((store) => ({ ...store })),
    services: SEED_SERVICES.map((service) => ({ ...service })),
    storeServices: SEED_STORE_SERVICES.map((item) => ({ ...item })),
    users: [
      {
        id: 1,
        phone: DEMO_PHONE,
        passwordHash: DEMO_PASSWORD_HASH,
        nickname: '演示用户',
        createdAt: now,
      },
    ],
    vehicles: [
      {
        id: 1,
        userId: 1,
        brand: '大众',
        model: '朗逸',
        plateNo: '京A12345',
        mileage: 32000,
        createdAt: now,
      },
      {
        id: 2,
        userId: 1,
        brand: '比亚迪',
        model: '汉',
        plateNo: '京B67890',
        mileage: 15000,
        createdAt: now,
      },
    ],
    appointments: [
      {
        id: 1,
        userId: 1,
        vehicleId: 1,
        storeId: 1,
        serviceId: 1,
        date: dateStringFromToday(1),
        startTime: '09:00',
        endTime: '11:00',
        status: 'pending',
        remark: '首次到店保养',
        createdAt: now,
      },
      {
        id: 2,
        userId: 1,
        vehicleId: 2,
        storeId: 2,
        serviceId: 3,
        date: dateStringFromToday(2),
        startTime: '10:30',
        endTime: '12:30',
        status: 'confirmed',
        remark: '',
        createdAt: now,
      },
      {
        id: 3,
        userId: 1,
        vehicleId: 1,
        storeId: 3,
        serviceId: 6,
        date: dateStringFromToday(-5),
        startTime: '09:00',
        endTime: '11:00',
        status: 'completed',
        remark: '',
        createdAt: now,
      },
      {
        id: 4,
        userId: 1,
        vehicleId: 2,
        storeId: 1,
        serviceId: 8,
        date: dateStringFromToday(3),
        startTime: '14:00',
        endTime: '16:00',
        status: 'cancelled',
        remark: '临时有事',
        createdAt: now,
      },
    ],
  };
}
