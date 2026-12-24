import type {
  Appointment,
  AppointmentStatus,
  Service,
  Store,
  UserRecord,
  Vehicle,
  VehicleInput,
} from '@/types';

export interface UserRepository {
  findByPhone(phone: string): Promise<UserRecord | null>;
  findById(id: number): Promise<UserRecord | null>;
  create(input: {
    phone: string;
    passwordHash: string;
    nickname: string;
    createdAt: string;
  }): Promise<UserRecord>;
}

export interface VehicleRepository {
  listByUser(userId: number): Promise<Vehicle[]>;
  findById(id: number): Promise<Vehicle | null>;
  create(input: Omit<Vehicle, 'id'>): Promise<Vehicle>;
  update(id: number, input: VehicleInput): Promise<Vehicle>;
  remove(id: number): Promise<void>;
}

export interface StoreRepository {
  list(): Promise<Store[]>;
  findById(id: number): Promise<Store | null>;
  listServices(storeId: number): Promise<Service[]>;
  offersService(storeId: number, serviceId: number): Promise<boolean>;
}

export interface ServiceRepository {
  list(): Promise<Service[]>;
  findById(id: number): Promise<Service | null>;
}

export interface AppointmentRepository {
  listByUser(userId: number): Promise<Appointment[]>;
  findById(id: number): Promise<Appointment | null>;
  create(input: Omit<Appointment, 'id'>): Promise<Appointment>;
  updateStatus(id: number, status: AppointmentStatus): Promise<void>;
  reschedule(id: number, date: string, startTime: string, endTime: string): Promise<void>;
  countActiveAtSlot(
    storeId: number,
    date: string,
    startTime: string,
    excludeId?: number,
  ): Promise<number>;
}

export interface SessionRepository {
  getUserId(): Promise<number | null>;
  setUserId(userId: number | null): Promise<void>;
}

export interface Repositories {
  users: UserRepository;
  vehicles: VehicleRepository;
  stores: StoreRepository;
  services: ServiceRepository;
  appointments: AppointmentRepository;
  session: SessionRepository;
}
