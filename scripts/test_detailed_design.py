#!/usr/bin/env python3
"""Structural and coverage checks for the detailed-design Word document."""

from __future__ import annotations

import unittest
import zipfile
from pathlib import Path

from docx import Document

from detailed_design_data import ALL_CLASSES, PAGE_SPECS, SHARED_COMPONENTS

ROOT = Path(__file__).resolve().parents[1]
DOC_PATH = ROOT / "docs" / "汽车保养预约APP详细设计.docx"


def all_text(document):
    parts = [paragraph.text for paragraph in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            parts.extend(cell.text for cell in row.cells)
    return "\n".join(parts)


class DetailedDesignDocumentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not DOC_PATH.exists():
            raise RuntimeError(f"Document has not been generated: {DOC_PATH}")
        cls.document = Document(DOC_PATH)
        cls.text = all_text(cls.document)

    def test_every_design_class_is_documented(self):
        self.assertGreaterEqual(len(ALL_CLASSES), 30)
        for cls in ALL_CLASSES:
            with self.subTest(class_name=cls["name"]):
                self.assertIn(cls["name"], self.text)
                for method in cls["methods"]:
                    if method.startswith("+"):
                        self.assertIn(":", method)

    def test_typed_method_signatures_exist(self):
        for signature in (
            "registerUser(input: RegisterInput): Promise<User>",
            "createVehicle(userId: number, input: VehicleInput): Promise<Vehicle>",
            "createAppointment(userId: number, input: AppointmentInput): Promise<Appointment>",
            "rescheduleAppointment(userId: number, appointmentId: number, input: RescheduleInput): Promise<Appointment>",
            "countActiveAtSlot(storeId: number, date: string, startTime: string, excludeId?: number): Promise<number>",
            "generateSlots(businessHours: string): TimeSlot[]",
        ):
            with self.subTest(signature=signature):
                self.assertIn(signature, self.text)
        self.assertIn("+ 表示 public", self.text)
        self.assertIn("PascalCase", self.text)

    def test_all_ui_pages_and_shared_components_exist(self):
        self.assertIn("BookingPage", self.text)
        for spec in PAGE_SPECS:
            with self.subTest(page=spec["name"]):
                self.assertIn(spec["name"], self.text)
                for component, _, _ in spec["components"]:
                    self.assertIn(component, self.text)
        for component, _, _ in SHARED_COMPONENTS:
            with self.subTest(shared_component=component):
                self.assertIn(component, self.text)
        for control in ("phoneInput", "loginButton", "storeFilter", "slotOptionList", "remarkInput"):
            self.assertIn(control, self.text)

    def test_database_design_is_complete(self):
        for table in ("users", "vehicles", "stores", "services", "store_services", "appointments"):
            self.assertIn(table, self.text)
        for field in ("password_hash", "plate_no", "business_hours", "duration_min", "start_time", "created_at"):
            self.assertIn(field, self.text)
        for data_type in ("INTEGER", "TEXT", "REAL"):
            self.assertIn(data_type, self.text)
        self.assertIn("PRAGMA table_info", self.text)
        self.assertIn("idx_appointments_slot", self.text)
        self.assertIn("idx_appointments_user", self.text)

    def test_all_diagrams_are_embedded(self):
        # 14 class diagrams, 15 UI diagrams and 4 database diagrams.
        self.assertGreaterEqual(len(self.document.inline_shapes), 33)
        with zipfile.ZipFile(DOC_PATH) as archive:
            media = [name for name in archive.namelist() if name.startswith("word/media/")]
            self.assertGreaterEqual(len(media), 33)

    def test_document_is_nonempty(self):
        self.assertGreater(DOC_PATH.stat().st_size, 500_000)
        self.assertGreaterEqual(len(self.document.tables), 25)


if __name__ == "__main__":
    unittest.main(verbosity=2)
