#!/usr/bin/env python3
"""Generate the detailed-design Word document with UML, UI and SQLite diagrams."""

from __future__ import annotations

import re
import sqlite3
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from PIL import Image, ImageDraw, ImageFont

from detailed_design_data import (
    ALL_CLASSES,
    BOOKING_COMPONENTS,
    BOOKING_STEPS,
    CLASS_GROUPS,
    PAGE_SPECS,
    SHARED_COMPONENTS,
)
from generate_overview_design import (
    BLUE,
    DB_TABLES,
    GRAY,
    add_body,
    add_bullet,
    add_caption,
    add_table,
    centered_text,
    configure_section,
    font,
    make_entity_diagram,
    relation,
    set_run_font,
    set_style_font,
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "汽车保养预约APP详细设计.docx"
CONSOLAS = Path(r"C:\Windows\Fonts\consola.ttf")


def wrap_line(draw, text, text_font, max_width, indent="  "):
    if not text:
        return [""]
    lines = []
    current = ""
    for char in text:
        candidate = current + char
        if current and draw.textlength(candidate, font=text_font) > max_width:
            lines.append(current)
            current = indent + char
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def class_layout(draw, cls, width):
    attr_font = font(23)
    method_font = font(22)
    attributes = []
    methods = []
    for item in cls["attributes"] or ["—"]:
        attributes.extend(wrap_line(draw, item, attr_font, width - 44))
    for item in cls["methods"] or ["—"]:
        methods.extend(wrap_line(draw, item, method_font, width - 44))
    height = 78 + 34 + len(attributes) * 32 + 34 + len(methods) * 32 + 22
    return attributes, methods, height


def draw_uml_box(draw, cls, x, y, width, layout):
    attributes, methods, height = layout
    draw.rounded_rectangle((x, y, x + width, y + height), radius=10, fill="#FFFFFF", outline="#1F4E78", width=3)
    draw.rounded_rectangle((x, y, x + width, y + 78), radius=9, fill="#1F4E78")
    draw.rectangle((x, y + 60, x + width, y + 78), fill="#1F4E78")
    centered_text(draw, (x + width / 2, y + 18), f"<<{cls['stereotype']}>>", font(20), "#D9EAF7")
    centered_text(draw, (x + width / 2, y + 51), cls["name"], font(31, True), "#FFFFFF")
    cursor = y + 78
    draw.rectangle((x, cursor, x + width, cursor + 34), fill="#EAF2F8")
    draw.text((x + 18, cursor + 4), "属性", font=font(21, True), fill="#1F4E78")
    cursor += 34
    for line in attributes:
        draw.text((x + 20, cursor + 3), line, font=font(23), fill="#243B53")
        cursor += 32
    draw.line((x, cursor, x + width, cursor), fill="#8AA9C2", width=2)
    draw.rectangle((x, cursor + 1, x + width, cursor + 34), fill="#EAF2F8")
    draw.text((x + 18, cursor + 5), "方法", font=font(21, True), fill="#1F4E78")
    cursor += 34
    for line in methods:
        draw.text((x + 20, cursor + 3), line, font=font(22), fill="#243B53")
        cursor += 32


def make_uml_diagram(path, title, classes, note):
    scratch = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    longest = max((len(line) for cls in classes for line in cls["methods"]), default=0)
    columns = 1 if len(classes) == 1 or longest > 72 else 2
    gap = 40
    box_width = (1780 - gap * (columns - 1)) // columns
    rows = [classes[index:index + columns] for index in range(0, len(classes), columns)]
    layouts = [[class_layout(scratch, cls, box_width) for cls in row] for row in rows]
    total_height = 130 + sum(max(item[2] for item in row) + 42 for row in layouts) + 90
    image = Image.new("RGB", (1900, total_height), "#F8FAFC")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (950, 50), title, font(42, True), "#16354D")
    y = 115
    for row, row_layout in zip(rows, layouts):
        row_height = max(item[2] for item in row_layout)
        for column, (cls, layout) in enumerate(zip(row, row_layout)):
            x = 60 + column * (box_width + gap)
            draw_uml_box(draw, cls, x, y, box_width, layout)
        y += row_height + 42
    note_lines = wrap_line(draw, note, font(24), 1740, indent="")
    for line in note_lines[:2]:
        centered_text(draw, (950, total_height - 62 + note_lines.index(line) * 30), line, font(24), "#52697A")
    image.save(path, "PNG", optimize=True)


def phone_text(draw, xy, text, size=22, color="#243B53", bold=False):
    draw.text(xy, text, font=font(size, bold), fill=color)


