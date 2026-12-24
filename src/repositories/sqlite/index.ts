import Database from '@tauri-apps/plugin-sql';
import { SCHEMA_STATEMENTS } from '@/db/schema';
import { buildSeedData } from '@/db/seed';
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
import { createLocalStorageSession } from '@/repositories/mock';

interface UserRow {
  id: number;
  phone: string;
  password_hash: string;
  nickname: string;
  created_at: string;
}

interface VehicleRow {
  id: number;
  user_id: number;
  brand: string;
  model: string;
  plate_no: string;
  mileage: number;
  created_at: string;
}

interface StoreRow {
  id: number;
  name: string;
  address: string;
  phone: string;
  business_hours: string;
  description: string;
}

interface ServiceRow {
  id: number;
  name: string;
  category: string;
  price: number;
  duration_min: number;
  description: string;
}

interface AppointmentRow {
  id: number;
  user_id: number;
  vehicle_id: number;
  store_id: number;
  service_id: number;
  date: string;
  start_time: string;
  end_time: string;
  status: AppointmentStatus;
  remark: string;
  created_at: string;
}

function mapUser(row: UserRow): UserRecord {
  return {
    id: row.id,
    phone: row.phone,
    passwordHash: row.password_hash,
    nickname: row.nickname,
    createdAt: row.created_at,
  };
}

function mapVehicle(row: VehicleRow): Vehicle {
  return {
    id: row.id,
    userId: row.user_id,
    brand: row.brand,
    model: row.model,
    plateNo: row.plate_no,
    mileage: row.mileage,
    createdAt: row.created_at,
  };
}

function mapStore(row: StoreRow): Store {
  return {
    id: row.id,
    name: row.name,
    address: row.address,
    phone: row.phone,
    businessHours: row.business_hours,
    description: row.description,
  };
}

function mapService(row: ServiceRow): Service {
  return {
    id: row.id,
    name: row.name,
    category: row.category,
    price: row.price,
    durationMin: row.duration_min,
    description: row.description,
  };
}

function mapAppointment(row: AppointmentRow): Appointment {
  return {
    id: row.id,
    userId: row.user_id,
    vehicleId: row.vehicle_id,
    storeId: row.store_id,
    serviceId: row.service_id,
    date: row.date,
    startTime: row.start_time,
    endTime: row.end_time,
    status: row.status,
    remark: row.remark,
    createdAt: row.created_at,
  };
}

async function countRows(db: Database, table: string): Promise<number> {
  const rows = await db.select<Array<{ count: number }>>(`SELECT COUNT(*) as count FROM ${table}`);
  return Number(rows[0]?.count ?? 0);
}

