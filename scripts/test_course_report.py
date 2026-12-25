#!/usr/bin/env python3
"""Structural, content and layout checks for the generated course report."""

from __future__ import annotations

import sys
import unittest
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import course_report_data as data  # noqa: E402

DOC_PATH = ROOT / "docs" / data.REPORT_FILENAME

SECTION_HEADINGS = (
    "1．课程设计目的",
    "2．课程设计任务与要求：",
    "3．课程设计说明书",
    "4. 课程设计成果：实验报告、打包可运行安卓应用程序",
    "5．课程设计心得与体会",
    "6．课程设计附录1：参考文献",
)


def body_text(document):
    return "".join(node.text or "" for node in document.element.body.iter(qn("w:t")))


class CourseReportDataTest(unittest.TestCase):
    def test_inline_code_markers_are_paired(self):
        for row_index, blocks in data.SECTION_BLOCKS.items():
            for block in blocks:
                kind = block[0]
                if kind in ("p", "bullet"):
                    with self.subTest(row=row_index, kind=kind, text=block[1][:24]):
                        self.assertEqual(block[1].count("`") % 2, 0)
                elif kind == "table":
                    _, caption, headers, rows, _widths, _font_size = block
                    self.assertNotIn("`", caption)
                    for value in list(headers) + [cell for row in rows for cell in row]:
                        self.assertEqual(str(value).count("`") % 2, 0, value)
                elif kind == "figure":
                    self.assertNotIn("`", block[2])
                elif kind == "screens":
                    self.assertNotIn("`", block[1])
                    for _filename, subcaption in block[2]:
                        self.assertNotIn("`", subcaption)

    def test_expected_asset_counts(self):
        table_count = sum(
            1 for blocks in data.SECTION_BLOCKS.values()
            for block in blocks if block[0] == "table"
        )
        figure_count = sum(
            1 for blocks in data.SECTION_BLOCKS.values()
            for block in blocks if block[0] in ("figure", "screens")
        )
        code_count = sum(
            1 for blocks in data.SECTION_BLOCKS.values()
            for block in blocks if block[0] == "code"
        )
        self.assertEqual(table_count, 19)
        self.assertEqual(figure_count, 10)
        self.assertEqual(code_count, 4)
        self.assertEqual(len(data.REFERENCES), 13)


class CourseReportDocumentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not DOC_PATH.exists():
            raise RuntimeError(f"Report has not been generated: {DOC_PATH}")
        cls.document = Document(DOC_PATH)
        cls.text = body_text(cls.document)
        with zipfile.ZipFile(DOC_PATH) as archive:
            cls.archive_names = archive.namelist()
            cls.document_xml = archive.read("word/document.xml").decode("utf-8")
            cls.header_xml = "".join(
                archive.read(name).decode("utf-8")
                for name in cls.archive_names
                if name.startswith("word/header") and name.endswith(".xml")
            )

    def test_cover_fields_are_filled(self):
        paragraphs = [paragraph.text for paragraph in self.document.paragraphs]
        cover_text = "\n".join(paragraphs)
        self.assertIn(data.COVER["title"], cover_text)
        self.assertIn(data.COVER["college"], cover_text)
        self.assertIn(data.COVER["period"], cover_text)
        self.assertIn(data.COVER["place"], cover_text)
        self.assertIn("姓    名：", paragraphs[6])
        self.assertIn("学    号：", paragraphs[6])
        self.assertIn("2026年12月25日", self.document.tables[0].cell(0, 0).text)

    def test_template_placeholders_are_removed(self):
        for placeholder in (
            "XXXX",
            "2024年1月19日",
            "2025.11.17",
            "2025.11.28",
            "Android Studio 2022.03",
            "使用Java语言",
        ):
            with self.subTest(placeholder=placeholder):
                self.assertNotIn(placeholder, self.text)
        self.assertNotIn("**", self.text)

    def test_outer_template_table_and_six_sections_are_preserved(self):
        self.assertGreaterEqual(len(self.document.tables), 2)
        body_table = self.document.tables[1]
        self.assertEqual(len(body_table.rows), 12)
        for row_index, heading in zip((0, 2, 4, 6, 8, 10), SECTION_HEADINGS):
            with self.subTest(heading=heading):
                self.assertEqual(body_table.cell(row_index, 0).text.strip(), heading)
        for row_index in (1, 3, 5, 7, 9, 11):
            self.assertGreater(len(body_table.cell(row_index, 0).text.strip()), 80)
        self.assertIn("w:tblBorders", body_table._tbl.xml)

    def test_header_page_fields_are_preserved(self):
        self.assertIn("移动应用开发课程设计报告", self.header_xml)
        self.assertIn(" PAGE ", self.header_xml)
        self.assertIn("NUMPAGES", self.header_xml)

    def test_key_project_facts_are_present(self):
        for fact in (
            "基于 Android 的移动端汽车保养预约 APP",
            "Tauri 2",
            "Vue 3",
            "TypeScript",
            "SQLite",
            "Mock",
            "Repository",
            "9 个测试文件",
            "32 项自动化测试",
            "pnpm test",
            "pnpm build",
            "SHA-256",
            "app-universal-debug.apk",
            "app-x86_64-debug.apk",
            "168,560,594",
            "180,628,776",
            "com.you.carcareappointment",
            "minSdk 24",
            "targetSdk 36",
            "users",
            "vehicles",
            "stores",
            "services",
            "store_services",
            "appointments",
        ):
            with self.subTest(fact=fact):
                self.assertIn(fact, self.text)

    def test_numbered_tables_figures_and_code_listings_are_complete(self):
        for number in range(1, 16):
            self.assertIn(f"表 3-{number} ", self.text)
        for number in range(1, 5):
            self.assertIn(f"表 4-{number} ", self.text)
        for number in range(1, 6):
            self.assertIn(f"图 3-{number} ", self.text)
            self.assertIn(f"图 4-{number} ", self.text)
        for number in range(1, 5):
            self.assertIn(f"代码 3-{number} ", self.text)

    def test_inline_code_is_rendered_without_prose_backticks(self):
        # Only the two backticks of the SQL template literal in code 3-2 remain.
        self.assertEqual(self.text.count("`"), 2)
        self.assertIn("`SELECT COUNT(*)", self.text)
        self.assertIn("AND id != ?`", self.text)
        self.assertIn('w:ascii="Consolas"', self.document_xml)

    def test_references_are_complete(self):
        for entry in data.REFERENCES:
            with self.subTest(entry=entry[:30]):
                self.assertIn(entry, self.text)
        self.assertIn("[13]", self.text)
        self.assertNotIn("[14]", self.text)
        for url in (
            "https://vuejs.org/guide/introduction.html",
            "https://pinia.vuejs.org/",
            "https://v2.tauri.app/",
            "https://www.sqlite.org/docs.html",
            "https://tailwindcss.com/docs",
            "https://www.typescriptlang.org/docs/",
            "https://vitest.dev/guide/",
            "https://developer.android.com/build",
        ):
            self.assertIn(url, self.text)

    def test_diagrams_and_screenshots_are_embedded(self):
        self.assertGreaterEqual(len(self.document.inline_shapes), 19)
        media = [name for name in self.archive_names if name.startswith("word/media/")]
        self.assertGreaterEqual(len(media), 20)
        self.assertTrue(all(name.endswith(".png") for name in media))
        self.assertGreater(DOC_PATH.stat().st_size, 1_000_000)

    def test_layout_guards_are_applied(self):
        self.assertIn("<w:cantSplit", self.document_xml)
        self.assertIn("<w:tblHeader", self.document_xml)
        self.assertIn("<w:snapToGrid", self.document_xml)
        self.assertIn("<w:pageBreakBefore", self.document_xml)


if __name__ == "__main__":
    unittest.main(verbosity=2)