def render_phone(blocks):
    image = Image.new("RGB", (540, 1000), "#F5F7FA")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((1, 1, 538, 998), radius=32, outline="#334E68", width=4)
    phone_text(draw, (24, 12), "9:41", 17, "#52697A")
    phone_text(draw, (465, 12), "5G  ▰", 16, "#52697A")
    y = 48
    active_tab = None
    for block in blocks:
        kind = block[0]
        if kind == "tabbar":
            active_tab = block[1]
            continue
        if kind == "header":
            draw.rectangle((4, y, 536, y + 64), fill="#FFFFFF")
            phone_text(draw, (22, y + 17), "‹", 34, "#52697A")
            centered_text(draw, (270, y + 31), block[1], font(25, True), "#172B4D")
            y += 76
        elif kind == "title":
            phone_text(draw, (28, y + 12), block[1], 32, "#172B4D", True)
            phone_text(draw, (28, y + 57), block[2], 19, "#7B8794")
            y += 108
        elif kind == "hero":
            draw.rounded_rectangle((12, y, 528, y + 190), radius=20, fill="#2563EB")
            phone_text(draw, (32, y + 18), block[1], 21, "#DBEAFE")
            phone_text(draw, (32, y + 52), block[2], 29, "#FFFFFF", True)
            for index, label in enumerate(("预约保养", "我的车辆")):
                x = 30 + index * 246
                draw.rounded_rectangle((x, y + 110, x + 226, y + 172), radius=14, fill="#4B83ED")
                centered_text(draw, (x + 113, y + 141), label, font(23, True), "#FFFFFF")
            y += 204
        elif kind in ("input", "select"):
            phone_text(draw, (28, y), block[1], 20, "#52697A")
            draw.rounded_rectangle((24, y + 30, 516, y + 86), radius=12, fill="#FFFFFF", outline="#D9E2EC")
            phone_text(draw, (42, y + 44), block[2], 21, "#6B7C8F")
            if kind == "select":
                phone_text(draw, (476, y + 43), "⌄", 24, "#52697A")
            y += 102
        elif kind == "button":
            color = "#EF4444" if "退出" in block[1] else "#2563EB"
            draw.rounded_rectangle((24, y + 4, 516, y + 62), radius=13, fill=color)
            centered_text(draw, (270, y + 33), block[1], font(23, True), "#FFFFFF")
            y += 78
        elif kind == "buttons":
            for index, label in enumerate(block[1:3]):
                x = 24 + index * 252
                primary = index == 1 and label not in ("取消预约", "删除")
                fill = "#2563EB" if primary else "#FFFFFF"
                text_color = "#FFFFFF" if primary else ("#EF4444" if "取消" in label or "删除" in label else "#52697A")
                draw.rounded_rectangle((x, y + 4, x + 240, y + 62), radius=13, fill=fill, outline="#D9E2EC")
                centered_text(draw, (x + 120, y + 33), label, font(22, True), text_color)
            y += 80
        elif kind == "link":
            phone_text(draw, (32, y + 5), block[1], 20, "#2563EB")
            y += 44
        elif kind == "notice":
            lines = wrap_line(draw, block[1], font(19), 448, indent="")
            height = max(58, len(lines) * 28 + 22)
            draw.rounded_rectangle((24, y, 516, y + height), radius=12, fill="#E8F1FD")
            for index, line in enumerate(lines):
                phone_text(draw, (40, y + 12 + index * 28), line, 19, "#2B6CB0")
            y += height + 14
        elif kind == "card":
            title, lines, buttons = block[1], block[2], block[3]
            height = 48 + len(lines) * 31 + (58 if buttons else 18)
            draw.rounded_rectangle((20, y, 520, y + height), radius=16, fill="#FFFFFF", outline="#E5EAF0")
            phone_text(draw, (38, y + 15), title, 22, "#172B4D", True)
            line_y = y + 51
            for line in lines:
                phone_text(draw, (38, line_y), line, 19, "#6B7C8F")
                line_y += 31
            if buttons:
                button_y = y + height - 51
                for index, label in enumerate(buttons):
                    button_width = (462 - (len(buttons) - 1) * 10) // len(buttons)
                    x = 38 + index * (button_width + 10)
                    fill = "#2563EB" if index == len(buttons) - 1 else "#EDF2F7"
                    text_color = "#FFFFFF" if index == len(buttons) - 1 else "#52697A"
                    draw.rounded_rectangle((x, button_y, x + button_width, button_y + 38), radius=10, fill=fill)
                    centered_text(draw, (x + button_width / 2, button_y + 19), label, font(18, True), text_color)
            y += height + 14
        elif kind == "chips":
            phone_text(draw, (28, y), block[1], 20, "#52697A", True)
            x = 26
            for index, label in enumerate(block[2].split("  ")):
                width = max(72, len(label) * 22 + 24)
                if x + width > 516:
                    break
                fill = "#2563EB" if index == 0 else "#FFFFFF"
                color = "#FFFFFF" if index == 0 else "#6B7C8F"
                draw.rounded_rectangle((x, y + 32, x + width, y + 72), radius=20, fill=fill, outline="#E5EAF0")
                centered_text(draw, (x + width / 2, y + 52), label, font(18), color)
                x += width + 10
            y += 88
        elif kind == "stepper":
            labels = ["门店", "服务", "车辆", "时间", "确认"]
            for index, label in enumerate(labels):
                x = 62 + index * 104
                fill = "#2563EB" if index == 0 else "#D9E2EC"
                color = "#FFFFFF" if index == 0 else "#7B8794"
                draw.ellipse((x - 17, y + 4, x + 17, y + 38), fill=fill)
                centered_text(draw, (x, y + 21), str(index + 1), font(18, True), color)
                centered_text(draw, (x, y + 57), label, font(18), "#52697A")
            y += 82
        elif kind == "slots":
            phone_text(draw, (28, y), "选择预约时段", 20, "#52697A", True)
            for index, label in enumerate(block[1:5]):
                x = 24 + (index % 2) * 252
                slot_y = y + 34 + (index // 2) * 68
                fill = "#2563EB" if index == 0 else ("#E5E7EB" if index == 3 else "#FFFFFF")
                color = "#FFFFFF" if index == 0 else ("#A0AEBB" if index == 3 else "#52697A")
                draw.rounded_rectangle((x, slot_y, x + 240, slot_y + 54), radius=12, fill=fill, outline="#D9E2EC")
                centered_text(draw, (x + 120, slot_y + 27), label + ("（已约满）" if index == 3 else ""), font(18), color)
            y += 184
        elif kind == "textarea":
            phone_text(draw, (28, y), block[1], 20, "#52697A")
            draw.rounded_rectangle((24, y + 30, 516, y + 132), radius=12, fill="#FFFFFF", outline="#D9E2EC")
            lines = wrap_line(draw, block[2], font(18), 440, indent="")
            for index, line in enumerate(lines[:3]):
                phone_text(draw, (40, y + 44 + index * 26), line, 18, "#9AA5B1")
            y += 148
        elif kind == "profile":
            draw.rectangle((4, y, 536, y + 116), fill="#FFFFFF")
            draw.ellipse((28, y + 18, 108, y + 98), fill="#2563EB")
            centered_text(draw, (68, y + 58), block[1], font(31, True), "#FFFFFF")
            phone_text(draw, (128, y + 24), block[2], 25, "#172B4D", True)
            phone_text(draw, (128, y + 66), block[3], 20, "#7B8794")
            y += 130
        elif kind == "menu":
            height = len(block[1:]) * 50
            draw.rounded_rectangle((20, y, 520, y + height), radius=16, fill="#FFFFFF")
            for index, label in enumerate(block[1:]):
                row_y = y + index * 50
                phone_text(draw, (40, row_y + 12), label, 22, "#334E68")
                phone_text(draw, (480, row_y + 10), "›", 26, "#A0AEBB")
            y += height + 16
        if y > 890:
            break
    if active_tab:
        draw.rectangle((4, 914, 536, 996), fill="#FFFFFF", outline="#E5EAF0")
        for index, label in enumerate(("首页", "预约", "我的")):
            x = 90 + index * 180
            color = "#2563EB" if label == active_tab else "#9AA5B1"
            centered_text(draw, (x, 943), "●", font(22), color)
            centered_text(draw, (x, 974), label, font(19), color)
    return image


def make_ui_diagram(path, spec):
    image = Image.new("RGB", (1900, 1200), "#F8FAFC")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (950, 45), f"{spec['name']}｜{spec['title']}", font(40, True), "#16354D")
    phone = render_phone(spec["blocks"])
    image.paste(phone, (60, 120))
    x, y = 680, 130
    widths = [350, 300, 450]
    headers = ["组件标识", "组件类型", "用途 / 交互"]
    draw.rounded_rectangle((x, y, x + sum(widths), y + 900), radius=12, fill="#FFFFFF", outline="#9FB3C8", width=2)
    draw.rectangle((x, y, x + sum(widths), y + 64), fill="#1F4E78")
    cursor = x
    for header, width in zip(headers, widths):
        centered_text(draw, (cursor + width / 2, y + 32), header, font(24, True), "#FFFFFF")
        cursor += width
    row_y = y + 64
    for component, component_type, usage in spec["components"]:
        usage_lines = wrap_line(draw, usage, font(21), widths[2] - 24, indent="")
        name_lines = wrap_line(draw, component, font(21), widths[0] - 24, indent="")
        row_height = max(74, len(usage_lines) * 29 + 20, len(name_lines) * 29 + 20)
        draw.rectangle((x, row_y, x + sum(widths), row_y + row_height), fill="#F2F6FA" if (row_y // 74) % 2 else "#FFFFFF")
        cursor = x
        for width in widths:
            draw.line((cursor, row_y, cursor, row_y + row_height), fill="#D9E2EC", width=1)
            cursor += width
        for index, line in enumerate(name_lines):
            phone_text(draw, (x + 12, row_y + 12 + index * 29), line, 21, "#1F4E78", True)
        phone_text(draw, (x + widths[0] + 12, row_y + 12), component_type, 20, "#52697A")
        for index, line in enumerate(usage_lines):
            phone_text(draw, (x + widths[0] + widths[1] + 12, row_y + 12 + index * 29), line, 21, "#334E68")
        row_y += row_height
        if row_y > y + 870:
            break
    centered_text(draw, (1240, 1090), f"路由：{spec['route']}", font(24), "#52697A")
    image.save(path, "PNG", optimize=True)


def make_contact_sheet(path, title, steps):
    image = Image.new("RGB", (1900, 1200), "#F8FAFC")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (950, 45), title, font(40, True), "#16354D")
    positions = [50, 680, 1310] if len(steps) == 3 else [350, 1010]
    for x, (step_title, blocks) in zip(positions, steps):
        centered_text(draw, (x + 270, 94), step_title, font(25, True), "#1F4E78")
        image.paste(render_phone(blocks), (x, 130))
    image.save(path, "PNG", optimize=True)


def draw_db_table(draw, rect, table_name, fields):
    x1, y1, x2, y2 = rect
    draw.rounded_rectangle(rect, radius=10, fill="#FFFFFF", outline="#1F4E78", width=3)
    draw.rounded_rectangle((x1, y1, x2, y1 + 54), radius=9, fill="#1F4E78")
    draw.rectangle((x1, y1 + 40, x2, y1 + 54), fill="#1F4E78")
    centered_text(draw, ((x1 + x2) / 2, y1 + 27), table_name, font(27, True), "#FFFFFF")
    for index, field in enumerate(fields):
        draw.text((x1 + 16, y1 + 66 + index * 29), field, font=font(19), fill="#334E68")


def make_er_diagram(path):
    image = Image.new("RGB", (1900, 1280), "#F8FAFC")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (950, 48), "SQLite 数据库实体关系图（ERD）", font(42, True), "#16354D")
    draw_db_table(draw, (50, 130, 570, 390), "users", ["PK  id : INTEGER", "UQ  phone : TEXT(11)", "    password_hash : TEXT(64)", "    nickname : TEXT(50)", "    created_at : TEXT(24)"])
    draw_db_table(draw, (50, 720, 570, 1060), "vehicles", ["PK  id : INTEGER", "FK  user_id : INTEGER", "    brand : TEXT(50)", "    model : TEXT(50)", "    plate_no : TEXT(20)", "    mileage : INTEGER", "    created_at : TEXT(24)"])
    draw_db_table(draw, (690, 120, 1200, 405), "stores", ["PK  id : INTEGER", "    name : TEXT(100)", "    address : TEXT(200)", "    phone : TEXT(20)", "    business_hours : TEXT(100)", "    description : TEXT(500)"])
    draw_db_table(draw, (690, 510, 1200, 700), "store_services", ["PK,FK  store_id : INTEGER", "PK,FK  service_id : INTEGER"])
    draw_db_table(draw, (1320, 120, 1840, 405), "services", ["PK  id : INTEGER", "    name : TEXT(100)", "    category : TEXT(50)", "    price : REAL", "    duration_min : INTEGER", "    description : TEXT(500)"])
    draw_db_table(draw, (1270, 650, 1860, 1135), "appointments", ["PK  id : INTEGER", "FK  user_id : INTEGER", "FK  vehicle_id : INTEGER", "FK  store_id : INTEGER", "FK  service_id : INTEGER", "    date : TEXT(10)", "    start_time : TEXT(5)", "    end_time : TEXT(5)", "    status : TEXT(16)", "    remark : TEXT(200)", "    created_at : TEXT(24)"])
    relation(draw, [(310, 390), (310, 720)], "1 : N", (390, 555))
    relation(draw, [(570, 315), (630, 315), (630, 790), (1270, 790)], "1 : N", (900, 755))
    relation(draw, [(570, 870), (1270, 870)], "1 : N", (900, 835))
    relation(draw, [(1200, 340), (1235, 340), (1235, 680), (1270, 680)], "1 : N", (1170, 655))
    relation(draw, [(1580, 405), (1580, 650)], "1 : N", (1660, 525))
    relation(draw, [(945, 405), (945, 510)], "1 : N", (1030, 458))
    relation(draw, [(1200, 580), (1260, 580), (1260, 340), (1320, 340)], "N : 1", (1260, 305))
    centered_text(draw, (950, 1215), "PK：主键    FK：外键    UQ：唯一约束    字段括号内为设计长度", font(25), "#52697A")
    image.save(path, "PNG", optimize=True)