async function seedDatabase(db: Database): Promise<void> {
  const seed = buildSeedData();

  if ((await countRows(db, 'stores')) === 0) {
    for (const store of seed.stores) {
      await db.execute(
        `INSERT INTO stores (id, name, address, phone, business_hours, description)
         VALUES (?, ?, ?, ?, ?, ?)`,
        [store.id, store.name, store.address, store.phone, store.businessHours, store.description],
      );
    }
  }

  if ((await countRows(db, 'services')) === 0) {
    for (const service of seed.services) {
      await db.execute(
        `INSERT INTO services (id, name, category, price, duration_min, description)
         VALUES (?, ?, ?, ?, ?, ?)`,
        [
          service.id,
          service.name,
          service.category,
          service.price,
          service.durationMin,
          service.description,
        ],
      );
    }
  }

  if ((await countRows(db, 'store_services')) === 0) {
    for (const item of seed.storeServices) {
      await db.execute(
        `INSERT INTO store_services (store_id, service_id) VALUES (?, ?)`,
        [item.storeId, item.serviceId],
      );
    }
  }

  if ((await countRows(db, 'users')) === 0) {
    for (const user of seed.users) {
      await db.execute(
        `INSERT INTO users (id, phone, password_hash, nickname, created_at)
         VALUES (?, ?, ?, ?, ?)`,
        [user.id, user.phone, user.passwordHash, user.nickname, user.createdAt],
      );
    }
    for (const vehicle of seed.vehicles) {
      await db.execute(
        `INSERT INTO vehicles (id, user_id, brand, model, plate_no, mileage, created_at)
         VALUES (?, ?, ?, ?, ?, ?, ?)`,
        [
          vehicle.id,
          vehicle.userId,
          vehicle.brand,
          vehicle.model,
          vehicle.plateNo,
          vehicle.mileage,
          vehicle.createdAt,
        ],
      );
    }
    for (const appointment of seed.appointments) {
      await db.execute(
        `INSERT INTO appointments
          (id, user_id, vehicle_id, store_id, service_id, date, start_time, end_time, status, remark, created_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
        [
          appointment.id,
          appointment.userId,
          appointment.vehicleId,
          appointment.storeId,
          appointment.serviceId,
          appointment.date,
          appointment.startTime,
          appointment.endTime,
          appointment.status,
          appointment.remark,
          appointment.createdAt,
        ],
      );
    }
  }
}

export async function createSqliteRepositories(
  session: SessionRepository = createLocalStorageSession(),
): Promise<Repositories> {
  const db = await Database.load('sqlite:car_appointment.db');

  for (const statement of SCHEMA_STATEMENTS) {
    await db.execute(statement);
  }
  await seedDatabase(db);

  return {
    users: {
      async findByPhone(phone) {
        const rows = await db.select<UserRow[]>('SELECT * FROM users WHERE phone = ? LIMIT 1', [
          phone,
        ]);
        return rows[0] ? mapUser(rows[0]) : null;
      },
      async findById(id) {
        const rows = await db.select<UserRow[]>('SELECT * FROM users WHERE id = ? LIMIT 1', [id]);
        return rows[0] ? mapUser(rows[0]) : null;
      },
      async create(input) {
        const result = await db.execute(
          `INSERT INTO users (phone, password_hash, nickname, created_at) VALUES (?, ?, ?, ?)`,
          [input.phone, input.passwordHash, input.nickname, input.createdAt],
        );
        return {
          id: Number(result.lastInsertId),
          phone: input.phone,
          passwordHash: input.passwordHash,
          nickname: input.nickname,
          createdAt: input.createdAt,
        };
      },
    },
    vehicles: {
      async listByUser(userId) {
        const rows = await db.select<VehicleRow[]>(
          'SELECT * FROM vehicles WHERE user_id = ? ORDER BY id DESC',
          [userId],
        );
        return rows.map(mapVehicle);
      },
      async findById(id) {
        const rows = await db.select<VehicleRow[]>('SELECT * FROM vehicles WHERE id = ? LIMIT 1', [
          id,
        ]);
        return rows[0] ? mapVehicle(rows[0]) : null;
      },
      async create(input) {
        const result = await db.execute(
          `INSERT INTO vehicles (user_id, brand, model, plate_no, mileage, created_at)
           VALUES (?, ?, ?, ?, ?, ?)`,
          [input.userId, input.brand, input.model, input.plateNo, input.mileage, input.createdAt],
        );
        return { id: Number(result.lastInsertId), ...input };
      },
      async update(id, input: VehicleInput) {
        await db.execute(
          `UPDATE vehicles SET brand = ?, model = ?, plate_no = ?, mileage = ? WHERE id = ?`,
          [input.brand, input.model, input.plateNo, input.mileage, id],
        );
        const rows = await db.select<VehicleRow[]>('SELECT * FROM vehicles WHERE id = ? LIMIT 1', [
          id,
        ]);
        if (!rows[0]) throw new Error('车辆不存在');
        return mapVehicle(rows[0]);
      },
      async remove(id) {
        await db.execute('DELETE FROM vehicles WHERE id = ?', [id]);
      },
    },
    stores: {
      async list() {
        const rows = await db.select<StoreRow[]>('SELECT * FROM stores ORDER BY id ASC');
        return rows.map(mapStore);
      },
      async findById(id) {
        const rows = await db.select<StoreRow[]>('SELECT * FROM stores WHERE id = ? LIMIT 1', [id]);
        return rows[0] ? mapStore(rows[0]) : null;
      },
      async listServices(storeId) {
        const rows = await db.select<ServiceRow[]>(
          `SELECT s.* FROM services s
           INNER JOIN store_services ss ON ss.service_id = s.id
           WHERE ss.store_id = ?
           ORDER BY s.id ASC`,
          [storeId],
        );
        return rows.map(mapService);
      },
      async offersService(storeId, serviceId) {
        const rows = await db.select<Array<{ count: number }>>(
          `SELECT COUNT(*) as count FROM store_services WHERE store_id = ? AND service_id = ?`,
          [storeId, serviceId],
        );
        return Number(rows[0]?.count ?? 0) > 0;
      },
    },
    services: {
      async list() {
        const rows = await db.select<ServiceRow[]>('SELECT * FROM services ORDER BY id ASC');
        return rows.map(mapService);
      },
      async findById(id) {
        const rows = await db.select<ServiceRow[]>('SELECT * FROM services WHERE id = ? LIMIT 1', [
          id,
        ]);
        return rows[0] ? mapService(rows[0]) : null;
      },
    },
    appointments: {
      async listByUser(userId) {
        const rows = await db.select<AppointmentRow[]>(
          `SELECT * FROM appointments WHERE user_id = ?
           ORDER BY date DESC, start_time DESC`,
          [userId],
        );
        return rows.map(mapAppointment);
      },
      async findById(id) {
        const rows = await db.select<AppointmentRow[]>(
          'SELECT * FROM appointments WHERE id = ? LIMIT 1',
          [id],
        );
        return rows[0] ? mapAppointment(rows[0]) : null;
      },
      async create(input) {
        const result = await db.execute(
          `INSERT INTO appointments
            (user_id, vehicle_id, store_id, service_id, date, start_time, end_time, status, remark, created_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
          [
            input.userId,
            input.vehicleId,
            input.storeId,
            input.serviceId,
            input.date,
            input.startTime,
            input.endTime,
            input.status,
            input.remark,
            input.createdAt,
          ],
        );
        return { id: Number(result.lastInsertId), ...input };
      },
      async updateStatus(id, status) {
        await db.execute('UPDATE appointments SET status = ? WHERE id = ?', [status, id]);
      },
      async reschedule(id, date, startTime, endTime) {
        await db.execute(
          'UPDATE appointments SET date = ?, start_time = ?, end_time = ? WHERE id = ?',
          [date, startTime, endTime, id],
        );
      },
      async countActiveAtSlot(storeId, date, startTime, excludeId) {
        const rows = await db.select<Array<{ count: number }>>(
          `SELECT COUNT(*) as count FROM appointments
           WHERE store_id = ? AND date = ? AND start_time = ?
             AND status IN ('pending', 'confirmed')
             AND id != ?`,
          [storeId, date, startTime, excludeId ?? -1],
        );
        return Number(rows[0]?.count ?? 0);
      },
    },
    session,
  };
}
