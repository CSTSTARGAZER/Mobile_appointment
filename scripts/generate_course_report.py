#!/usr/bin/env python3
"""Generate the course-design report DOCX from the university template.

The script fills the converted Word template (cover, outer bordered table,
header and page fields), draws five design diagrams with Pillow, and embeds
curated real application screenshots. Run from the repository root:

    python scripts/generate_course_report.py
"""

from __future__ import annotations

import math
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import course_report_data as data  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "scripts" / "assets"
TEMPLATE = ASSETS / "course_report_template.docx"
SHOTS = ASSETS / "report_screenshots"
OUTPUT = ROOT / "docs" / data.REPORT_FILENAME
BUILD_DIR = Path(tempfile.gettempdir()) / "car_report_build"

# ---------------------------------------------------------------------------
# Shared visual palette (matches the blue application UI and design docs)
# ---------------------------------------------------------------------------
BLUE = "1F4E78"
APP_BLUE = "2563EB"
LIGHT_BLUE = "DCEBFA"
PALE_BLUE = "F2F7FC"
BORDER_BLUE = "8FA9C4"
GRAY = "595959"
DARK = "16354D"
WHITE = "FFFFFF"

# Pillow requires colours in "#RRGGBB" form, while python-docx uses bare hex.
P_BLUE = "#1F4E78"
P_APP_BLUE = "#2563EB"
P_PALE_BLUE = "#F2F7FC"
P_BORDER_BLUE = "#8FA9C4"
P_DARK = "#16354D"
P_WHITE = "#FFFFFF"

FONT_REGULAR = Path(r"C:\Windows\Fonts\msyh.ttc")
FONT_BOLD = Path(r"C:\Windows\Fonts\msyhbd.ttc")


# ===========================================================================
# Pillow diagram generation
# ===========================================================================
def pil_font(size: int, bold: bool = False):
    return ImageFont.truetype(str(FONT_BOLD if bold else FONT_REGULAR), size)


def centered_text(draw: ImageDraw.ImageDraw, xy, text, text_font, fill="#16354D"):
    box = draw.textbbox((0, 0), text, font=text_font)
    x = xy[0] - (box[2] - box[0]) / 2 - box[0]
    y = xy[1] - (box[3] - box[1]) / 2 - box[1]
    draw.text((x, y), text, font=text_font, fill=fill)


def wrap_text(draw, text, text_font, max_width):
    lines = []
    for raw_line in text.split("\n"):
        if not raw_line:
            lines.append("")
            continue
        current = ""
        for char in raw_line:
            candidate = current + char
            if current and draw.textlength(candidate, font=text_font) > max_width:
                lines.append(current)
                current = char
            else:
                current = candidate
        if current:
            lines.append(current)
    return lines


def draw_dashed_segment(draw, start, end, fill, width, dash=16, gap=10):
    x1, y1 = start
    x2, y2 = end
    length = math.hypot(x2 - x1, y2 - y1)
    if length == 0:
        return
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    position = 0.0
    while position < length:
        segment_end = min(position + dash, length)
        draw.line(
            [(x1 + ux * position, y1 + uy * position),
             (x1 + ux * segment_end, y1 + uy * segment_end)],
            fill=fill,
            width=width,
        )
        position += dash + gap


def draw_arrowhead(draw, start, end, fill, length=20, spread=0.55):
    x1, y1 = start
    x2, y2 = end
    angle = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - length * math.cos(angle - spread), y2 - length * math.sin(angle - spread))
    p2 = (x2 - length * math.cos(angle + spread), y2 - length * math.sin(angle + spread))
    draw.polygon([(x2, y2), p1, p2], fill=fill)


def draw_polyline(draw, points, fill="#2563EB", width=5, dashed=False, arrow=True):
    for start, end in zip(points, points[1:]):
        if dashed:
            draw_dashed_segment(draw, start, end, fill, width)
        else:
            draw.line([start, end], fill=fill, width=width)
    if arrow:
        draw_arrowhead(draw, points[-2], points[-1], fill)


def draw_label(draw, center, text, size=22, fill=P_WHITE, color=P_BLUE, bold=True):
    text_font = pil_font(size, bold)
    box = draw.textbbox((0, 0), text, font=text_font)
    half_w = (box[2] - box[0]) / 2 + 10
    half_h = (box[3] - box[1]) / 2 + 8
    rect = (center[0] - half_w, center[1] - half_h, center[0] + half_w, center[1] + half_h)
    draw.rounded_rectangle(rect, radius=10, fill=fill)
    centered_text(draw, center, text, text_font, color)


def draw_band_label(draw, rect, title, sub_lines):
    draw.rounded_rectangle(rect, radius=18, fill="#1F4E78", outline="#1F4E78")
    x1, y1, x2, y2 = rect
    cx = (x1 + x2) / 2
    total_height = 44 + len(sub_lines) * 26
    start_y = (y1 + y2) / 2 - total_height / 2 + 24
    centered_text(draw, (cx, start_y), title, pil_font(31, True), P_WHITE)
    for index, line in enumerate(sub_lines):
        centered_text(draw, (cx, start_y + 42 + index * 26), line, pil_font(19), "#D6E7F7")


def draw_info_box(draw, rect, title, sub_lines=(), *, title_size=23, sub_size=19,
                  fill=P_WHITE, outline=P_BORDER_BLUE, title_color=P_DARK, sub_color="#455A6B"):
    draw.rounded_rectangle(rect, radius=14, fill=fill, outline=outline, width=3)
    x1, y1, x2, y2 = rect
    cx = (x1 + x2) / 2
    lines = [line for line in sub_lines if line]
    total = title_size + 12 + len(lines) * (sub_size + 8)
    start_y = (y1 + y2) / 2 - total / 2 + title_size / 2 + 2
    centered_text(draw, (cx, start_y), title, pil_font(title_size, True), title_color)
    for index, line in enumerate(lines):
        centered_text(
            draw,
            (cx, start_y + title_size / 2 + 14 + sub_size / 2 + index * (sub_size + 8)),
            line,
            pil_font(sub_size),
            sub_color,
        )


