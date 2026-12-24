#!/usr/bin/env python3
"""Generate the MVP overview-design Word document and its simplified class diagrams."""

from __future__ import annotations

import math
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "汽车保养预约APP概要设计.docx"
FONT_REGULAR = Path(r"C:\Windows\Fonts\msyh.ttc")
FONT_BOLD = Path(r"C:\Windows\Fonts\msyhbd.ttc")

BLUE = "1F4E78"
LIGHT_BLUE = "D9EAF7"
PALE_BLUE = "EEF5FA"
GRAY = "666666"
WHITE = "FFFFFF"


def set_run_font(run, name="宋体", size=10.5, bold=None, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:eastAsia"), name)


def set_style_font(style, name, size, bold=False, color=None):
    style.font.name = name
    style.font.size = Pt(size)
    style.font.bold = bold
    if color:
        style.font.color.rgb = RGBColor.from_string(color)
    rpr = style._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:eastAsia"), name)


def shade_cell(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def set_cell(cell, text, *, bold=False, color=None, size=9, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.alignment = align
    paragraph.paragraph_format.space_before = Pt(2)
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.line_spacing = 1.1
    run = paragraph.add_run(str(text))
    set_run_font(run, size=size, bold=bold, color=color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_table(document, headers, rows, widths=None, font_size=9):
    table = document.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for index, header in enumerate(headers):
        cell = table.rows[0].cells[index]
        set_cell(cell, header, bold=True, color=WHITE, size=font_size, align=WD_ALIGN_PARAGRAPH.CENTER)
        shade_cell(cell, BLUE)
        if widths:
            cell.width = Cm(widths[index])
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        for index, value in enumerate(values):
            set_cell(cells[index], value, size=font_size)
            if widths:
                cells[index].width = Cm(widths[index])
            if row_index % 2 == 1:
                shade_cell(cells[index], PALE_BLUE)
    document.add_paragraph().paragraph_format.space_after = Pt(0)
    return table


def add_body(document, text, *, bold=False, align=None):
    paragraph = document.add_paragraph()
    if align is not None:
        paragraph.alignment = align
    paragraph.paragraph_format.first_line_indent = Cm(0.74)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(6)
    run = paragraph.add_run(text)
    set_run_font(run, bold=bold)
    return paragraph


def add_bullet(document, text):
    paragraph = document.add_paragraph(style="List Bullet")
    paragraph.paragraph_format.line_spacing = 1.35
    paragraph.paragraph_format.space_after = Pt(3)
    run = paragraph.add_run(text)
    set_run_font(run)
    return paragraph


def add_caption(document, text):
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(8)
    run = paragraph.add_run(text)
    set_run_font(run, size=9, color=GRAY)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for element in (begin, instr, separate, text, end):
        run._r.append(element)
    set_run_font(run, size=9, color=GRAY)


def configure_section(section, landscape=False):
    if landscape:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(29.7)
        section.page_height = Cm(21)
        section.left_margin = Cm(1.6)
        section.right_margin = Cm(1.6)
        section.top_margin = Cm(1.6)
        section.bottom_margin = Cm(1.6)
    else:
        section.orientation = WD_ORIENT.PORTRAIT
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(2.2)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
    section.header_distance = Cm(0.8)
    section.footer_distance = Cm(0.8)
    header = section.header
    header.is_linked_to_previous = False
    paragraph = header.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    paragraph.text = ""
    run = paragraph.add_run("汽车保养预约 APP 概要设计（MVP）")
    set_run_font(run, size=8.5, color=GRAY)
    footer = section.footer
    footer.is_linked_to_previous = False
    footer.paragraphs[0].text = ""
    add_page_number(footer.paragraphs[0])


def font(size, bold=False):
    return ImageFont.truetype(str(FONT_BOLD if bold else FONT_REGULAR), size)


def centered_text(draw, xy, text, text_font, fill="#16354D"):
    box = draw.textbbox((0, 0), text, font=text_font)
    x = xy[0] - (box[2] - box[0]) / 2
    y = xy[1] - (box[3] - box[1]) / 2 - box[1]
    draw.text((x, y), text, font=text_font, fill=fill)


def class_box(draw, rect, title, lines, header="#1F4E78", body="#EEF5FA"):
    x1, y1, x2, y2 = rect
    draw.rounded_rectangle(rect, radius=14, fill=body, outline=header, width=4)
    draw.rounded_rectangle((x1, y1, x2, y1 + 62), radius=12, fill=header, outline=header)
    draw.rectangle((x1, y1 + 45, x2, y1 + 62), fill=header)
    centered_text(draw, ((x1 + x2) / 2, y1 + 31), title, font(34, True), "#FFFFFF")
    if len(lines) == 1:
        centered_text(draw, ((x1 + x2) / 2, y1 + 100), lines[0], font(27), "#334E68")
    else:
        for index, line in enumerate(lines):
            centered_text(draw, ((x1 + x2) / 2, y1 + 88 + index * 37), line, font(25), "#334E68")


def relation(draw, points, label, label_xy, arrow=False):
    draw.line(points, fill="#527A99", width=4, joint="curve")
    if arrow:
        (x1, y1), (x2, y2) = points[-2], points[-1]
        angle = math.atan2(y2 - y1, x2 - x1)
        length = 18
        spread = 0.55
        p1 = (x2 - length * math.cos(angle - spread), y2 - length * math.sin(angle - spread))
        p2 = (x2 - length * math.cos(angle + spread), y2 - length * math.sin(angle + spread))
        draw.polygon([(x2, y2), p1, p2], fill="#527A99")
    label_box = draw.textbbox((0, 0), label, font=font(25))
    width = label_box[2] - label_box[0]
    height = label_box[3] - label_box[1]
    draw.rounded_rectangle(
        (label_xy[0] - width / 2 - 8, label_xy[1] - height / 2 - 8,
         label_xy[0] + width / 2 + 8, label_xy[1] + height / 2 + 8),
        radius=6,
        fill="#FFFFFF",
    )
    centered_text(draw, label_xy, label, font(25), "#355C7D")


def make_entity_diagram(path):
    image = Image.new("RGB", (1900, 1250), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (950, 65), "核心实体类关系", font(46, True), "#16354D")

    class_box(draw, (70, 180, 420, 370), "User", ["<<实体类>>", "用户"])
    class_box(draw, (70, 550, 420, 740), "Vehicle", ["<<实体类>>", "车辆"])
    class_box(draw, (745, 350, 1145, 570), "Appointment", ["<<实体类>>", "预约"])
    class_box(draw, (1480, 150, 1830, 340), "Store", ["<<实体类>>", "门店"])
    class_box(draw, (1480, 530, 1830, 720), "Service", ["<<实体类>>", "服务项目"])
    class_box(draw, (745, 880, 1145, 1070), "TimeSlot", ["<<值对象>>", "预约时段"])

    relation(draw, [(420, 275), (585, 275), (585, 420), (745, 420)], "1  拥有  0..*", (575, 240))
    relation(draw, [(245, 370), (245, 550)], "1  拥有  0..*", (390, 460))
    relation(draw, [(420, 645), (585, 645), (585, 510), (745, 510)], "1  对应  0..*", (570, 690))
    relation(draw, [(1145, 420), (1310, 420), (1310, 245), (1480, 245)], "0..*  预约于  1", (1300, 380))
    relation(draw, [(1145, 510), (1310, 510), (1310, 625), (1480, 625)], "0..*  选择  1", (1300, 555))
    relation(draw, [(1655, 340), (1655, 530)], "0..*  提供  0..*", (1450, 435))
    relation(draw, [(945, 570), (945, 880)], "使用固定时段", (1120, 745), arrow=True)

    centered_text(draw, (950, 1160), "Store 与 Service 的多对多关系由 store_services 关联表实现", font(28), "#52697A")
    image.save(path, "PNG", optimize=True)


def make_layer_diagram(path):
    image = Image.new("RGB", (1900, 1550), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (950, 55), "业务服务与数据访问类依赖关系", font(46, True), "#16354D")
    boxes = [
        ((125, 110, 1775, 270), "页面 / 组件", ["LoginPage、RegisterPage、StoreListPage、ServiceListPage", "BookingPage、AppointmentListPage、VehicleListPage 等"]),
        ((125, 370, 1775, 530), "状态管理类", ["AuthStore、BookingStore"]),
        ((125, 630, 1775, 820), "业务服务类", ["AuthService、VehicleService、StoreCatalogService", "ServiceCatalogService、AppointmentService、SlotService"]),
        ((125, 920, 1775, 1110), "数据访问接口", ["UserRepository、VehicleRepository、StoreRepository", "ServiceRepository、AppointmentRepository、SessionRepository"]),
        ((125, 1210, 1775, 1400), "数据访问适配器", ["SqliteRepositoryAdapter（Android / Tauri）", "MockRepositoryAdapter（浏览器 / 自动化测试）"]),
    ]
    colors = ["#486581", "#3574A5", "#1F6F78", "#7A5195", "#8C5A2B"]
    for index, (rect, title, lines) in enumerate(boxes):
        class_box(draw, rect, title, lines, header=colors[index], body="#F5F8FA")
    for y1, y2, label in [(270, 370, "调用"), (530, 630, "调用业务方法"), (820, 920, "依赖接口"), (1110, 1210, "接口实现")]:
        relation(draw, [(950, y1), (950, y2)], label, (1150, (y1 + y2) / 2), arrow=True)
    centered_text(draw, (950, 1480), "RepositoryFactory 负责运行环境检测、适配器创建与统一访问", font(28), "#52697A")
    image.save(path, "PNG", optimize=True)


ENTITY_CLASSES = [
    ("User", "用户实体，保存账号、昵称及密码摘要等身份信息。"),
    ("Vehicle", "车辆实体，保存车辆归属、品牌、车型、车牌号和里程。"),
    ("Store", "门店实体，保存门店地址、联系电话、营业时间及简介。"),
    ("Service", "服务项目实体，保存服务分类、价格、预计工时及说明。"),
    ("Appointment", "预约实体，关联用户、车辆、门店和服务，记录时段、状态与备注。"),
    ("TimeSlot", "预约时段值对象，封装开始时间和结束时间，不单独建表。"),
]

STATE_CLASSES = [
    ("AuthStore", "保存当前用户和登录初始化状态，向页面提供认证操作。"),
    ("BookingStore", "保存预约流程草稿，在提交成功后清空临时选择。"),
]

SERVICE_CLASSES = [
    ("AuthService", "处理注册、登录、退出、登录态恢复及手机号、密码校验。"),
    ("VehicleService", "处理车辆查询、新增、修改、删除及归属和输入校验。"),
    ("StoreCatalogService", "处理门店列表、门店详情及门店可提供服务查询。"),
    ("ServiceCatalogService", "处理服务项目列表和服务详情查询。"),
    ("AppointmentService", "处理预约创建、查询、取消、改期、状态流转及冲突校验。"),
    ("SlotService", "根据门店营业时间生成固定预约时段。"),
]

REPOSITORY_CLASSES = [
    ("UserRepository", "定义用户按手机号、主键查询及用户创建操作。"),
    ("VehicleRepository", "定义车辆按用户查询、详情、新增、更新和删除操作。"),
    ("StoreRepository", "定义门店查询、门店服务查询及服务提供关系校验。"),
    ("ServiceRepository", "定义服务项目列表和详情查询操作。"),
    ("AppointmentRepository", "定义预约持久化、状态与时间更新、时段占用统计操作。"),
    ("SessionRepository", "定义当前登录用户标识的读取和写入操作。"),
    ("SqliteRepositoryAdapter", "在 Android / Tauri 环境实现 SQLite 持久化、建表和种子数据初始化。"),
    ("MockRepositoryAdapter", "在浏览器和测试环境实现内存或 localStorage 数据持久化。"),
    ("RepositoryFactory", "检测运行环境，创建适配器并向业务层提供统一 Repository 集合。"),
]

METHOD_ROWS = [
    ("User", "—（实体数据访问器从略）"),
    ("Vehicle", "—（实体数据访问器从略）"),
    ("Store", "—（实体数据访问器从略）"),
    ("Service", "—（实体数据访问器从略）"),
    ("Appointment", "—（实体数据访问器从略）"),
    ("TimeSlot", "—（值对象数据访问器从略）"),
    ("AuthStore", "restore、login、register、logout"),
    ("BookingStore", "reset"),
    ("AuthService", "validatePhone、registerUser、loginUser、restoreSession、logoutUser"),
    ("VehicleService", "validateVehicleInput、listVehicles、createVehicle、updateVehicle、deleteVehicle"),
    ("StoreCatalogService", "listStores、getStoreDetail、listStoreServices、offersService"),
    ("ServiceCatalogService", "listServices、getServiceDetail"),
    ("AppointmentService", "listAvailableSlots、createAppointment、listAppointments、getAppointmentDetail、canModifyAppointment、cancelAppointment、rescheduleAppointment"),
    ("SlotService", "generateSlots"),
    ("UserRepository", "findByPhone、findById、create"),
    ("VehicleRepository", "listByUser、findById、create、update、remove"),
    ("StoreRepository", "list、findById、listServices、offersService"),
    ("ServiceRepository", "list、findById"),
    ("AppointmentRepository", "listByUser、findById、create、updateStatus、reschedule、countActiveAtSlot"),
    ("SessionRepository", "getUserId、setUserId"),
    ("SqliteRepositoryAdapter", "createSqliteRepositories"),
    ("MockRepositoryAdapter", "createMockRepositories、createMemorySession、createLocalStorageSession"),
    ("RepositoryFactory", "isTauriRuntime、initRepositories、getRepositories、setRepositories"),
]

DB_TABLES = {
    "users（用户表）": [
        ("id", "用户编号", "INTEGER", "8 字节", "PK，自增，非空", "用户唯一标识"),
        ("phone", "手机号", "TEXT", "11 字符", "UNIQUE，非空", "登录账号"),
        ("password_hash", "密码摘要", "TEXT", "64 字符", "非空", "SHA-256 十六进制摘要"),
        ("nickname", "用户昵称", "TEXT", "50 字符", "非空", "个人资料展示名称"),
        ("created_at", "创建时间", "TEXT", "24 字符", "非空", "ISO 8601 日期时间"),
    ],
    "vehicles（车辆表）": [
        ("id", "车辆编号", "INTEGER", "8 字节", "PK，自增，非空", "车辆唯一标识"),
        ("user_id", "用户编号", "INTEGER", "8 字节", "FK → users.id，非空", "车辆所属用户"),
        ("brand", "车辆品牌", "TEXT", "50 字符", "非空", "如大众、丰田"),
        ("model", "车辆型号", "TEXT", "50 字符", "非空", "具体车型"),
        ("plate_no", "车牌号", "TEXT", "20 字符", "非空", "保存时统一转为大写"),
        ("mileage", "当前里程", "INTEGER", "8 字节", "非空，默认 0", "单位：公里，非负整数"),
        ("created_at", "创建时间", "TEXT", "24 字符", "非空", "ISO 8601 日期时间"),
    ],
    "stores（门店表）": [
        ("id", "门店编号", "INTEGER", "8 字节", "PK，自增，非空", "门店唯一标识"),
        ("name", "门店名称", "TEXT", "100 字符", "非空", "门店展示名称"),
        ("address", "门店地址", "TEXT", "200 字符", "非空", "详细地址"),
        ("phone", "联系电话", "TEXT", "20 字符", "非空", "门店联系电话"),
        ("business_hours", "营业时间", "TEXT", "100 字符", "非空", "如 09:00-18:00"),
        ("description", "门店简介", "TEXT", "500 字符", "非空，默认空串", "门店介绍"),
    ],
    "services（服务项目表）": [
        ("id", "服务编号", "INTEGER", "8 字节", "PK，自增，非空", "服务唯一标识"),
        ("name", "服务名称", "TEXT", "100 字符", "非空", "保养项目名称"),
        ("category", "服务分类", "TEXT", "50 字符", "非空", "如常规保养、检查"),
        ("price", "服务价格", "REAL", "8 字节", "非空", "单位：元，非负"),
        ("duration_min", "预计工时", "INTEGER", "8 字节", "非空", "单位：分钟"),
        ("description", "服务说明", "TEXT", "500 字符", "非空，默认空串", "服务内容说明"),
    ],
    "store_services（门店服务关联表）": [
        ("store_id", "门店编号", "INTEGER", "8 字节", "PK，FK → stores.id", "关联门店"),
        ("service_id", "服务编号", "INTEGER", "8 字节", "PK，FK → services.id", "关联服务项目"),
    ],
    "appointments（预约表）": [
        ("id", "预约编号", "INTEGER", "8 字节", "PK，自增，非空", "预约唯一标识"),
        ("user_id", "用户编号", "INTEGER", "8 字节", "FK → users.id，非空", "预约发起人"),
        ("vehicle_id", "车辆编号", "INTEGER", "8 字节", "FK → vehicles.id，非空", "保养车辆"),
        ("store_id", "门店编号", "INTEGER", "8 字节", "FK → stores.id，非空", "预约门店"),
        ("service_id", "服务编号", "INTEGER", "8 字节", "FK → services.id，非空", "预约服务"),
        ("date", "预约日期", "TEXT", "10 字符", "非空", "格式：YYYY-MM-DD"),
        ("start_time", "开始时间", "TEXT", "5 字符", "非空", "格式：HH:MM"),
        ("end_time", "结束时间", "TEXT", "5 字符", "非空", "格式：HH:MM"),
        ("status", "预约状态", "TEXT", "16 字符", "非空，默认 pending", "pending / confirmed / completed / cancelled"),
        ("remark", "预约备注", "TEXT", "200 字符", "非空，默认空串", "用户补充说明"),
        ("created_at", "创建时间", "TEXT", "24 字符", "非空", "ISO 8601 日期时间"),
    ],
}


def build_document(entity_diagram, layer_diagram):
    document = Document()
    configure_section(document.sections[0])
    set_style_font(document.styles["Normal"], "宋体", 10.5)
    set_style_font(document.styles["Title"], "黑体", 24, True, BLUE)
    set_style_font(document.styles["Heading 1"], "黑体", 16, True, BLUE)
    set_style_font(document.styles["Heading 2"], "黑体", 13, True, "2F5597")
    set_style_font(document.styles["Heading 3"], "黑体", 11, True, "2F5597")
    for style_name in ("List Bullet", "List Number"):
        set_style_font(document.styles[style_name], "宋体", 10.5)

    document.core_properties.title = "汽车保养预约 APP 概要设计"
    document.core_properties.subject = "类分析、类方法、类关系及数据库概要设计"
    document.core_properties.author = "课程设计"
    document.core_properties.keywords = "Android, 汽车保养, 预约, 概要设计, SQLite"

    for _ in range(4):
        document.add_paragraph()
    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("汽车保养预约 APP")
    set_run_font(run, "黑体", 26, True, BLUE)
    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("概 要 设 计")
    set_run_font(run, "黑体", 30, True, BLUE)
    line = document.add_paragraph()
    line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = line.add_run("—— 类设计与数据库概要设计（MVP）——")
    set_run_font(run, "宋体", 14, False, GRAY)
    for _ in range(4):
        document.add_paragraph()
    add_table(document, ["项目", "内容"], [
        ("项目名称", "基于 Android 的移动端汽车保养预约 APP"),
        ("设计依据", "《产品设计文档》《技术方案》"),
        ("设计范围", "用户端 MVP：认证、门店、服务、车辆、预约"),
        ("技术环境", "Tauri 2 + Vue 3 + TypeScript + SQLite"),
        ("文档版本", "V1.0"),
        ("编制日期", "2026 年 12 月 25 日"),
    ], widths=[4.0, 11.0], font_size=10)
    document.add_page_break()

    document.add_heading("1 设计概述", level=1)
    document.add_heading("1.1 设计依据与范围", level=2)
    add_body(document, "本概要设计依据《汽车保养预约 APP 产品设计文档（MVP）》和《汽车保养预约 APP 技术方案（MVP）》编制，将注册登录、门店与服务浏览、车辆管理、预约下单、预约查询、取消预约和改期等用例转换为实体类、状态管理类、业务服务类及数据访问类，并给出 SQLite 数据库概要设计。")
    add_body(document, "系统仅包含用户端，不引入后端服务。Android / Tauri 环境使用 SQLite 本地持久化，浏览器预览和自动化测试使用 Mock 适配器。在线支付、商家管理端、技师排班、评价、消息推送等不属于本期设计范围。")
    document.add_heading("1.2 用例到类的映射", level=2)
    add_table(document, ["需求用例", "主要参与类"], [
        ("注册、登录、退出、登录态恢复", "User、AuthStore、AuthService、UserRepository、SessionRepository"),
        ("新增、编辑、删除、查看车辆", "Vehicle、VehicleService、VehicleRepository"),
        ("浏览门店及门店服务", "Store、Service、StoreCatalogService、StoreRepository"),
        ("浏览服务列表与服务详情", "Service、ServiceCatalogService、ServiceRepository"),
        ("选择时段并提交预约", "BookingStore、Appointment、TimeSlot、AppointmentService、SlotService"),
        ("查看预约列表与详情", "Appointment、AppointmentService、AppointmentRepository"),
        ("取消预约、预约改期", "Appointment、AppointmentService、AppointmentRepository、SlotService"),
    ], widths=[5.4, 10.6])

    document.add_heading("2 类的分析与职责", level=1)
    document.add_heading("2.1 核心实体类", level=2)
    add_table(document, ["类名", "作用"], ENTITY_CLASSES, widths=[4.0, 12.0])
    document.add_heading("2.2 状态管理类", level=2)
    add_table(document, ["类名", "作用"], STATE_CLASSES, widths=[4.0, 12.0])
    document.add_heading("2.3 业务服务类", level=2)
    add_table(document, ["类名", "作用"], SERVICE_CLASSES, widths=[4.5, 11.5])
    document.add_heading("2.4 数据访问与适配类", level=2)
    add_table(document, ["类名", "作用"], REPOSITORY_CLASSES, widths=[5.0, 11.0])

    document.add_heading("3 类的方法设计", level=1)
    add_body(document, "方法名采用 camelCase。实体类和 TimeSlot 值对象仅承载数据，其属性读写访问器统一从略，业务规则集中放在服务类中；Repository 方法仅负责数据访问，不处理预约状态流转等业务规则。")
    add_table(document, ["类名", "方法名"], METHOD_ROWS, widths=[5.0, 11.0])

    document.add_heading("4 类之间的关系", level=1)
    document.add_heading("4.1 核心实体类关系", level=2)
    add_body(document, "User 与 Vehicle、Appointment 均为一对多关系；Appointment 分别关联一个 Vehicle、Store 和 Service；Store 与 Service 为多对多关系，通过 store_services 关联表实现；TimeSlot 是由 SlotService 生成的值对象，不单独持久化。")
    document.add_picture(str(entity_diagram), width=Cm(16.2))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_caption(document, "图 1 核心实体类关系（简化类图）")

    document.add_heading("4.2 分层依赖关系", level=2)
    add_body(document, "页面通过状态管理类或直接调用业务服务完成用例；业务服务只依赖 Repository 接口；SQLite 与 Mock 适配器实现统一接口，由 RepositoryFactory 按运行环境创建。依赖方向由上层指向下层，避免页面直接访问数据库。")
    document.add_picture(str(layer_diagram), width=Cm(16.2))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_caption(document, "图 2 业务服务与数据访问类依赖关系（简化类图）")

    document.add_heading("4.3 主要关系说明", level=2)
    add_table(document, ["关系类型", "类之间的关系"], [
        ("关联", "User 1 — 0..* Vehicle；User 1 — 0..* Appointment"),
        ("关联", "Vehicle 1 — 0..* Appointment；Store 1 — 0..* Appointment；Service 1 — 0..* Appointment"),
        ("多对多关联", "Store 0..* — 0..* Service，由 store_services 关联表实现"),
        ("依赖", "AuthService → UserRepository、SessionRepository"),
        ("依赖", "VehicleService → VehicleRepository"),
        ("依赖", "StoreCatalogService → StoreRepository；ServiceCatalogService → ServiceRepository"),
        ("依赖", "AppointmentService → AppointmentRepository、VehicleRepository、StoreRepository、ServiceRepository、SlotService"),
        ("依赖", "AuthStore → AuthService；BookingStore 保存 AppointmentService 所需的预约草稿"),
        ("实现", "SqliteRepositoryAdapter、MockRepositoryAdapter 实现各 Repository 接口"),
        ("创建 / 选择", "RepositoryFactory → SqliteRepositoryAdapter、MockRepositoryAdapter"),
    ], widths=[3.4, 12.6])

    landscape = document.add_section(WD_SECTION.NEW_PAGE)
    configure_section(landscape, landscape=True)
    document.add_heading("5 数据库概要设计", level=1)
    document.add_heading("5.1 设计约定", level=2)
    add_body(document, "数据库采用 SQLite，共设计 users、vehicles、stores、services、store_services、appointments 六张表。主键统一使用 INTEGER 自增编号，日期时间以 ISO 8601 文本保存，金额使用 REAL 保存并在展示层保留两位小数。")
    add_body(document, "长度列中，TEXT 按设计字符数给出，INTEGER / REAL 按字节数给出。SQLite 的 TEXT 为动态长度类型，表内长度是设计与输入校验上限，不代表 SQLite 强制截断；PK 表示主键，FK 表示外键，UNIQUE 表示唯一约束。")
    add_table(document, ["表名", "中文名称", "用途"], [
        ("users", "用户表", "保存注册账号和登录凭证摘要"),
        ("vehicles", "车辆表", "保存用户名下车辆"),
        ("stores", "门店表", "保存可预约门店"),
        ("services", "服务项目表", "保存保养服务项目"),
        ("store_services", "门店服务关联表", "实现门店与服务的多对多关系"),
        ("appointments", "预约表", "保存预约时段、关联对象和状态"),
    ], widths=[5.0, 5.0, 15.0], font_size=9)

    for index, (table_name, rows) in enumerate(DB_TABLES.items(), start=2):
        document.add_heading(f"5.{index} {table_name}", level=2)
        add_table(
            document,
            ["字段名", "中文名", "数据类型", "长度", "约束 / 默认值", "说明"],
            rows,
            widths=[4.0, 3.0, 2.5, 2.6, 6.2, 7.0],
            font_size=8.5,
        )

    document.add_heading("5.8 表间关系与索引", level=2)
    add_bullet(document, "users.id → vehicles.user_id、appointments.user_id：一个用户可拥有多辆车并提交多条预约。")
    add_bullet(document, "vehicles.id → appointments.vehicle_id：一条预约对应一辆保养车辆。")
    add_bullet(document, "stores.id → appointments.store_id；services.id → appointments.service_id：一条预约对应一个门店和一个服务项目。")
    add_bullet(document, "store_services(store_id, service_id) 为联合主键，防止同一门店重复关联同一服务。")
    add_bullet(document, "users.phone 建唯一约束，保证一个手机号只注册一个账号。")
    add_bullet(document, "idx_appointments_slot(store_id, date, start_time)：支持门店日期时段占用查询。")
    add_bullet(document, "idx_appointments_user(user_id, status)：支持按用户和预约状态筛选预约列表。")
    add_body(document, "预约时段冲突由 AppointmentService 在创建和改期时校验：同一门店、同一日期、同一开始时间下，状态为 pending 或 confirmed 的预约视为占用；改期时排除当前预约自身。由于已取消和已完成记录仍需保留，不对时段字段建立全表唯一约束。")

    document.add_heading("6 关键业务约束摘要", level=1)
    add_bullet(document, "注册：手机号须为合法的 11 位大陆手机号且唯一，密码至少 6 位；数据库只保存 SHA-256 摘要。")
    add_bullet(document, "车辆：品牌、车型、车牌号必填，里程为非负整数；只能修改或删除当前用户自己的车辆。")
    add_bullet(document, "预约：车辆、门店、服务、日期和时段必须有效，门店必须提供所选服务，不能选择过去日期，备注不超过 200 字。")
    add_bullet(document, "状态流转：提交后为 pending；pending / confirmed 可取消或改期；completed / cancelled 不可再修改。")
    add_bullet(document, "数据初始化：首次启动创建数据表并幂等写入门店、服务及关联种子数据。")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document.save(OUTPUT)
    return OUTPUT


def main():
    with tempfile.TemporaryDirectory(prefix="car-appointment-design-") as temp_dir:
        temp = Path(temp_dir)
        entity = temp / "entity-class-diagram.png"
        layer = temp / "layer-class-diagram.png"
        make_entity_diagram(entity)
        make_layer_diagram(layer)
        output = build_document(entity, layer)
    print(f"Generated: {output}")


if __name__ == "__main__":
    main()