def load_actual_schema():
    schema_text = (ROOT / "src" / "db" / "schema.ts").read_text(encoding="utf-8")
    statements = re.findall(r"`([^`]+)`", schema_text, flags=re.S)
    connection = sqlite3.connect(":memory:")
    for statement in statements:
        connection.execute(statement)
    return connection, sqlite3.sqlite_version


def pragma_lines(connection, table):
    lines = [f"sqlite> PRAGMA table_info({table});", "cid  name                 type     notnull  default  pk"]
    for cid, name, data_type, not_null, default, pk in connection.execute(f"PRAGMA table_info({table})"):
        lines.append(f"{cid:<4} {name:<20} {data_type:<8} {not_null:<8} {str(default):<8} {pk}")
    return lines


def schema_screenshot_lines(connection, version, tables, include_indexes=False):
    lines = [f"SQLite version {version}    Database: car_appointment.db", "sqlite> .tables", "appointments  services  store_services  stores  users  vehicles", ""]
    for table in tables:
        lines.extend(pragma_lines(connection, table))
        lines.append("")
    if include_indexes:
        lines.append("sqlite> PRAGMA index_list(appointments);")
        lines.append("seq  name                       unique  origin")
        for row in connection.execute("PRAGMA index_list(appointments)"):
            lines.append(f"{row[0]:<4} {row[1]:<26} {row[2]:<7} {row[3]}")
        lines.extend(["", "sqlite> PRAGMA foreign_key_list(vehicles);", "id  table   from     to       on_delete"])
        for row in connection.execute("PRAGMA foreign_key_list(vehicles)"):
            lines.append(f"{row[0]:<3} {row[2]:<7} {row[3]:<8} {row[4]:<8} {row[6]}")
    return lines