def make_architecture(path: Path):
    image = Image.new("RGB", (1800, 1110), "white")
    draw = ImageDraw.Draw(image)
    bands = [
        (28, 210, "表现层", ["Vue 3", "页面 / 布局 / 组件"]),
        (266, 136, "状态层", ["Pinia", "登录态 / 预约草稿"]),
        (430, 150, "业务服务层", ["src/services", "核心业务规则"]),
        (608, 150, "数据访问层", ["Repository", "接口 / 适配器 / 工厂"]),
        (786, 250, "数据持久层", ["存储适配", "SQLite / Mock"]),
    ]
    for y, height, title, sub in bands:
        draw.rounded_rectangle((28, y, 1772, y + height), radius=20, fill="#F7FAFD",
                               outline="#D7E4F0", width=3)
        draw_band_label(draw, (44, y + 12, 286, y + height - 12), title, sub)

    # Layer 1: presentation pages
    page_boxes = [
        ("LoginPage / RegisterPage", 322, 48),
        ("HomePage / TabLayout", 796, 48),
        ("StorePage / ServicePage", 1270, 48),
        ("BookingPage（五步预约）", 322, 126),
        ("AppointmentList / Detail", 796, 126),
        ("VehiclePage / ProfilePage", 1270, 126),
    ]
    for title, x, y in page_boxes:
        draw_info_box(draw, (x, y, x + 456, y + 62), title, title_size=21, fill=P_WHITE)

    # Layer 2: Pinia / local state
    state_boxes = [
        ("AuthStore", ["当前用户 · 登录态 · 初始化状态"], 322),
        ("BookingStore", ["预约草稿 · 提交成功后 reset( )"], 797),
        ("页面局部状态", ["loading / error / slots / 表单"], 1272),
    ]
    for title, sub, x in state_boxes:
        draw_info_box(draw, (x, 288, x + 460, 382), title, sub, title_size=23, sub_size=18)

    # Layer 3: services
    service_boxes = [
        ("AuthService", ["注册 / 登录", "会话恢复 / 退出"]),
        ("VehicleService", ["车辆校验 / 增删改", "归属校验"]),
        ("AppointmentService", ["预约 / 冲突校验", "取消 / 改期"]),
        ("SlotService", ["营业时间解析", "120 分钟固定时段"]),
    ]
    for index, (title, sub) in enumerate(service_boxes):
        x = 322 + index * 358
        draw_info_box(draw, (x, 454, x + 340, 562), title, sub, title_size=22, sub_size=18)

    # Layer 4: repositories
    draw_info_box(
        draw,
        (322, 632, 1214, 734),
        "Repository 接口集合",
        ["User · Vehicle · Store · Service · Appointment · Session"],
        title_size=23,
        sub_size=18,
    )
    draw_info_box(
        draw,
        (1238, 632, 1728, 734),
        "RepositoryFactory",
        ["initRepositories( )", "检测运行环境并缓存实例"],
        title_size=23,
        sub_size=18,
    )

    # Layer 5: adapters
    draw_info_box(
        draw,
        (322, 810, 1004, 1014),
        "SQLite 适配器（Android / Tauri）",
        ["SqliteRepositoryAdapter", "sqlite:car_appointment.db · 6 张表", "建表 + 索引 + 幂等种子数据"],
        title_size=23,
        sub_size=19,
    )
    draw_info_box(
        draw,
        (1030, 810, 1728, 1014),
        "Mock 适配器（浏览器 / 测试）",
        ["MockRepositoryAdapter", "内存数据 / localStorage（car_appt_mock_db）", "Session 保存当前用户编号"],
        title_size=23,
        sub_size=19,
    )

    # Downward dependencies between layers
    for y_top, y_bottom in ((238, 266), (402, 430), (580, 608), (758, 786)):
        draw_polyline(draw, [(900, y_top + 1), (900, y_bottom - 1)], fill="#2563EB", width=4)

    centered_text(
        draw,
        (900, 1072),
        "同一套页面、状态与业务服务，按运行环境选择 SQLite 或 Mock 持久化",
        pil_font(25),
        "#455A6B",
    )
    image.save(path)


def make_modules(path: Path):
    image = Image.new("RGB", (1900, 930), "white")
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle((530, 28, 1370, 146), radius=22, fill="#1F4E78", outline="#1F4E78")
    centered_text(draw, (950, 72), "汽车保养预约 APP（用户端 MVP）", pil_font(37, True), P_WHITE)
    centered_text(draw, (950, 118), "Tauri 2 + Vue 3 + TypeScript + SQLite", pil_font(23), "#D6E7F7")

    bus_y = 196
    draw.line([(950, 146), (950, bus_y)], fill="#527A99", width=5)

    modules = [
        ("认证与导航", ["用户注册", "用户登录", "登录态恢复", "退出登录", "路由守卫与 Tab"]),
        ("首页", ["服务分类入口", "推荐门店", "快捷预约", "我的车辆入口", "底部导航"]),
        ("门店与服务", ["门店列表", "门店详情", "门店可提供服务", "服务项目列表", "服务详情"]),
        ("车辆管理", ["车辆列表", "新增车辆", "编辑车辆", "删除车辆", "归属校验"]),
        ("预约管理", ["五步预约流程", "时段生成与冲突", "预约列表筛选", "预约详情", "取消与改期"]),
        ("个人中心", ["用户信息展示", "功能入口", "关于说明", "退出登录", "本机数据保存"]),
    ]
    width, gap = 272, 26
    start_x = 75
    centers = []
    for index, (title, items) in enumerate(modules):
        x1 = start_x + index * (width + gap)
        x2 = x1 + width
        cx = (x1 + x2) / 2
        centers.append(cx)
        draw.line([(cx, bus_y), (cx, 258)], fill="#527A99", width=4)
        draw.rounded_rectangle((x1, 258, x2, 832), radius=16, fill="#F2F7FC",
                               outline="#7FA6C9", width=3)
        draw.rounded_rectangle((x1, 258, x2, 334), radius=16, fill="#1F4E78", outline="#1F4E78")
        draw.rectangle((x1, 310, x2, 334), fill="#1F4E78")
        centered_text(draw, (cx, 296), title, pil_font(27, True), P_WHITE)
        for row, item in enumerate(items):
            cy = 392 + row * 84
            draw.ellipse((x1 + 24, cy - 6, x1 + 36, cy + 6), fill="#2563EB")
            centered_text(draw, (cx + 10, cy), item, pil_font(22), "#233B53")

    draw.line([(centers[0], bus_y), (centers[-1], bus_y)], fill="#527A99", width=5)
    centered_text(
        draw,
        (950, 886),
        "业务服务：AuthService · VehicleService · AppointmentService · SlotService        数据层：Repository（SQLite / Mock）",
        pil_font(23),
        "#455A6B",
    )
    image.save(path)


