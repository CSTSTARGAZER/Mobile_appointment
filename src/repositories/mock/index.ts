import { buildSeedData, type StoreServiceSeed } from '@/db/seed';
import type {
  Appointment,
  AppointmentStatus,
  Service,
  Store,
  UserRecord,
  Vehicle,
  VehicleInput,
} from '@/types';
import type { Repositories, SessionRepository } from '@/repositories/types';

interface MockState {
  users: UserRecord[];
  vehicles: Vehicle[];
  stores: Store[];
  services: Service[];
  storeServices: StoreServiceSeed[];
  appointments: Appointment[];
  nextIds: {
    users: number;
    vehicles: number;
    appointments: number;
  };
}

export interface MockOptions {
  persistKey?: string;
  seed?: boolean;
  session?: SessionRepository;
}

export function createMemorySession(): SessionRepository {
  let userId: number | null = null;
  return {
    async getUserId() {
      return userId;
    },
    async setUserId(value: number | null) {
      userId = value;
    },
  };
}

export function createLocalStorageSession(key = 'car_appt_session'): SessionRepository {
  return {
    async getUserId() {
      if (typeof localStorage === 'undefined') return null;
      const raw = localStorage.getItem(key);
      if (!raw) return null;
      const parsed = Number(raw);
      return Number.isFinite(parsed) ? parsed : null;
    },
    async setUserId(userId: number | null) {
      if (typeof localStorage === 'undefined') return;
      if (userId == null) {
        localStorage.removeItem(key);
      } else {
        localStorage.setItem(key, String(userId));
      }
    },
  };
}

function createSeedState(seed: boolean): MockState {
  if (!seed) {
    return {
      users: [],
      vehicles: [],
      stores: [],
      services: [],
      storeServices: [],
      appointments: [],
      nextIds: { users: 1, vehicles: 1, appointments: 1 },
    };
  }
  const data = buildSeedData();
  return {
    ...data,
    nextIds: {
      users: Math.max(0, ...data.users.map((item) => item.id)) + 1,
      vehicles: Math.max(0, ...data.vehicles.map((item) => item.id)) + 1,
      appointments: Math.max(0, ...data.appointments.map((item) => item.id)) + 1,
    },
  };
}

function loadState(persistKey?: string): MockState | null {
  if (!persistKey || typeof localStorage === 'undefined') return null;
  const raw = localStorage.getItem(persistKey);
  if (!raw) return null;
  try {
    const parsed = JSON.parse(raw) as MockState;
    if (!parsed || !Array.isArray(parsed.users) || !Array.isArray(parsed.appointments)) {
      return null;
    }
    return parsed;
  } catch {
    return null;
  }
}

export function createMockRepositories(options: MockOptions = {}): Repositories {
  const { persistKey, seed = true, session = createMemorySession() } = options;
  let state = loadState(persistKey) ?? createSeedState(seed);

  const persist = () => {
    if (!persistKey || typeof localStorage === 'undefined') return;
    localStorage.setItem(persistKey, JSON.stringify(state));
  };

  const clone = <T>(value: T): T => JSON.parse(JSON.stringify(value)) as T;

  return {
    users: {
      async findByPhone(phone) {
        const found = state.users.find((user) => user.phone === phone);
        return found ? clone(found) : null;
      },
      async findById(id) {
        const found = state.users.find((user) => user.id === id);
        return found ? clone(found) : null;
      },
      async create(input) {
        const user: UserRecord = { id: state.nextIds.users++, ...input };
        state.users.push(user);
        persist();
        return clone(user);
      },
    },
    vehicles: {
      async listByUser(userId) {
        return clone(state.vehicles.filter((vehicle) => vehicle.userId === userId));
      },
      async findById(id) {
        const found = state.vehicles.find((vehicle) => vehicle.id === id);
        return found ? clone(found) : null;
      },
      async create(input) {
        const vehicle: Vehicle = { id: state.nextIds.vehicles++, ...input };
        state.vehicles.push(vehicle);
        persist();
        return clone(vehicle);
      },
      async update(id, input: VehicleInput) {
        const index = state.vehicles.findIndex((vehicle) => vehicle.id === id);
        if (index < 0) throw new Error('车辆不存在');
        const updated: Vehicle = { ...state.vehicles[index]!, ...input };
        state.vehicles[index] = updated;
        persist();
        return clone(updated);
      },
      async remove(id) {
        state.vehicles = state.vehicles.filter((vehicle) => vehicle.id !== id);
        persist();
      },
    },
    stores: {
      async list() {
        return clone(state.stores);
      },
      async findById(id) {
        const found = state.stores.find((store) => store.id === id);
        return found ? clone(found) : null;
      },
      async listServices(storeId) {
        const serviceIds = new Set(
          state.storeServices
            .filter((item) => item.storeId === storeId)
            .map((item) => item.serviceId),
        );
        return clone(state.services.filter((service) => serviceIds.has(service.id)));
      },
      async offersService(storeId, serviceId) {
        return state.storeServices.some(
          (item) => item.storeId === storeId && item.serviceId === serviceId,
        );
      },
    },
    services: {
      async list() {
        return clone(state.services);
      },
      async findById(id) {
        const found = state.services.find((service) => service.id === id);
        return found ? clone(found) : null;
      },
    },
    appointments: {
      async listByUser(userId) {
        return clone(
          state.appointments
            .filter((appointment) => appointment.userId === userId)
            .sort((a, b) => (a.date + a.startTime < b.date + b.startTime ? 1 : -1)),
        );
      },
      async findById(id) {
        const found = state.appointments.find((appointment) => appointment.id === id);
        return found ? clone(found) : null;
      },
      async create(input) {
        const appointment: Appointment = { id: state.nextIds.appointments++, ...input };
        state.appointments.push(appointment);
        persist();
        return clone(appointment);
      },
      async updateStatus(id, status: AppointmentStatus) {
        const found = state.appointments.find((appointment) => appointment.id === id);
        if (!found) throw new Error('预约不存在');
        found.status = status;
        persist();
      },
      async reschedule(id, date, startTime, endTime) {
        const found = state.appointments.find((appointment) => appointment.id === id);
        if (!found) throw new Error('预约不存在');
        found.date = date;
        found.startTime = startTime;
        found.endTime = endTime;
        persist();
      },
      async countActiveAtSlot(storeId, date, startTime, excludeId) {
        return state.appointments.filter(
          (appointment) =>
            appointment.storeId === storeId &&
            appointment.date === date &&
            appointment.startTime === startTime &&
            (appointment.status === 'pending' || appointment.status === 'confirmed') &&
            appointment.id !== excludeId,
        ).length;
      },
    },
    session,
  };
}