def make_terminal(path, title, lines):
    line_height = 33
    height = max(700, 120 + len(lines) * line_height + 50)
    image = Image.new("RGB", (1900, height), "#0F172A")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1900, 72), fill="#1E293B")
    for index, color in enumerate(("#EF4444", "#F59E0B", "#22C55E")):
        draw.ellipse((28 + index * 38, 24, 46 + index * 38, 42), fill=color)
    draw.text((150, 18), title, font=font(26, True), fill="#E2E8F0")
    console_font = ImageFont.truetype(str(CONSOLAS), 23)
    y = 96
    for line in lines:
        color = "#7DD3FC" if line.startswith("sqlite>") else ("#A7F3D0" if re.match(r"^\d", line) else "#E2E8F0")
        draw.text((34, y), line, font=console_font, fill=color)
        y += line_height
    image.save(path, "PNG", optimize=True)


def add_figure(document, image_path, caption, max_width=24.5, max_height=14.2):
    with Image.open(image_path) as image:
        width_px, height_px = image.size
    width = max_width
    height = width * height_px / width_px
    if height > max_height:
        height = max_height
        width = height * width_px / height_px
    document.add_picture(str(image_path), width=Cm(width), height=Cm(height))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_caption(document, caption)


def build_document(images):
    document = Document()
    configure_section(document.sections[0], landscape=True)
    set_style_font(document.styles["Normal"], "宋体", 10.5)
    set_style_font(document.styles["Title"], "黑体", 24, True, BLUE)
    set_style_font(document.styles["Heading 1"], "黑体", 16, True, BLUE)
    set_style_font(document.styles["Heading 2"], "黑体", 13, True, "2F5597")
    set_style_font(document.styles["Heading 3"], "黑体", 11, True, "2F5597")
    document.core_properties.title = "汽车保养预约 APP 详细设计"
    document.core_properties.subject = "完整类图、用户界面设计图、SQLite 数据库设计截图"
    document.core_properties.author = "课程设计"

    for _ in range(3):
        document.add_paragraph()
    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("汽车保养预约 APP")
    set_run_font(run, "黑体", 28, True, BLUE)
    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("详 细 设 计")
    set_run_font(run, "黑体", 32, True, BLUE)
    line = document.add_paragraph()
    line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = line.add_run("完整类图 · 用户界面设计图 · 数据库设计截图")
    set_run_font(run, "宋体", 15, False, GRAY)
    for _ in range(2):
        document.add_paragraph()
    add_table(document, ["项目", "内容"], [
        ("设计依据", "《产品设计文档》《技术方案》《概要设计》"),
        ("类模型", f"{len(ALL_CLASSES)} 个实体、DTO、状态、服务、接口、适配器及工厂类"),
        ("界面范围", "13 个业务页面、预约五步流程、改期弹窗及 6 个共享 / 布局组件"),
        ("数据库", "SQLite 六表结构、ER 图、实际 PRAGMA 查询截图"),
        ("文档版本 / 日期", "V1.0 / 2026 年 12 月 25 日"),
    ], widths=[5.0, 18.0], font_size=10)

    document.add_page_break()
    document.add_heading("1 详细设计说明", level=1)
    add_body(document, "本详细设计在项目概要设计基础上展开，完整给出类的属性、数据类型、方法参数与返回类型，并依据现有 Vue 页面绘制用户界面设计图。数据库截图由 src/db/schema.ts 中的建表语句在 SQLite 内实际执行后生成，确保表名、字段和索引与项目一致。")
    document.add_heading("1.1 UML 与命名约定", level=2)
    add_table(document, ["约定", "表达方式和示例"], [
        ("类名", "PascalCase，首字母大写，如 AppointmentService、UserRepository"),
        ("属性 / 方法名", "camelCase，如 plateNo、createAppointment、countActiveAtSlot"),
        ("可见性", "+ 表示 public，- 表示 private，# 表示 protected"),
        ("属性类型", "number、string、boolean、AppointmentStatus、实体类型或联合类型"),
        ("方法签名", "方法名(参数名: 参数类型): 返回类型；异步结果使用 Promise<T>"),
        ("可选参数 / 可空", "excludeId?: number 表示可选；User | null 表示可空"),
        ("继承 / 实现", "UserRecord 继承 User；SlotAvailability 继承 TimeSlot；适配器实现 Repository 接口"),
    ], widths=[5.0, 19.5])
    document.add_heading("1.2 类图覆盖清单", level=2)
    add_table(document, ["类别", "类名"], [
        ("实体 / 值对象 / 枚举", "User、UserRecord、Vehicle、Store、Service、Appointment、TimeSlot、SlotAvailability、AppointmentStatus"),
        ("输入 DTO", "RegisterInput、LoginInput、VehicleInput、AppointmentInput、RescheduleInput"),
        ("状态管理", "AuthStore、BookingStore"),
        ("业务服务", "AuthService、VehicleService、StoreCatalogService、ServiceCatalogService、AppointmentService、SlotService"),
        ("数据访问接口", "UserRepository、VehicleRepository、StoreRepository、ServiceRepository、AppointmentRepository、SessionRepository"),
        ("适配器 / 工厂 / 上下文", "SqliteRepositoryAdapter、MockRepositoryAdapter、RepositoryFactory、Repositories"),
    ], widths=[5.0, 19.5])

    document.add_page_break()
    document.add_heading("2 所有类的完整类图", level=1)
    add_body(document, "类图中的属性均标注数据类型，方法均标注参数名、参数类型和返回类型。实体的 getter / setter 用于完整表达数据访问接口；实际业务校验仍由服务类负责，避免绕过预约状态和冲突规则。")
    document.add_heading("2.1 核心实体关系总图", level=2)
    add_figure(document, images["entity_relation"], "图 2-1 核心实体关系总图", max_height=13.8)
    for index, (group_title, classes, note) in enumerate(CLASS_GROUPS, start=2):
        document.add_page_break()
        document.add_heading(f"2.{index} {group_title}", level=2)
        add_body(document, note)
        add_figure(document, images[f"class_{index - 2}"], f"图 2-{index} {group_title}", max_height=14.2)

    document.add_page_break()
    document.add_heading(f"2.{len(CLASS_GROUPS) + 2} 关键方法详细约束", level=2)
    add_table(document, ["方法", "前置条件与处理", "返回 / 异常"], [
        ("AuthService.registerUser", "手机号格式合法且未注册；密码至少 6 位；写入 SHA-256 摘要并保存会话", "Promise<User>；失败抛出明确错误"),
        ("AuthService.loginUser", "按手机号读取用户并比较密码摘要", "成功返回 User；失败提示手机号或密码错误"),
        ("VehicleService.createVehicle", "品牌、车型、车牌必填，里程为非负整数", "返回新 Vehicle；非法输入抛出错误"),
        ("VehicleService.updateVehicle", "车辆存在且 vehicle.userId 等于当前 userId", "返回更新后的 Vehicle；越权视为不存在"),
        ("SlotService.generateSlots", "解析营业时间，按 120 分钟递增，不能完整生成的尾段舍弃", "TimeSlot[]；无有效区间时返回默认时段"),
        ("AppointmentService.createAppointment", "车辆归属、门店、服务、门店服务关系、日期和时段均有效；时段无冲突", "返回 pending 状态 Appointment"),
        ("AppointmentService.cancelAppointment", "预约属于当前用户且状态为 pending / confirmed", "状态更新为 cancelled；其他状态拒绝"),
        ("AppointmentService.rescheduleAppointment", "预约可修改，新日期和时段有效；冲突检查排除当前预约 id", "返回更新后的 Appointment"),
    ], widths=[6.0, 12.5, 6.0], font_size=8.5)

    document.add_heading(f"2.{len(CLASS_GROUPS) + 3} 服务与数据访问方法签名索引", level=2)
    signature_rows = []
    for cls in ALL_CLASSES:
        if any(token in cls["name"] for token in ("Service", "Repository", "Adapter", "Factory", "Store")) and cls["methods"]:
            signature_rows.append((cls["name"], "\n".join(cls["methods"])))
    add_table(document, ["类名", "公开及内部方法完整签名"], signature_rows, widths=[6.0, 18.5], font_size=8.2)

    document.add_page_break()
    document.add_heading("3 用户界面设计", level=1)
    document.add_heading("3.1 组件命名与使用规范", level=2)
    add_bullet(document, "Vue 页面和共享组件使用 PascalCase，例如 BookingPage、ConfirmDialog；页面组件以 Page 结尾，共享组件按功能命名。")
    add_bullet(document, "界面控件设计标识使用 camelCase，并以控件语义结尾，例如 phoneInput、loginButton、storeFilter、slotOptionList。")
    add_bullet(document, "短文本使用 input[text]，手机号使用 input[tel]，密码使用 input[password]，里程使用 input[number]，多行备注使用 textarea。")
    add_bullet(document, "页面跳转使用 RouterLink；提交、筛选、步骤切换使用 button；危险操作必须使用 ConfirmDialog 二次确认。")
    add_bullet(document, "列表为空或数据不存在时统一使用 EmptyState；预约状态统一使用 StatusBadge；顶部导航统一使用 AppHeader。")
    document.add_heading("3.2 共享组件设计", level=2)
    add_table(document, ["组件名", "Props / 状态 / 插槽", "使用场景"], SHARED_COMPONENTS, widths=[4.0, 10.0, 10.5], font_size=8.5)
    document.add_heading("3.3 页面与路由清单", level=2)
    route_rows = [(spec["name"], spec["route"], spec["title"]) for spec in PAGE_SPECS if spec["name"] != "AppointmentRescheduleDialog"]
    route_rows.insert(7, ("BookingPage", "/booking", "预约保养五步流程"))
    add_table(document, ["页面组件", "路由", "功能"], route_rows, widths=[6.0, 7.0, 11.5], font_size=8.5)

    figure_number = 1
    for spec in PAGE_SPECS[:7]:
        document.add_page_break()
        document.add_heading(f"3.{3 + figure_number} {spec['name']}（{spec['title']}）", level=2)
        add_body(document, f"路由：{spec['route']}。{spec['purpose']}")
        add_figure(document, images[f"ui_{spec['name']}"], f"图 3-{figure_number} {spec['title']}界面设计图", max_height=12.6)
        add_table(document, ["组件标识", "组件类型", "用途 / 交互"], spec["components"], widths=[6.0, 6.0, 12.5], font_size=8.5)
        figure_number += 1

    document.add_page_break()
    document.add_heading(f"3.{3 + figure_number} BookingPage（预约步骤 1—3）", level=2)
    add_body(document, "路由：/booking。步骤依次为选择门店、选择服务、选择车辆；每一步均由 nextStep 执行必填校验，选择结果写入 BookingStore。")
    add_figure(document, images["booking_1_3"], f"图 3-{figure_number} 预约保养步骤 1—3 界面设计图", max_height=13.5)
    figure_number += 1
    document.add_page_break()
    document.add_heading(f"3.{3 + figure_number} BookingPage（预约步骤 4—5）", level=2)
    add_body(document, "选择日期后查询可用时段，禁用已约满时段；确认页展示完整预约摘要，备注最多 200 字，提交成功后清空草稿并跳转预约详情。")
    add_figure(document, images["booking_4_5"], f"图 3-{figure_number} 预约保养步骤 4—5 界面设计图", max_height=13.5)
    add_table(document, ["组件标识", "组件类型", "用途 / 交互"], BOOKING_COMPONENTS, widths=[7.0, 6.0, 11.5], font_size=8.5)
    figure_number += 1

    for spec in PAGE_SPECS[7:]:
        document.add_page_break()
        document.add_heading(f"3.{3 + figure_number} {spec['name']}（{spec['title']}）", level=2)
        add_body(document, f"路由：{spec['route']}。{spec['purpose']}")
        add_figure(document, images[f"ui_{spec['name']}"], f"图 3-{figure_number} {spec['title']}界面设计图", max_height=12.6)
        add_table(document, ["组件标识", "组件类型", "用途 / 交互"], spec["components"], widths=[6.0, 6.0, 12.5], font_size=8.5)
        figure_number += 1

    document.add_page_break()
    document.add_heading("4 数据库详细设计与截图", level=1)
    add_body(document, "数据库共六张表，表名采用 snake_case 复数形式，与实体类对应：User → users、Vehicle → vehicles、Store → stores、Service → services、Appointment → appointments；Store 与 Service 的多对多关系由 store_services 表达。字段使用 snake_case，类型采用 SQLite INTEGER、TEXT、REAL。")
    document.add_heading("4.1 数据库实体关系截图", level=2)
    add_figure(document, images["db_er"], "图 4-1 数据库实体关系与字段类型设计图", max_height=14.0)
    add_body(document, "图中 PK 表示主键，FK 表示逻辑外键，UQ 表示唯一约束。vehicles.user_id 已配置 ON DELETE CASCADE；其余关联由服务层保证完整性，详细物理实现可继续补充外键约束。")

    screenshot_titles = [
        ("db_users", "4.2 users 与 vehicles 表结构截图", "图 4-2 users、vehicles 实际 PRAGMA table_info 查询结果"),
        ("db_catalog", "4.3 stores、services 与 store_services 表结构截图", "图 4-3 门店、服务及关联表实际 PRAGMA 查询结果"),
        ("db_appointments", "4.4 appointments 表结构与索引截图", "图 4-4 appointments 字段、索引及车辆外键实际查询结果"),
    ]
    for key, heading, caption in screenshot_titles:
        document.add_page_break()
        document.add_heading(heading, level=2)
        add_body(document, "以下截图由项目实际 SCHEMA_STATEMENTS 在 SQLite 中执行后，通过 PRAGMA 查询生成；cid 为字段序号，notnull=1 表示非空，pk=1 表示主键。")
        add_figure(document, images[key], caption, max_height=14.0)
    add_bullet(document, "idx_appointments_slot(store_id, date, start_time)：用于同一门店、日期和开始时间的占用查询。")
    add_bullet(document, "idx_appointments_user(user_id, status)：用于当前用户预约列表及状态筛选。")
    add_bullet(document, "users.phone 由 UNIQUE 约束自动建立唯一索引；store_services(store_id, service_id) 为联合主键。")

    document.add_page_break()
    document.add_heading("4.5 字段类型与长度数据字典", level=2)
    add_body(document, "TEXT 长度按设计字符数给出，INTEGER / REAL 按字节数给出。SQLite TEXT 为动态类型，长度由输入校验控制；日期分别为 YYYY-MM-DD、HH:MM 和 ISO 8601 格式。")
    for table_name, rows in DB_TABLES.items():
        document.add_heading(table_name, level=3)
        add_table(document, ["字段名", "中文名", "类型", "长度", "约束 / 默认值", "说明"], rows, widths=[4.0, 3.0, 2.4, 2.5, 6.0, 6.6], font_size=8.2)

    document.add_page_break()
    document.add_heading("5 设计追踪与验证", level=1)
    add_table(document, ["需求 / 用例", "类设计", "界面设计", "数据库"], [
        ("注册与登录", "AuthService、AuthStore、UserRepository", "LoginPage、RegisterPage", "users"),
        ("车辆管理", "VehicleService、VehicleRepository", "VehicleListPage、VehicleEditPage", "vehicles"),
        ("门店与服务浏览", "StoreCatalogService、ServiceCatalogService", "StoreListPage、StoreDetailPage、ServiceListPage、ServiceDetailPage", "stores、services、store_services"),
        ("预约下单", "AppointmentService、SlotService、BookingStore", "BookingPage 五步流程", "appointments"),
        ("预约查询 / 取消 / 改期", "AppointmentService、AppointmentRepository", "AppointmentListPage、AppointmentDetailPage、AppointmentRescheduleDialog", "appointments 及两个查询索引"),
        ("个人中心", "AuthStore、AuthService", "ProfilePage、ConfirmDialog", "users / SessionRepository"),
    ], widths=[4.5, 7.0, 8.0, 5.0], font_size=8.5)
    add_body(document, "本详细设计覆盖全部 MVP 业务类、页面和六张数据表，可直接作为编码检查、界面走查和数据库验收的依据。")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document.save(OUTPUT)