def make_er(path: Path):
    image = Image.new("RGB", (2000, 1250), "white")
    draw = ImageDraw.Draw(image)

    def entity_box(x, y, width, title, fields):
        header_h = 54
        row_h = 38
        height = header_h + len(fields) * row_h + 18
        draw.rounded_rectangle((x, y, x + width, y + height), radius=14, fill=P_PALE_BLUE,
                               outline=P_BLUE, width=4)
        draw.rounded_rectangle((x, y, x + width, y + header_h), radius=14, fill=P_BLUE, outline=P_BLUE)
        draw.rectangle((x, y + header_h - 16, x + width, y + header_h), fill=P_BLUE)
        centered_text(draw, (x + width / 2, y + header_h / 2), title, pil_font(25, True), P_WHITE)
        for index, field in enumerate(fields):
            cy = y + header_h + 9 + row_h / 2 + index * row_h
            if index > 0:
                draw.line([(x + 14, cy - row_h / 2), (x + width - 14, cy - row_h / 2)],
                          fill="#D3E1EE", width=1)
            centered_text(draw, (x + width / 2, cy), field, pil_font(21), "#233B53")
        return height

    users_h = entity_box(
        50, 90, 400, "users（用户表）",
        ["id  INTEGER  PK", "phone  TEXT  UNIQUE", "password_hash  TEXT", "nickname  TEXT", "created_at  TEXT"],
    )
    vehicles_h = entity_box(
        50, 750, 400, "vehicles（车辆表）",
        ["id  INTEGER  PK", "user_id  INTEGER  FK", "brand / model  TEXT", "plate_no  TEXT",
         "mileage  INTEGER", "created_at  TEXT"],
    )
    stores_h = entity_box(
        700, 60, 420, "stores（门店表）",
        ["id  INTEGER  PK", "name / address  TEXT", "phone  TEXT", "business_hours  TEXT", "description  TEXT"],
    )
    entity_box(
        1280, 100, 380, "store_services（关联表）",
        ["store_id  INTEGER  PK", "service_id  INTEGER  PK"],
    )
    entity_box(
        1540, 520, 410, "services（服务项目表）",
        ["id  INTEGER  PK", "name / category  TEXT", "price  REAL", "duration_min  INTEGER", "description  TEXT"],
    )
    entity_box(
        720, 480, 520, "appointments（预约表）",
        ["id  INTEGER  PK", "user_id  INTEGER", "vehicle_id  INTEGER", "store_id  INTEGER",
         "service_id  INTEGER", "date  TEXT", "start_time / end_time  TEXT", "status  TEXT",
         "remark  TEXT", "created_at  TEXT"],
    )

    line_color = "#2563EB"
    # users -> vehicles (1:N)
    draw_polyline(draw, [(250, 90 + users_h), (250, 750)], fill=line_color, width=4)
    draw_label(draw, (310, 566), "1 : N", size=21)
    # users -> appointments
    draw_polyline(draw, [(450, 240), (585, 240), (585, 640), (720, 640)], fill=line_color, width=4)
    draw_label(draw, (585, 514), "1 : N", size=21)
    # vehicles -> appointments
    draw_polyline(draw, [(450, 930), (720, 930)], fill=line_color, width=4)
    draw_label(draw, (585, 898), "1 : N", size=21)
    # stores -> appointments
    draw_polyline(draw, [(910, 60 + stores_h), (910, 480)], fill=line_color, width=4)
    draw_label(draw, (960, 428), "1 : N", size=21)
    # stores -> store_services
    draw_polyline(draw, [(1120, 230), (1280, 190)], fill=line_color, width=4)
    draw_label(draw, (1200, 176), "1 : N", size=20)
    # store_services -> services
    draw_polyline(draw, [(1470, 254), (1470, 390), (1700, 390), (1700, 520)], fill=line_color, width=4)
    draw_label(draw, (1586, 362), "N : M", size=21)
    # services -> appointments
    draw_polyline(draw, [(1540, 700), (1240, 700)], fill=line_color, width=4)
    draw_label(draw, (1390, 668), "1 : N", size=21)

    centered_text(
        draw,
        (1000, 1158),
        "说明：TimeSlot 由门店营业时间动态生成，不单独建表；预约关联的车辆、门店和服务由业务服务校验完整性。",
        pil_font(25),
        "#455A6B",
    )
    centered_text(
        draw,
        (1000, 1200),
        "users 1:N vehicles、users 1:N appointments；stores N:M services 通过 store_services 关联。",
        pil_font(23),
        "#7A8FA3",
    )
    image.save(path)


