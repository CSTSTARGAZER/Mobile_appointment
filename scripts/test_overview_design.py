#!/usr/bin/env python3
"""Structural checks for the generated overview-design document."""

from __future__ import annotations

import unittest
import zipfile
from pathlib import Path

from docx import Document

ROOT = Path(__file__).resolve().parents[1]
DOC_PATH = ROOT / "docs" / "汽车保养预约APP概要设计.docx"


def document_text(document):
    parts = [paragraph.text for paragraph in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            parts.extend(cell.text for cell in row.cells)
    return "\n".join(parts)


class OverviewDesignDocumentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not DOC_PATH.exists():
            raise RuntimeError(f"Document has not been generated: {DOC_PATH}")
        cls.document = Document(DOC_PATH)
        cls.text = document_text(cls.document)

    def test_required_sections_exist(self):
        for heading in (
            "1 设计概述",
            "2 类的分析与职责",
            "3 类的方法设计",
            "4 类之间的关系",
            "5 数据库概要设计",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, self.text)

    def test_all_design_classes_and_methods_exist(self):
        classes = (
            "User", "Vehicle", "Store", "Service", "Appointment", "TimeSlot",
            "AuthStore", "BookingStore", "AuthService", "VehicleService",
            "StoreCatalogService", "ServiceCatalogService", "AppointmentService", "SlotService",
            "UserRepository", "VehicleRepository", "StoreRepository", "ServiceRepository",
            "AppointmentRepository", "SessionRepository", "SqliteRepositoryAdapter",
            "MockRepositoryAdapter", "RepositoryFactory",
        )
        for class_name in classes:
            with self.subTest(class_name=class_name):
                self.assertIn(class_name, self.text)
        for method_name in (
            "registerUser", "loginUser", "createVehicle", "updateVehicle", "deleteVehicle",
            "createAppointment", "cancelAppointment", "rescheduleAppointment",
            "generateSlots", "countActiveAtSlot",
        ):
            with self.subTest(method_name=method_name):
                self.assertIn(method_name, self.text)

    def test_database_tables_and_fields_exist(self):
        expected = {
            "users": ("id", "phone", "password_hash", "nickname", "created_at"),
            "vehicles": ("id", "user_id", "brand", "model", "plate_no", "mileage", "created_at"),
            "stores": ("id", "name", "address", "phone", "business_hours", "description"),
            "services": ("id", "name", "category", "price", "duration_min", "description"),
            "store_services": ("store_id", "service_id"),
            "appointments": (
                "id", "user_id", "vehicle_id", "store_id", "service_id", "date",
                "start_time", "end_time", "status", "remark", "created_at",
            ),
        }
        for table_name, fields in expected.items():
            with self.subTest(table=table_name):
                self.assertIn(table_name, self.text)
                for field in fields:
                    self.assertIn(field, self.text)
        for required_type in ("INTEGER", "TEXT", "REAL", "8 字节", "64 字符", "200 字符"):
            self.assertIn(required_type, self.text)

    def test_class_diagrams_are_embedded(self):
        self.assertGreaterEqual(len(self.document.inline_shapes), 2)
        with zipfile.ZipFile(DOC_PATH) as archive:
            media = [name for name in archive.namelist() if name.startswith("word/media/")]
            self.assertGreaterEqual(len(media), 2)
            self.assertIn("word/document.xml", archive.namelist())

    def test_document_is_nonempty_and_has_tables(self):
        self.assertGreater(DOC_PATH.stat().st_size, 50_000)
        self.assertGreaterEqual(len(self.document.tables), 12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