def main():
    with tempfile.TemporaryDirectory(prefix="car-appointment-detailed-") as temp_dir:
        temp = Path(temp_dir)
        images = {"entity_relation": temp / "entity_relation.png"}
        make_entity_diagram(images["entity_relation"])
        for index, (title, classes, note) in enumerate(CLASS_GROUPS):
            key = f"class_{index}"
            images[key] = temp / f"{key}.png"
            make_uml_diagram(images[key], title, classes, note)
        for spec in PAGE_SPECS:
            key = f"ui_{spec['name']}"
            images[key] = temp / f"{key}.png"
            make_ui_diagram(images[key], spec)
        images["booking_1_3"] = temp / "booking_1_3.png"
        images["booking_4_5"] = temp / "booking_4_5.png"
        make_contact_sheet(images["booking_1_3"], "BookingPage｜预约步骤 1—3", BOOKING_STEPS[:3])
        make_contact_sheet(images["booking_4_5"], "BookingPage｜预约步骤 4—5", BOOKING_STEPS[3:])
        images["db_er"] = temp / "db_er.png"
        make_er_diagram(images["db_er"])
        connection, version = load_actual_schema()
        for key, title, tables, indexes in [
            ("db_users", "SQLite - users / vehicles", ["users", "vehicles"], False),
            ("db_catalog", "SQLite - stores / services / store_services", ["stores", "services", "store_services"], False),
            ("db_appointments", "SQLite - appointments / indexes", ["appointments"], True),
        ]:
            images[key] = temp / f"{key}.png"
            make_terminal(images[key], title, schema_screenshot_lines(connection, version, tables, indexes))
        connection.close()
        build_document(images)
    print(f"Generated: {OUTPUT}")


if __name__ == "__main__":
    main()