def make_states(path: Path):
    image = Image.new("RGB", (1800, 870), "white")
    draw = ImageDraw.Draw(image)
    line_color = "#527A99"

    def state_box(rect, title, sub, fill, outline, text_color=P_DARK):
        draw.rounded_rectangle(rect, radius=22, fill=fill, outline=outline, width=5)
        x1, y1, x2, y2 = rect
        cx = (x1 + x2) / 2
        centered_text(draw, (cx, (y1 + y2) / 2 - 22), title, pil_font(34, True), text_color)
        centered_text(draw, (cx, (y1 + y2) / 2 + 24), sub, pil_font(24), "#6B7C8D")

    draw.rounded_rectangle((55, 320, 240, 410), radius=45, fill="#E8EEF4", outline="#7FA6C9", width=4)
    centered_text(draw, (147, 365), "提交预约", pil_font(26, True), P_DARK)

    state_box((340, 290, 650, 440), "待确认", "pending", "#FFF4DB", "#D9A441")
    state_box((830, 290, 1140, 440), "已确认", "confirmed", "#E3EFFD", "#2D6FCB")
    state_box((1320, 290, 1650, 440), "已完成", "completed", "#E4F5EA", "#2E8B57")
    state_box((830, 600, 1140, 750), "已取消", "cancelled", "#FDECEC", "#C75B5B")

    # submit -> pending
    draw_polyline(draw, [(240, 365), (340, 365)], fill=line_color, width=5)
    # business transitions (dashed: merchant-side lifecycle)
    draw_polyline(draw, [(650, 365), (830, 365)], fill="#7A9BB8", width=5, dashed=True)
    draw_label(draw, (740, 330), "门店确认 *", size=20, color="#4C6B85")
    draw_polyline(draw, [(1140, 365), (1320, 365)], fill="#7A9BB8", width=5, dashed=True)
    draw_label(draw, (1230, 330), "服务完成 *", size=20, color="#4C6B85")
    # cancel transitions
    draw_polyline(draw, [(480, 440), (480, 675), (830, 675)], fill="#A85D5D", width=5)
    draw_label(draw, (655, 646), "用户取消", size=20, color="#8F4040")
    draw_polyline(draw, [(985, 440), (985, 600)], fill="#A85D5D", width=5)
    draw_label(draw, (1080, 520), "用户取消", size=20, color="#8F4040")
    # reschedule self-loops
    draw_polyline(draw, [(395, 290), (395, 226), (595, 226), (595, 290)], fill="#2563EB", width=4)
    draw_label(draw, (495, 198), "改期", size=21)
    draw_polyline(draw, [(885, 290), (885, 226), (1085, 226), (1085, 290)], fill="#2563EB", width=4)
    draw_label(draw, (985, 198), "改期", size=21)

    centered_text(draw, (1485, 476), "终态：不可取消、不可改期", pil_font(22), "#2E8B57")
    centered_text(draw, (985, 786), "终态：不可取消、不可改期", pil_font(22), "#A85D5D")
    centered_text(
        draw,
        (900, 822),
        "* 门店确认与服务完成为商家端业务流转；本期 MVP 不含商家端入口，演示数据预置四种状态。",
        pil_font(21),
        "#6B7C8D",
    )
    image.save(path)


def make_booking_flow(path: Path):
    image = Image.new("RGB", (1900, 1040), "white")
    draw = ImageDraw.Draw(image)
    line_color = "#2563EB"

    steps = [
        ("选择门店", ["4 家门店列表", "地址与营业时间", "未选提示“请选择门店”"]),
        ("选择服务", ["按所选门店过滤", "显示价格与预计工时", "未选提示“请选择服务项目”"]),
        ("选择车辆", ["仅当前用户车辆", "可前往新增车辆", "未选提示“请选择车辆”"]),
        ("选择时间", ["未来日期 + 120 分钟时段", "占用时段显示“已约满”", "未选提示日期或时段"]),
        ("确认提交", ["展示预约摘要", "备注选填且 ≤ 200 字", "调用 createAppointment"]),
    ]
    box_w, box_h, gap = 310, 262, 50
    start_x = 75
    top_y = 110
    centers = []
    for index, (title, lines) in enumerate(steps):
        x1 = start_x + index * (box_w + gap)
        x2 = x1 + box_w
        cx = (x1 + x2) / 2
        centers.append(cx)
        draw.rounded_rectangle((x1, top_y, x2, top_y + box_h), radius=18, fill=P_PALE_BLUE,
                               outline="#7FA6C9", width=3)
        draw.ellipse((x1 + 22, top_y + 20, x1 + 76, top_y + 74), fill=P_APP_BLUE if index < 4 else P_BLUE)
        centered_text(draw, (x1 + 49, top_y + 47), str(index + 1), pil_font(28, True), P_WHITE)
        centered_text(draw, (cx + 16, top_y + 48), title, pil_font(28, True), P_DARK)
        for row, line in enumerate(lines):
            color = "#7A4A4A" if row == 2 else "#344E68"
            centered_text(draw, (cx, top_y + 118 + row * 48), line, pil_font(21), color)
        if index < len(steps) - 1:
            draw_polyline(draw, [(x2 + 4, top_y + box_h / 2), (x2 + gap - 4, top_y + box_h / 2)],
                          fill=line_color, width=5)

    # Success result
    draw_polyline(draw, [(centers[4], top_y + box_h), (centers[4], 448), (1210, 448), (1210, 505)],
                  fill=line_color, width=5)
    draw_label(draw, (1340, 422), "校验通过", size=21)
    result_rect = (430, 505, 1420, 646)
    draw.rounded_rectangle(result_rect, radius=20, fill="#1F4E78", outline="#1F4E78")
    centered_text(draw, (925, 552), "创建预约成功：status = pending", pil_font(29, True), P_WHITE)
    centered_text(draw, (925, 604), "booking.reset( ) 清空草稿 → router.replace 跳转预约详情（?created=1）",
                  pil_font(22), "#D6E7F7")

    # Failure branch (service layer validation fails)
    draw_polyline(draw, [(centers[4] + 62, top_y + box_h), (centers[4] + 62, 760)],
                  fill="#C75B5B", width=5, dashed=True)
    draw_label(draw, (centers[4] + 62, 682), "校验失败", size=21, color="#A03E3E")
    failure_rect = (100, 760, 1800, 946)
    draw.rounded_rectangle(failure_rect, radius=20, fill="#FDF3F3", outline="#E0A5A5", width=3)
    centered_text(
        draw,
        (950, 806),
        "校验失败：停留在当前页，显示服务层错误信息（如“该时段已被预约，请选择其他时段”）",
        pil_font(26, True),
        "#8F3F3F",
    )
    centered_text(
        draw,
        (950, 858),
        "校验内容：车辆归属 · 门店与服务存在 · 门店提供服务 · 日期合法且不早于今天",
        pil_font(22),
        "#7A4A4A",
    )
    centered_text(
        draw,
        (950, 900),
        "时段属于门店营业时间 · 同门店同日期同开始时间无有效占用 · 备注不超过 200 字",
        pil_font(22),
        "#7A4A4A",
    )
    image.save(path)


