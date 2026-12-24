export type AppointmentStatus = 'pending' | 'confirmed' | 'completed' | 'cancelled';

export interface User {
  id: number;
  phone: string;
  nickname: string;
  createdAt: string;
}

export interface UserRecord extends User {
  passwordHash: string;
}

export interface Vehicle {
  id: number;
  userId: number;
  brand: string;
  model: string;
  plateNo: string;
  mileage: number;
  createdAt: string;
}

export interface Store {
  id: number;
  name: string;
  address: string;
  phone: string;
  businessHours: string;
  description: string;
}

export interface Service {
  id: number;
  name: string;
  category: string;
  price: number;
  durationMin: number;
  description: string;
}

export interface Appointment {
  id: number;
  userId: number;
  vehicleId: number;
  storeId: number;
  serviceId: number;
  date: string;
  startTime: string;
  endTime: string;
  status: AppointmentStatus;
  remark: string;
  createdAt: string;
}

export interface TimeSlot {
  startTime: string;
  endTime: string;
}

export interface SlotAvailability extends TimeSlot {
  available: boolean;
}

export interface RegisterInput {
  phone: string;
  password: string;
  nickname?: string;
}

export interface LoginInput {
  phone: string;
  password: string;
}

export interface VehicleInput {
  brand: string;
  model: string;
  plateNo: string;
  mileage: number;
}

export interface AppointmentInput {
  vehicleId: number;
  storeId: number;
  serviceId: number;
  date: string;
  startTime: string;
  remark?: string;
}

export interface RescheduleInput {
  date: string;
  startTime: string;
}