DIAGRAM_BUILDERS = {
    "architecture": ("architecture.png", make_architecture),
    "modules": ("modules.png", make_modules),
    "er": ("er.png", make_er),
    "states": ("states.png", make_states),
    "booking_flow": ("booking_flow.png", make_booking_flow),
}


def generate_diagrams(out_dir: Path) -> dict[str, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {}
    for key, (filename, builder) in DIAGRAM_BUILDERS.items():
        target = out_dir / filename
        builder(target)
        paths[key] = target
    return paths


# ===========================================================================
# DOCX helpers
# ===========================================================================
def set_run_font(run, name="宋体", size=12, bold=None, color=None, underline=None,
                 ascii_name=None):
    run.font.name = ascii_name or name
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if underline is not None:
        run.font.underline = underline
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), ascii_name or name)
    rfonts.set(qn("w:hAnsi"), ascii_name or name)
    rfonts.set(qn("w:eastAsia"), name)


def style_paragraph(paragraph, *, align=None, first_line=None, left_indent=None,
                    hanging=None, line_spacing=1.5, space_before=0, space_after=0,
                    keep_with_next=False):
    pf = paragraph.paragraph_format
    if align is not None:
        paragraph.alignment = align
    if first_line is not None:
        pf.first_line_indent = Pt(first_line)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.keep_with_next = keep_with_next


INLINE_CODE_COLOR = "1F4E78"


def add_inline_runs(paragraph, text, *, size=12, bold=False, color=None,
                    font="宋体", code_size=None, code_color=INLINE_CODE_COLOR):
    """Add text to a paragraph, rendering `backtick` spans as inline code.

    Literal backticks are stripped; the enclosed identifiers are set in
    Consolas with a slightly smaller size so prose reads cleanly in Word.
    """
    parts = str(text).split("`")
    for index, part in enumerate(parts):
        if not part:
            continue
        run = paragraph.add_run(part)
        if index % 2 == 1:
            run_size = code_size if code_size is not None else size - 0.5
            set_run_font(
                run,
                "宋体",
                run_size,
                bold=bold,
                color=code_color if color is None else color,
                ascii_name="Consolas",
            )
        else:
            set_run_font(run, font, size, bold=bold, color=color)


def disable_grid_snap(paragraph):
    """Opt a spacer/micro paragraph out of the template's 15.6 pt line grid."""
    p_pr = paragraph._p.get_or_add_pPr()
    for old in p_pr.findall(qn("w:snapToGrid")):
        p_pr.remove(old)
    snap = OxmlElement("w:snapToGrid")
    snap.set(qn("w:val"), "0")
    p_pr.insert_element_before(
        snap,
        "w:spacing", "w:ind", "w:contextualSpacing", "w:mirrorIndents",
        "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
        "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle",
        "w:rPr", "w:sectPr", "w:pPrChange",
    )


def set_paragraph_mark_size(paragraph, size_pt):
    """Shrink the paragraph mark so empty spacer rows stay visually tiny."""
    pPr = paragraph._p.get_or_add_pPr()
    rPr = pPr.find(qn("w:rPr"))
    if rPr is None:
        rPr = OxmlElement("w:rPr")
        pPr.append(rPr)
    for tag in ("w:sz", "w:szCs"):
        node = rPr.find(qn(tag))
        if node is None:
            node = OxmlElement(tag)
            rPr.append(node)
        node.set(qn("w:val"), str(max(2, int(round(size_pt * 2)))))


def add_body_paragraph(cell, text):
    p = cell.add_paragraph()
    # Code-heavy sentences look cleaner with ragged-right alignment; pure
    # Chinese paragraphs remain justified for a traditional report look.
    alignment = (
        WD_ALIGN_PARAGRAPH.LEFT
        if str(text).count("`") >= 2
        else WD_ALIGN_PARAGRAPH.JUSTIFY
    )
    style_paragraph(
        p,
        align=alignment,
        first_line=24,
        line_spacing=1.5,
        space_before=0,
        space_after=2,
    )
    add_inline_runs(p, text, size=12)
    return p


def add_bullet_paragraph(cell, text):
    p = cell.add_paragraph()
    alignment = (
        WD_ALIGN_PARAGRAPH.LEFT
        if str(text).count("`") >= 2
        else WD_ALIGN_PARAGRAPH.JUSTIFY
    )
    style_paragraph(
        p,
        align=alignment,
        left_indent=0.85,
        hanging=0.42,
        line_spacing=1.4,
        space_before=0,
        space_after=1,
    )
    bullet_run = p.add_run("• ")
    set_run_font(bullet_run, "宋体", 12)
    add_inline_runs(p, text, size=12)
    return p


def add_subheading(cell, text, level):
    p = cell.add_paragraph()
    style_paragraph(
        p,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        first_line=24,
        line_spacing=1.5,
        space_before=8 if level == 2 else 4,
        space_after=2,
        keep_with_next=True,
    )
    run = p.add_run(text)
    set_run_font(run, "黑体", 12, bold=(level == 2), color="000000")
    return p


def clear_cell(cell):
    tc = cell._tc
    for child in list(tc):
        if child.tag != qn("w:tcPr"):
            tc.remove(child)


def shade_cell(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    for old in tcpr.findall(qn("w:shd")):
        tcpr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def set_cell_margins(table, top=30, left=70, bottom=30, right=70):
    tbl_pr = table._tbl.tblPr
    existing = tbl_pr.find(qn("w:tblCellMar"))
    if existing is not None:
        tbl_pr.remove(existing)
    margins = OxmlElement("w:tblCellMar")
    for side, value in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        margins.append(node)
    tbl_pr.append(margins)


def set_table_borders(table, color="8FA9C4", size=4, inside=True):
    tbl_pr = table._tbl.tblPr
    existing = tbl_pr.find(qn("w:tblBorders"))
    if existing is not None:
        tbl_pr.remove(existing)
    borders = OxmlElement("w:tblBorders")
    edges = ["top", "left", "bottom", "right"]
    if inside:
        edges += ["insideH", "insideV"]
    for edge in edges:
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), str(size))
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), color)
        borders.append(node)
    tbl_pr.append(borders)


def remove_table_borders(table):
    tbl_pr = table._tbl.tblPr
    existing = tbl_pr.find(qn("w:tblBorders"))
    if existing is not None:
        tbl_pr.remove(existing)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:val"), "nil")
        borders.append(node)
    tbl_pr.append(borders)


def configure_table_width(table, widths_cm):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_pr = table._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout"):
        existing = tbl_pr.find(qn(tag))
        if existing is not None:
            tbl_pr.remove(existing)
    total_twips = int(sum(Cm(width).twips for width in widths_cm))
    tbl_w = OxmlElement("w:tblW")
    tbl_w.set(qn("w:w"), str(total_twips))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_pr.append(tbl_w)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl_pr.append(layout)
    grid_cols = table._tbl.tblGrid.gridCol_lst
    for grid_col, width in zip(grid_cols, widths_cm):
        grid_col.set(qn("w:w"), str(int(Cm(width).twips)))
    for row in table.rows:
        tr_pr = row._tr.get_or_add_trPr()
        if tr_pr.find(qn("w:cantSplit")) is None:
            cant_split = OxmlElement("w:cantSplit")
            tr_pr.append(cant_split)
        for index, cell in enumerate(row.cells):
            cell.width = Cm(widths_cm[index])


def mark_header_row(table):
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:tblHeader")) is None:
        header = OxmlElement("w:tblHeader")
        header.set(qn("w:val"), "true")
        tr_pr.append(header)


def add_nested_table(cell, rows, cols):
    table = cell.add_table(rows=rows, cols=cols)
    trailing = cell.paragraphs[-1]
    trailing._p.getparent().remove(trailing._p)
    return table


def write_cell_text(cell, text, *, bold=False, color=None, size=9, align=None):
    paragraph = cell.paragraphs[0]
    for run in list(paragraph.runs):
        run._r.getparent().remove(run._r)
    if align is None:
        stripped = str(text).strip()
        align = (
            WD_ALIGN_PARAGRAPH.CENTER
            if len(stripped) <= 8 and "，" not in stripped and "；" not in stripped
            else WD_ALIGN_PARAGRAPH.LEFT
        )
    style_paragraph(
        paragraph,
        align=align,
        line_spacing=1.08,
        space_before=1,
        space_after=1,
    )
    add_inline_runs(paragraph, text, size=size, bold=bold, color=color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_spacer(cell, size=2, after=0):
    p = cell.add_paragraph()
    style_paragraph(p, line_spacing=Pt(1.5), space_before=0, space_after=after)
    disable_grid_snap(p)
    set_paragraph_mark_size(p, size)
    run = p.add_run("\u200b")
    set_run_font(run, "宋体", size)
    return p


def add_table_block(cell, number, caption, headers, rows, widths, font_size=9):
    cap = cell.add_paragraph()
    style_paragraph(
        cap,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.15,
        space_before=6,
        space_after=3,
        keep_with_next=True,
    )
    run = cap.add_run(f"表 {number} {caption}")
    set_run_font(run, "宋体", 10, bold=True, color="000000")

    table = add_nested_table(cell, 1 + len(rows), len(headers))
    configure_table_width(table, widths)
    set_table_borders(table)
    set_cell_margins(table)
    mark_header_row(table)

    for col, header in enumerate(headers):
        header_cell = table.rows[0].cells[col]
        shade_cell(header_cell, BLUE)
        write_cell_text(
            header_cell,
            header,
            bold=True,
            color=WHITE,
            size=font_size,
            align=WD_ALIGN_PARAGRAPH.CENTER,
        )
    for row_index, values in enumerate(rows, start=1):
        for col, value in enumerate(values):
            body_cell = table.rows[row_index].cells[col]
            if row_index % 2 == 0:
                shade_cell(body_cell, PALE_BLUE)
            write_cell_text(body_cell, value, size=font_size)
    return table


def add_figure_block(cell, diagrams, key, number, caption, width_cm):
    p = cell.add_paragraph()
    style_paragraph(
        p,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.0,
        space_before=4,
        space_after=2,
        keep_with_next=True,
    )
    run = p.add_run()
    run.add_picture(str(diagrams[key]), width=Cm(width_cm))
    cap = cell.add_paragraph()
    style_paragraph(
        cap,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.1,
        space_before=1,
        space_after=4,
    )
    run = cap.add_run(f"图 {number} {caption}")
    set_run_font(run, "宋体", 9, color=GRAY)


def add_code_block(cell, number, caption, code_text):
    cap = cell.add_paragraph()
    style_paragraph(
        cap,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        line_spacing=1.15,
        space_before=5,
        space_after=2,
        keep_with_next=True,
    )
    run = cap.add_run(f"代码 {number} {caption}")
    set_run_font(run, "宋体", 9.5, bold=True, color="233B53")

    table = add_nested_table(cell, 1, 1)
    configure_table_width(table, [16.5])
    set_table_borders(table, color="C9D6E3", size=4, inside=False)
    set_cell_margins(table, top=70, left=110, bottom=70, right=110)
    block_cell = table.rows[0].cells[0]
    shade_cell(block_cell, "F5F8FB")
    lines = code_text.splitlines()
    first = True
    for line in lines:
        if first:
            p = block_cell.paragraphs[0]
            first = False
        else:
            p = block_cell.add_paragraph()
        # Exact 10.8 pt leading (about 1.27x the 8.5 pt font) avoids the very
        # airy fallback line height of the CJK font while keeping code legible.
        style_paragraph(p, line_spacing=Pt(10.8), space_before=0, space_after=0)
        run = p.add_run(line if line else " ")
        set_run_font(run, "宋体", 8.5, color="1F2937", ascii_name="Consolas")
    return table


def add_screens_block(cell, shots_dir, number, caption, items, image_width_cm):
    cols = 3 if len(items) >= 3 else 2
    row_pairs = math.ceil(len(items) / cols)
    table = add_nested_table(cell, row_pairs * 2, cols)
    col_width = 5.4 if cols == 3 else 8.0
    configure_table_width(table, [col_width] * cols)
    remove_table_borders(table)
    set_cell_margins(table, top=15, left=15, bottom=15, right=15)

    for index, (filename, subcaption) in enumerate(items):
        block_row = index // cols
        col = index % cols
        image_cell = table.rows[block_row * 2].cells[col]
        caption_cell = table.rows[block_row * 2 + 1].cells[col]

        image_paragraph = image_cell.paragraphs[0]
        style_paragraph(
            image_paragraph,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            line_spacing=1.0,
            space_before=2,
            space_after=0,
            keep_with_next=True,
        )
        run = image_paragraph.add_run()
        shot_path = shots_dir / filename
        if not shot_path.exists():
            raise FileNotFoundError(f"Missing application screenshot: {shot_path}")
        run.add_picture(str(shot_path), width=Cm(image_width_cm))
        image_cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.BOTTOM

        caption_paragraph = caption_cell.paragraphs[0]
        style_paragraph(
            caption_paragraph,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            line_spacing=1.05,
            space_before=1,
            space_after=3,
        )
        caption_run = caption_paragraph.add_run(subcaption)
        set_run_font(caption_run, "宋体", 9, color="404040")

    cap = cell.add_paragraph()
    style_paragraph(
        cap,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.1,
        space_before=1,
        space_after=4,
    )
    run = cap.add_run(f"图 {number} {caption}")
    set_run_font(run, "宋体", 9, color=GRAY)


def add_references(cell, entries):
    for entry in entries:
        p = cell.add_paragraph()
        style_paragraph(
            p,
            align=WD_ALIGN_PARAGRAPH.JUSTIFY,
            left_indent=0.85,
            hanging=0.85,
            line_spacing=1.25,
            space_before=0,
            space_after=2,
        )
        run = p.add_run(entry)
        set_run_font(run, "宋体", 10.5)


def add_micro_paragraph(cell):
    p = cell.add_paragraph()
    style_paragraph(p, line_spacing=Pt(1.5), space_before=0, space_after=0)
    disable_grid_snap(p)
    set_paragraph_mark_size(p, 1.5)
    run = p.add_run("\u200b")
    set_run_font(run, "宋体", 1.5)
    return p


def ensure_trailing_paragraph(cell):
    last = cell._tc[-1]
    if last.tag != qn("w:p"):
        add_micro_paragraph(cell)


def ensure_leading_paragraph(cell):
    """Keep a tiny paragraph before the first nested table in a cell.

    Word refuses to flow a table row onto the same page as its preceding
    heading row when the content cell begins directly with a nested table,
    pushing the whole content row to the next page. A 1.5 pt paragraph keeps
    the row flowing directly below the heading while remaining invisible.
    """
    tc = cell._tc
    children = [child for child in tc if child.tag != qn("w:tcPr")]
    if not children or children[0].tag != qn("w:p"):
        p = add_micro_paragraph(cell)
        tc.remove(p._p)
        tc.insert(1, p._p)


CONTENT_WIDTH_CM = 17.4


def add_keep_together_wrapper(cell):
    """Create a borderless single-row table that cannot split across pages.

    Word ignores keep-with-next/cantSplit of a nested table when the enclosing
    section row spans pages. Wrapping a caption, table, figure or heading block
    in a one-row borderless table with ``cantSplit`` forces the whole block to
    move to the next page instead of being broken mid-table or orphaning a
    caption. The visual layout is unchanged because borders and margins are 0.
    """
    wrapper = add_nested_table(cell, 1, 1)
    configure_table_width(wrapper, [CONTENT_WIDTH_CM])
    remove_table_borders(wrapper)
    set_cell_margins(wrapper, 0, 0, 0, 0)
    inner = wrapper.cell(0, 0)
    clear_cell(inner)
    return inner


def render_block_content(cell, section_number, block, counters, diagrams, shots_dir):
    kind = block[0]
    if kind == "h2":
        add_subheading(cell, block[1], 2)
    elif kind == "h3":
        add_subheading(cell, block[1], 3)
    elif kind == "p":
        add_body_paragraph(cell, block[1])
    elif kind == "bullet":
        add_bullet_paragraph(cell, block[1])
    elif kind == "table":
        _, caption, headers, rows, widths, font_size = block
        counters["table"] += 1
        add_table_block(
            cell, f"{section_number}-{counters['table']}", caption, headers, rows,
            widths, font_size,
        )
    elif kind == "figure":
        _, key, caption, width_cm = block
        counters["figure"] += 1
        add_figure_block(
            cell, diagrams, key, f"{section_number}-{counters['figure']}", caption, width_cm
        )
    elif kind == "code":
        _, caption, code_text = block
        counters["code"] += 1
        add_code_block(cell, f"{section_number}-{counters['code']}", caption, code_text)
    elif kind == "screens":
        _, caption, items, image_width_cm = block
        counters["figure"] += 1
        add_screens_block(
            cell, shots_dir, f"{section_number}-{counters['figure']}", caption, items,
            image_width_cm,
        )
    else:
        raise ValueError(f"Unknown block type: {kind}")


def render_blocks(cell, section_number, blocks, diagrams, shots_dir):
    counters = {"table": 0, "figure": 0, "code": 0}

    def render_wrapped(group):
        inner = add_keep_together_wrapper(cell)
        for item in group:
            render_block_content(inner, section_number, item, counters, diagrams, shots_dir)
        ensure_trailing_paragraph(inner)
        add_spacer(cell, 1.5, 0)


    pending_headings = []
    for block in blocks:
        kind = block[0]
        if kind in ("h2", "h3"):
            pending_headings.append(block)
            continue
        if pending_headings:
            group = pending_headings + [block]
            pending_headings = []
            render_wrapped(group)
        elif kind in ("table", "figure", "code", "screens"):
            render_wrapped([block])
        else:
            render_block_content(cell, section_number, block, counters, diagrams, shots_dir)
    if pending_headings:
        render_wrapped(pending_headings)
    ensure_trailing_paragraph(cell)


# ===========================================================================
# Cover, template filling and document assembly
# ===========================================================================
def reset_paragraph_runs(paragraph):
    for run in list(paragraph.runs):
        run._r.getparent().remove(run._r)


def add_cover_line(paragraph, label, value, value_font="楷体_GB2312"):
    reset_paragraph_runs(paragraph)
    label_run = paragraph.add_run(label)
    set_run_font(label_run, "宋体", 16, bold=True, color="000000")
    value_run = paragraph.add_run(value)
    set_run_font(value_run, value_font, 16, bold=False, color="000000", underline=True)


def fill_cover(document: Document):
    cover = data.COVER
    paragraphs = document.paragraphs

    add_cover_line(paragraphs[5], "设计名称：", f"  {cover['title']}  ")
    name_value = "\u3000" * 4 if not cover["name"] else f"  {cover['name']}  "
    student_value = "\u3000" * 5 if not cover["student_no"] else f"  {cover['student_no']}  "
    p6 = paragraphs[6]
    reset_paragraph_runs(p6)
    label = p6.add_run("姓    名：")
    set_run_font(label, "宋体", 16, bold=True, color="000000")
    value = p6.add_run(name_value)
    set_run_font(value, "楷体_GB2312", 16, underline=True, color="000000")
    spacer = p6.add_run("    ")
    set_run_font(spacer, "宋体", 16, bold=True, color="000000")
    label2 = p6.add_run("学    号：")
    set_run_font(label2, "宋体", 16, bold=True, color="000000")
    value2 = p6.add_run(student_value)
    set_run_font(value2, "楷体_GB2312", 16, underline=True, color="000000")

    major_value = "\u3000" * 9 if not cover["major_class"] else f"    {cover['major_class']}    "
    add_cover_line(paragraphs[7], "专业班级：", major_value)
    add_cover_line(paragraphs[8], "系 （院）：", f"\u3000\u3000{cover['college']}\u3000\u3000")
    add_cover_line(paragraphs[9], "设计时间：", f"\u3000{cover['period']}\u3000\u3000")
    add_cover_line(paragraphs[10], "设计地点：", f"\u3000\u3000\u3000\u3000\u3000{cover['place']}\u3000\u3000\u3000\u3000\u3000")

    # Signature date on the cover's teacher-comment table
    comment_cell = document.tables[0].cell(0, 0)
    date_paragraph = comment_cell.paragraphs[11]
    reset_paragraph_runs(date_paragraph)
    date_run = date_paragraph.add_run(" " * 31 + cover["signature_date"])
    set_run_font(date_run, "宋体", 12, bold=False, color="000000")


def build_report(output_path: Path = OUTPUT) -> Path:
    if not TEMPLATE.exists():
        raise FileNotFoundError(f"Report template not found: {TEMPLATE}")
    if not FONT_REGULAR.exists() or not FONT_BOLD.exists():
        raise FileNotFoundError("Microsoft YaHei font files are required to draw the report diagrams")

    diagrams = generate_diagrams(BUILD_DIR)
    document = Document(TEMPLATE)
    fill_cover(document)

    body_table = document.tables[1]
    for row_index, section_number in ((1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6)):
        # The blank template reserves writing space via minimum row heights;
        # once filled, those heights would inject large gaps at section starts.
        tr_pr = body_table.rows[row_index]._tr.trPr
        if tr_pr is not None:
            height = tr_pr.find(qn("w:trHeight"))
            if height is not None:
                tr_pr.remove(height)
        cell = body_table.cell(row_index, 0)
        clear_cell(cell)
        ensure_leading_paragraph(cell)
        if section_number == 6:
            add_references(cell, data.REFERENCES)
            ensure_trailing_paragraph(cell)
        else:
            render_blocks(cell, section_number, data.SECTION_BLOCKS[row_index], diagrams, SHOTS)

    # The long design and results chapters start on fresh pages. Sections 2,
    # 5 and references flow after the preceding short section, table or
    # conclusion so the report does not carry near-empty pages before them.
    for heading_row in (4, 6):
        heading_paragraph = body_table.cell(heading_row, 0).paragraphs[0]
        heading_paragraph.paragraph_format.page_break_before = True

    props = document.core_properties
    props.title = data.COVER["title"] + " 课程设计报告"
    props.subject = "移动应用开发课程设计"
    props.author = "课程设计"
    props.keywords = "汽车保养预约;Android;Tauri;Vue 3;SQLite;课程设计"
    props.comments = "Generated from the course-design template with scripts/generate_course_report.py"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)
    return output_path


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    output = build_report()
    print(f"Generated report: {output}")
    print(f"Size: {output.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
