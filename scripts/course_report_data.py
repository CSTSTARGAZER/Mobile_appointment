"""Content blocks for the Mobile Application Development course-design report.

All facts in this module are grounded in the repository source code, build output,
and the project design documents under docs/.
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# Cover information
# ---------------------------------------------------------------------------
COVER = {
    "title": "基于 Android 的移动端汽车保养预约 APP",
    "name": "",
    "student_no": "",
    "major_class": "",
    "college": "计算机工程学院",
    "period": "2026.12.14——2026.12.25",
    "place": "103 机房",
    "signature_date": "2026年12月25日",
}

REPORT_FILENAME = "汽车保养预约APP课程设计报告.docx"

REFERENCES = [
    "[1] 项目组. 汽车保养预约 APP 产品设计文档（MVP）[EB/OL]. 2026.",
    "[2] 项目组. 汽车保养预约 APP 技术方案（MVP）[EB/OL]. 2026.",
    "[3] 项目组. 汽车保养预约 APP 概要设计[Z]. 2026.",
    "[4] 项目组. 汽车保养预约 APP 详细设计[Z]. 2026.",
    "[5] 江苏海洋大学计算机工程学院. 移动应用开发课程设计报告模板[Z]. 2025.",
    "[6] Vue.js. Vue.js 3 Documentation[EB/OL]. https://vuejs.org/guide/introduction.html, "
    "2026-12-25.",
    "[7] Pinia. Pinia Documentation[EB/OL]. https://pinia.vuejs.org/, 2026-12-25.",
    "[8] Tauri Contributors. Tauri 2 Documentation[EB/OL]. https://v2.tauri.app/, 2026-12-25.",
    "[9] SQLite. SQLite Documentation[EB/OL]. https://www.sqlite.org/docs.html, 2026-12-25.",
    "[10] Tailwind Labs. Tailwind CSS v4 Documentation[EB/OL]. https://tailwindcss.com/docs, "
    "2026-12-25.",
    "[11] Microsoft. TypeScript Documentation[EB/OL]. "
    "https://www.typescriptlang.org/docs/, 2026-12-25.",
    "[12] Vitest. Vitest Guide[EB/OL]. https://vitest.dev/guide/, 2026-12-25.",
    "[13] Android Developers. Android Build Overview[EB/OL]. "
    "https://developer.android.com/build, 2026-12-25.",
]


# ---------------------------------------------------------------------------
# Block helpers (plain tuples keep the content readable and renderer-agnostic)
#   ("h2", text) / ("h3", text) / ("p", text) / ("bullet", text)
#   ("table", caption, headers, rows, widths, font_size)
#   ("figure", diagram_key, caption, width_cm)
#   ("code", caption, code_text)
#   ("screens", caption, [(screenshot_file, subcaption), ...], image_width_cm)
# ---------------------------------------------------------------------------


SECTION_1 = [
    (
        "p",
        "《移动应用开发课程设计》是计算机科学与技术相关专业实践性环节之一，是学习完《移动应用开发》"
        "课程后进行的一次全面的综合练习。本次课程设计以“基于 Android 的移动端汽车保养预约 APP”为题，"
        "按照移动应用的实际开发过程完成需求分析、方案设计、编码实现、测试验证、Android 打包与文档撰写，"
        "目的在于加深对移动应用开发基本知识的理解，掌握在 Android 平台上构建完整应用的基本方法，"
        "提高运用所学知识分析和解决实际问题的能力。",
    ),
    (
        "p",
        "本项目采用 Tauri 2 + Vue 3 + TypeScript + TailwindCSS 4 的跨平台技术路线，将 Web 前端通过 "
        "Tauri 封装为可安装的 Android 应用，并在 Android 端使用 SQLite 完成本地离线持久化，"
        "在浏览器开发和自动化测试环境使用 Mock 适配器兜底。通过本次设计，重点达到以下目标："
        "（1）掌握移动应用需求分析与 MVP 范围控制的方法；（2）掌握组件化页面、路由守卫与状态管理的设计；"
        "（3）掌握 SQLite 数据建模、Repository 分层以及多环境适配的实现；（4）掌握预约状态流转、"
        "时段冲突校验等核心业务规则的实现；（5）掌握 Vitest 单元测试与页面测试、TypeScript 类型检查、"
        "Vite 构建和 Tauri Android APK 打包流程，提升工程实践能力与规范撰写技术文档的能力。",
    ),
]


SECTION_2 = [
    ("h2", "2.1 任务"),
    ("h3", "2.1.1 可选任务说明"),
    (
        "p",
        "学生单独完成一个项目，在教师提供的课程设计题目中任意选择一题，独立完成，题目选定后不可更换。"
        "学生也可自选项目任务课题，须经指导老师同意。可供选择的题目范围具体见课程设计的计划书，"
        "具体要求和解释见任务书。",
    ),
    ("h3", "2.1.2 选择的任务"),
    (
        "p",
        "选择的具体移动应用开发项目任务为：基于 Android 的移动端汽车保养预约 APP。"
        "项目面向有日常保养需求的车主，围绕“选门店 → 选服务 → 选车辆 → 选时段 → 确认提交 → "
        "查看/取消/改期预约”的完整业务闭环展开，属于用户端 MVP（最小可行产品）。",
    ),
    (
        "p",
        "本期任务具体包括：用户注册、登录、退出登录与登录态恢复；首页服务分类与推荐门店展示；"
        "4 家门店与 9 项保养服务项目的浏览和门店—服务关联查询；车辆信息的新增、编辑、删除与归属校验；"
        "五步式预约流程及同一门店同一时段冲突校验；预约列表按状态筛选、预约详情查看、取消预约与改期；"
        "个人中心与退出登录；基于 SQLite 的本地数据持久化与浏览器 Mock 兜底；针对关键业务与页面编写自动化测试；"
        "构建并生成可安装的 Android 调试 APK；撰写课程设计报告及配套设计文档。",
    ),
    ("h2", "2.2 要求"),
    ("h3", "2.2.1 设计要求"),
    (
        "p",
        "（1）分析课程设计题目的要求，明确目标用户、核心业务流程、功能范围与本期不包含的内容，"
        "形成产品设计文档；（2）完成技术选型与系统总体设计，编写概要设计和详细设计说明，"
        "明确页面、类、数据表、接口与关键业务规则；（3）编写程序代码并调试运行，"
        "保证注册登录、车辆管理、门店与服务浏览、预约提交、取消与改期等功能形成闭环；"
        "（4）为服务层业务规则和关键页面编写自动化测试，确保测试与构建验证通过；"
        "（5）完成 Android 打包并提交可运行安装包；（6）按模板撰写课程设计报告，"
        "报告内容包括课程设计目的、课程设计任务与要求、课程设计说明书、课程设计成果、"
        "课程设计心得与体会以及参考文献六个部分。",
    ),
    ("h3", "2.2.2 功能与技术要求"),
    (
        "p",
        "① 功能要求：支持手机号和密码注册登录，未登录访问业务页面自动跳转登录页；"
        "支持多门店和多服务项目浏览，门店详情仅展示该门店可提供的服务；支持当前用户车辆的新增、编辑、删除；"
        "预约按“门店、服务、车辆、时间、确认”五步完成，已占用的时段需置灰禁用并给出提示；"
        "预约列表支持按状态筛选，待确认和已确认的预约可取消、可改期，已完成和已取消的预约不可再修改。"
        "② 数据要求：Android/Tauri 环境使用 SQLite 本地数据库 `car_appointment.db`，"
        "包含 users、vehicles、stores、services、store_services、appointments 六张表；"
        "浏览器预览和测试使用 Mock 适配器，业务代码不因环境变化而重复编写。"
        "③ 非功能要求：以常见手机屏幕为基准进行移动端布局适配，界面简洁、交互反馈明确；"
        "数据本地保存、离线可用；密码不以明文保存；关键业务规则均有自动化测试覆盖。"
        "④ 交付要求：生成 Android 调试 APK，提交课程设计报告电子版及完整项目源码。",
    ),
    ("h3", "2.2.3 提交要求"),
    (
        "p",
        "（1）每位同学需独立提交书面设计报告书（每人一份），要求编排格式统一、规范、内容充实；"
        "同时提交设计报告电子版。（2）提交日期：2026 年 12 月 25 日之前。"
        "（3）提交方式：文档统一命名为：班级-学号-姓名_移动应用开发_课程设计报告。",
    ),
]


SECTION_3 = [
    ("h2", "3.1 需求分析"),
    ("h3", "3.1.1 项目背景与目标用户"),
    (
        "p",
        "随着城市私家车保有量持续增长，汽车定期保养已成为车主的刚性需求。传统保养预约通常依赖电话咨询或"
        "到店排队，车主难以快速了解附近门店的营业时间、可提供的服务项目、价格与预计工时，"
        "也无法直观判断某个时段是否仍有空位，容易出现信息不对称、沟通成本高和等待时间长等问题。"
        "本项目面向有日常保养需求的车主，提供一款轻量的移动端预约工具，帮助用户在手机上完成"
        "“选门店 → 选服务 → 选车辆 → 选时段 → 提交预约 → 查看/取消/改期”的闭环。",
    ),
    (
        "p",
        "根据产品设计文档，本期定位为课程设计 MVP，只实现用户端功能，不引入后端服务。"
        "Android / Tauri 环境使用 SQLite 在本机保存数据，浏览器预览与测试环境使用 Mock 适配器，"
        "同一套业务服务与页面代码在两种环境中运行。在线支付、退款、优惠券、会员积分、商家管理端、"
        "技师排班、工位管理、评价晒图、消息推送、实时聊天、地图定位与导航、第三方登录和实名认证"
        "均不在本期范围内，留待后续迭代。",
    ),
    ("h3", "3.1.2 功能需求分析"),
    (
        "p",
        "结合产品设计文档中的功能模块划分与实际页面实现，系统功能划分为认证与会话、首页与导航、门店浏览、"
        "服务项目、车辆管理、预约流程、预约管理和个人中心八个部分，各模块的需求说明及对应实现见表 3-1。",
    ),
    (
        "table",
        "功能模块与需求说明",
        ["功能模块", "需求说明", "主要页面与实现"],
        [
            [
                "认证与会话",
                "手机号 + 密码注册、登录、退出登录；手机号格式与唯一性校验、密码长度校验；"
                "登录态保持与启动时恢复；未登录访问受保护页面跳转登录页",
                "LoginPage、RegisterPage、auth 服务与 AuthStore",
            ],
            [
                "首页与导航",
                "展示问候语、快捷预约与车辆入口、服务分类入口和推荐门店；底部 Tab 切换首页、预约、我的",
                "HomePage、TabLayout、TabBar",
            ],
            [
                "门店浏览",
                "门店列表展示 4 家门店的名称、地址、营业时间与简介；门店详情展示门店信息及该门店可提供的服务",
                "StoreListPage、StoreDetailPage、StoreRepository",
            ],
            [
                "服务项目",
                "服务列表展示 9 项服务的名称、分类、价格与预计工时，支持按门店筛选；服务详情展示服务说明",
                "ServiceListPage、ServiceDetailPage、ServiceRepository",
            ],
            [
                "车辆管理",
                "展示当前用户车辆列表；支持新增、编辑、删除车辆，校验品牌、车型、车牌号与里程，"
                "并限制只能操作本人车辆",
                "VehicleListPage、VehicleEditPage、VehicleService",
            ],
            [
                "预约流程",
                "按“门店 → 服务 → 车辆 → 时间 → 确认”五步完成预约；服务随门店联动过滤；"
                "日期时段按营业时间生成，占用时段标记“已约满”并禁用；确认页展示摘要与备注",
                "BookingPage、BookingStore、AppointmentService、SlotService",
            ],
            [
                "预约管理",
                "预约列表按全部/待确认/已确认/已完成/已取消筛选；详情展示门店、服务、车辆、时间、状态、备注；"
                "待确认/已确认可取消或改期，改期重新选择日期时段并校验冲突",
                "AppointmentListPage、AppointmentDetailPage、AppointmentService",
            ],
            [
                "个人中心",
                "展示用户昵称、手机号与功能入口（我的车辆、我的预约、服务项目、门店列表）、关于信息及退出登录",
                "ProfilePage、AuthStore",
            ],
        ],
        [2.6, 9.2, 4.7],
        9,
    ),
    (
        "p",
        "核心业务流程为：新用户注册并登录后，可在“我的”中添加车辆信息；随后从首页或门店列表选择门店，"
        "选择该门店提供的保养服务，选择车辆、预约日期与时段，确认并提交预约，系统生成“待确认”预约记录；"
        "用户可在“我的预约”中按状态筛选、查看详情，并在允许的状态下取消预约或改期。",
    ),
    ("h3", "3.1.3 非功能需求"),
    (
        "table",
        "非功能需求与实现说明",
        ["需求类别", "需求描述", "实现说明"],
        [
            [
                "移动端适配",
                "适配常见手机屏幕，底部导航和主要操作按钮便于触控",
                "页面以 max-w-md 移动画布布局，依据 390×844 视口实测截图；固定底部操作栏与 TabBar",
            ],
            [
                "性能与体积",
                "页面切换流畅，构建产物精简",
                "Vite 8 构建，路由页面按需加载；主 JS 产物 124.37 kB（gzip 47.28 kB），最大页面块 10.77 kB",
            ],
            [
                "安全与隐私",
                "数据本地保存，不依赖网络传输，密码不以明文存储",
                "SQLite 本地数据库与浏览器 localStorage；密码保存 SHA-256 摘要；Android 仅声明 INTERNET 权限",
            ],
            [
                "可靠性与一致性",
                "非法输入有明确提示，预约状态与时段冲突规则统一生效",
                "业务规则集中在服务层，页面与服务共用同一校验；9 个测试文件、32 项自动化测试覆盖",
            ],
            [
                "易用性",
                "流程进度可见，满额时段明确不可选，操作结果有反馈",
                "五步进度指示、禁用态与“已约满”提示、状态徽标、确认弹窗、空状态与错误提示",
            ],
            [
                "兼容与部署",
                "支持 Android 端安装运行，同时便于浏览器开发和测试",
                "minSdk 24（Android 7.0），targetSdk/compileSdk 36；RepositoryFactory 自动选择 SQLite 或 Mock",
            ],
        ],
        [2.5, 5.7, 8.3],
        9,
    ),
    ("h2", "3.2 开发与运行环境"),
    ("h3", "3.2.1 硬件环境"),
    (
        "p",
        "开发硬件为一台安装 Windows 操作系统的 64 位计算机，用于前端开发、Rust/Tauri 编译、"
        "Android 调试包构建以及设计文档与报告生成；运行与验证环境为 Android 7.0 及以上版本的"
        "真机或模拟器，用于安装调试 APK 并验证移动端界面与交互。",
    ),
    ("h3", "3.2.2 软件与工具环境"),
    (
        "table",
        "开发工具与运行环境",
        ["类别", "工具或版本", "主要用途"],
        [
            ["操作系统", "Windows（64 位）", "前端开发、Tauri 构建、文档与图表生成"],
            ["移动容器", "Tauri 2（tauri-cli 2.13.1，Rust 1.100.1）", "将前端资源封装为 Android 应用并接入插件"],
            ["前端框架", "Vue 3.5 + TypeScript 6 + Vite 8（构建实测 8.4.6）", "组件化界面、类型检查与前端打包"],
            ["UI 样式", "Tailwind CSS 4.3", "移动端页面样式与响应式布局"],
            ["路由与状态", "Vue Router 5.7（Hash 模式）+ Pinia 4.1", "页面路由、登录守卫、登录态与预约草稿"],
            ["本地数据库", "SQLite（@tauri-apps/plugin-sql 2.7）", "Android 端本地离线持久化"],
            ["测试工具", "Vitest 5.1 + @vue/test-utils 2.6 + happy-dom", "服务层单元测试与 Vue 页面交互测试"],
            ["Android 构建", "Android SDK 36、Gradle Wrapper、JDK 23.0.2", "编译 Android 调试 APK，Java 编译目标 1.8"],
            ["运行与包管理", "Node.js 24.12.0、pnpm 10.11.0", "依赖管理、开发预览、测试与构建"],
            ["版本与文档", "Git、Word、python-docx、Pillow", "版本管理、报告排版与图表绘制"],
        ],
        [2.5, 7.2, 6.8],
        9,
    ),
    ("h2", "3.3 系统设计"),
    ("h3", "3.3.1 总体架构设计"),
    (
        "p",
        "系统按照分层架构思想设计，自上而下分为表现层、状态层、业务服务层、数据访问层和数据持久层。"
        "页面只负责展示和交互，不直接拼接 SQL；状态层保存当前用户和预约流程草稿；业务服务层承载"
        "认证、车辆、预约与时段等核心规则；数据访问层通过统一的 Repository 接口屏蔽底层存储差异；"
        "持久层根据运行环境选择 SQLite 或 Mock 实现。整体架构如图 3-1 所示。",
    ),
    ("figure", "architecture", "系统总体架构", 16.8),
    (
        "p",
        "各层职责与工程结构对应如下：表现层位于 `src/pages`、`src/layouts` 和 `src/components`，"
        "包含 13 个页面、TabLayout 以及 AppHeader、TabBar、StatusBadge、EmptyState、ConfirmDialog 等共享组件；"
        "状态层位于 `src/stores`，由 AuthStore 管理登录用户与登录初始化状态，由 BookingStore 保存跨步骤的"
        "预约草稿；业务服务层位于 `src/services`，实际工程包含 auth、vehicles、appointments、slots 四个模块，"
        "门店与服务目录属于纯查询场景，由页面直接通过 Repository 读取，避免过度封装；数据访问层位于 "
        "`src/repositories`，定义用户、车辆、门店、服务、预约和会话接口，并由 `sqlite` 与 `mock` 两个适配器实现；"
        "基础设施位于 `src/db`、`src/types` 与 `src/utils`，提供建表语句、种子数据、类型定义、日期与摘要工具。",
    ),
    (
        "p",
        "Tauri 运行时在 Android WebView 中加载构建后的前端资源，并通过 `@tauri-apps/plugin-sql` 访问本机 "
        "SQLite 数据库；RepositoryFactory 在应用启动时检测 `__TAURI_INTERNALS__`，若处于 Tauri 环境则优先创建 "
        "SQLite 适配器，初始化失败时输出警告并回退到基于 localStorage 的 Mock 适配器；在浏览器预览或测试环境"
        "则直接使用 Mock 适配器。业务服务只依赖 `Repositories` 接口集合，因此同一套业务逻辑可以同时服务"
        "Android 应用、浏览器预览和自动化测试，后续接入真实后端时也只需新增 HTTP 适配器。",
    ),
    ("h3", "3.3.2 功能模块设计"),
    (
        "p",
        "从用户视角看，应用以底部导航（首页、预约、我的）为主干，登录注册页作为进入应用的入口，"
        "门店、服务、车辆、预约流程和预约详情等页面作为二级页面按需进入。功能模块划分如图 3-2 所示，"
        "各模块之间通过页面跳转和预约流程草稿协同，共同支撑车主保养预约的完整闭环。",
    ),
    ("figure", "modules", "系统功能模块图", 16.8),
    ("h3", "3.3.3 页面与路由设计"),
    (
        "p",
        "路由配置位于 `src/router/index.ts`，采用 `createWebHashHistory` 哈希模式，避免 Android WebView "
        "加载本地静态资源时出现刷新 404 问题。路由元信息使用 `requiresAuth` 标记登录后可见页面，"
        "使用 `guestOnly` 标记仅未登录用户可见的登录页和注册页。全局前置守卫在每次导航前检查 AuthStore："
        "未登录访问受保护页面时重定向到登录页并通过 `redirect` 查询参数记录原目标地址；已登录用户访问"
        "登录页或注册页时直接返回首页。首页、我的预约和个人中心作为 TabLayout 的子路由共享底部导航，"
        "切换路由时页面滚动位置复位到顶部。页面与路由规划见表 3-4。",
    ),
    (
        "table",
        "页面与路由规划",
        ["路由", "页面", "核心功能", "登录限制"],
        [
            ["/login", "登录页", "手机号 + 密码登录，校验失败提示错误，登录后按 redirect 参数返回原页面或首页", "仅游客"],
            ["/register", "注册页", "校验手机号格式与唯一性、密码长度，注册成功后自动建立登录态并进入首页", "仅游客"],
            ["/", "首页", "展示问候语、预约保养与我的车辆快捷入口、五类服务分类和推荐门店", "需登录"],
            ["/stores", "门店列表", "展示 4 家门店的名称、地址、营业时间与简介，支持进入门店详情", "需登录"],
            ["/stores/:id", "门店详情", "展示门店地址、电话、营业时间、简介及可提供的服务项目，可携带门店参数预约", "需登录"],
            ["/services", "服务列表", "展示 9 项服务的分类、价格与工时，支持按门店筛选并进入服务详情", "需登录"],
            ["/services/:id", "服务详情", "展示服务分类、价格、预计工时、服务说明与预约入口", "需登录"],
            ["/booking", "预约流程", "五步式选择门店、服务、车辆、日期时段并确认提交，可接收门店与服务查询参数", "需登录"],
            ["/appointments", "我的预约", "按全部、待确认、已确认、已完成、已取消筛选当前用户预约列表", "需登录"],
            ["/appointments/:id", "预约详情", "展示预约完整信息，支持取消确认弹窗和改期弹窗，按状态控制操作入口", "需登录"],
            ["/vehicles", "车辆列表", "展示当前用户车辆品牌、车型、车牌与里程，支持新增、编辑和删除", "需登录"],
            ["/vehicles/new、/vehicles/:id/edit", "车辆编辑", "新增或编辑车辆信息，校验必填项与里程非负整数", "需登录"],
            ["/profile", "个人中心", "展示用户昵称与手机号、车辆/预约/服务/门店入口、关于信息和退出登录", "需登录"],
            ["/:pathMatch(.*)*", "兜底重定向", "未匹配路由统一重定向到首页，避免空白页面", "—"],
        ],
        [3.6, 2.6, 8.3, 2.0],
        8.5,
    ),
    (
        "p",
        "除页面外，工程还抽取了 6 个共享组件与布局：AppHeader 提供统一返回与标题栏，TabBar 提供底部三栏导航，"
        "TabLayout 组合内容区与 TabBar，StatusBadge 按状态渲染待确认、已确认、已完成、已取消的颜色徽标，"
        "EmptyState 展示无数据提示，ConfirmDialog 用于取消预约等破坏性操作的二次确认。组件化拆分减少了重复代码，"
        "使各页面保持一致的交互和视觉风格。",
    ),
    ("h3", "3.3.4 数据库设计"),
    (
        "p",
        "Android / Tauri 环境使用 SQLite 数据库 `car_appointment.db`，共设计 6 张表：users、vehicles、stores、"
        "services、store_services、appointments。命名统一采用小写下划线风格，主键使用 INTEGER 自增编号，"
        "日期使用 ISO 8601 字符串、预约日期使用 `YYYY-MM-DD`、时段使用 `HH:MM`，金额使用 REAL 保存并保留两位小数。"
        "应用启动时依次执行 `src/db/schema.ts` 中的建表与索引语句，随后由种子模块按表计数是否为 0 幂等写入演示数据，"
        "包括 4 家门店、9 项服务、21 条门店—服务关联、1 个演示用户、2 辆演示车辆以及 4 条覆盖四种状态的预约记录。",
    ),
    (
        "table",
        "数据表总览",
        ["表名", "中文名称", "主要字段", "作用"],
        [
            ["users", "用户表", "id、phone、password_hash、nickname、created_at", "保存注册账号和密码摘要"],
            ["vehicles", "车辆表", "id、user_id、brand、model、plate_no、mileage、created_at", "保存用户名下车辆"],
            ["stores", "门店表", "id、name、address、phone、business_hours、description", "保存可预约门店及营业时间"],
            ["services", "服务项目表", "id、name、category、price、duration_min、description", "保存保养服务及价格工时"],
            ["store_services", "门店服务关联表", "store_id、service_id（联合主键）", "实现门店与服务多对多关系"],
            ["appointments", "预约表", "id、user_id、vehicle_id、store_id、service_id、date、start_time、end_time、status、remark、created_at", "保存预约时段、关联对象和状态"],
        ],
        [2.4, 2.5, 7.2, 4.4],
        8.5,
    ),
    (
        "p",
        "数据库实体关系如图 3-3 所示：一个用户可拥有多辆车并提交多条预约；一条预约关联一辆车、一家门店和一个服务项目；"
        "门店与服务项目之间为多对多关系，通过 store_services 关联表记录某门店可提供哪些服务。"
        "TimeSlot 是由门店营业时间动态生成的时段值对象，不单独建表。",
    ),
    ("figure", "er", "数据库实体关系（ER）图", 16.8),
    (
        "table",
        "users（用户表）结构",
        ["字段名", "数据类型", "约束 / 默认值", "说明"],
        [
            ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "用户唯一编号"],
            ["phone", "TEXT", "NOT NULL，UNIQUE", "11 位手机号，登录账号"],
            ["password_hash", "TEXT", "NOT NULL", "SHA-256 十六进制摘要，64 字符"],
            ["nickname", "TEXT", "NOT NULL", "用户昵称，注册时缺省为“用户+手机号后四位”"],
            ["created_at", "TEXT", "NOT NULL", "创建时间，ISO 8601 字符串"],
        ],
        [3.8, 2.7, 4.8, 5.2],
        9,
    ),
    (
        "table",
        "vehicles（车辆表）结构",
        ["字段名", "数据类型", "约束 / 默认值", "说明"],
        [
            ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "车辆唯一编号"],
            ["user_id", "INTEGER", "NOT NULL，FOREIGN KEY → users(id) ON DELETE CASCADE", "车辆所属用户"],
            ["brand", "TEXT", "NOT NULL", "品牌，如大众、比亚迪"],
            ["model", "TEXT", "NOT NULL", "车型，如朗逸、汉"],
            ["plate_no", "TEXT", "NOT NULL", "车牌号，服务层保存前统一转大写"],
            ["mileage", "INTEGER", "NOT NULL DEFAULT 0", "当前里程，单位公里，非负整数"],
            ["created_at", "TEXT", "NOT NULL", "创建时间，ISO 8601 字符串"],
        ],
        [3.8, 2.7, 4.8, 5.2],
        9,
    ),
    (
        "table",
        "stores（门店表）结构",
        ["字段名", "数据类型", "约束 / 默认值", "说明"],
        [
            ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "门店唯一编号"],
            ["name", "TEXT", "NOT NULL", "门店名称"],
            ["address", "TEXT", "NOT NULL", "详细地址"],
            ["phone", "TEXT", "NOT NULL", "门店联系电话"],
            ["business_hours", "TEXT", "NOT NULL", "营业时间分段，如 09:00-13:00,14:00-18:00"],
            ["description", "TEXT", "NOT NULL DEFAULT ''", "门店简介"],
        ],
        [3.8, 2.7, 4.8, 5.2],
        9,
    ),
    (
        "table",
        "services（服务项目表）结构",
        ["字段名", "数据类型", "约束 / 默认值", "说明"],
        [
            ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "服务唯一编号"],
            ["name", "TEXT", "NOT NULL", "服务名称"],
            ["category", "TEXT", "NOT NULL", "服务分类，如常规保养、安全检测"],
            ["price", "REAL", "NOT NULL", "服务价格，单位元"],
            ["duration_min", "INTEGER", "NOT NULL", "预计工时，单位分钟"],
            ["description", "TEXT", "NOT NULL DEFAULT ''", "服务内容说明"],
        ],
        [3.8, 2.7, 4.8, 5.2],
        9,
    ),
    (
        "table",
        "store_services（门店服务关联表）结构",
        ["字段名", "数据类型", "约束 / 默认值", "说明"],
        [
            ["store_id", "INTEGER", "NOT NULL，联合主键", "关联 stores.id 的门店编号"],
            ["service_id", "INTEGER", "NOT NULL，联合主键", "关联 services.id 的服务编号"],
        ],
        [3.8, 2.7, 4.8, 5.2],
        9,
    ),
    (
        "table",
        "appointments（预约表）结构",
        ["字段名", "数据类型", "约束 / 默认值", "说明"],
        [
            ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "预约唯一编号"],
            ["user_id", "INTEGER", "NOT NULL", "发起预约的用户编号，查询与操作时校验归属"],
            ["vehicle_id", "INTEGER", "NOT NULL", "预约保养的车辆编号"],
            ["store_id", "INTEGER", "NOT NULL", "预约门店编号"],
            ["service_id", "INTEGER", "NOT NULL", "预约服务项目编号"],
            ["date", "TEXT", "NOT NULL", "预约日期，格式 YYYY-MM-DD"],
            ["start_time", "TEXT", "NOT NULL", "时段开始时间，格式 HH:MM"],
            ["end_time", "TEXT", "NOT NULL", "时段结束时间，格式 HH:MM"],
            ["status", "TEXT", "NOT NULL DEFAULT 'pending'", "pending / confirmed / completed / cancelled"],
            ["remark", "TEXT", "NOT NULL DEFAULT ''", "用户备注，最长 200 字"],
            ["created_at", "TEXT", "NOT NULL", "创建时间，ISO 8601 字符串"],
        ],
        [3.8, 2.7, 4.8, 5.2],
        9,
    ),
    (
        "p",
        "建表语句为预约查询建立两个索引：`idx_appointments_slot(store_id, date, start_time)` 用于统计同一门店、"
        "同一日期、同一开始时间的有效预约数量，服务预约创建与改期时的冲突校验；`idx_appointments_user(user_id, status)` "
        "用于按用户和状态筛选预约列表。预约时段没有建立全表唯一约束，原因是已取消和已完成的预约记录需要保留，"
        "同一门店同一时段在历史上可能对应多条记录；有效占用由服务层按状态 `pending`、`confirmed` 动态判断。"
        "在建表层面，`vehicles.user_id` 声明了外键并级联删除；预约关联的车辆、门店与服务完整性由业务服务在创建前"
        "逐项校验，查询详情时由 Repository 按编号关联读取并映射为前端领域对象。",
    ),
    ("h3", "3.3.5 核心业务流程设计"),
    ("h3", "3.3.5.1 预约状态流转"),
    (
        "p",
        "预约状态使用 `AppointmentStatus` 联合类型定义，共四种取值：pending（待确认）、confirmed（已确认）、"
        "completed（已完成）和 cancelled（已取消）。用户提交预约后，新记录初始状态固定为 pending；"
        "`canModifyAppointment` 函数规定仅 pending 和 confirmed 状态允许取消或改期，completed 和 cancelled "
        "属于终态，用户端不再提供修改入口。状态流转关系如图 3-4 所示。",
    ),
    ("figure", "states", "预约状态流转图", 16.5),
    (
        "p",
        "从业务模型上看，门店确认后预约由待确认变为已确认，服务完成后变为已完成；取消操作将待确认或已确认的预约"
        "变为已取消。本期 MVP 不包含商家管理端，因此“确认”和“完成”不由用户端触发，演示数据中预置了覆盖四种状态的"
        "记录用于展示与筛选验证；用户端实际可执行的状态变更为取消预约，改期操作则在保持原状态的前提下更新日期与时段。"
        "服务层在取消和改期前都会先校验预约是否存在、是否属于当前用户以及状态是否允许修改，避免越权或对终态记录操作。",
    ),
    ("h3", "3.3.5.2 五步预约流程"),
    (
        "p",
        "预约页 BookingPage 将一次完整预约拆分为五个步骤：选择门店、选择服务、选择车辆、选择时间、确认提交。"
        "顶部进度条展示 1～5 的步骤编号与名称，当前步骤高亮，已完成步骤显示为深色；底部提供“上一步”和“下一步/提交预约”"
        "按钮，未完成必填选择时给出错误提示并停留在当前步骤。具体处理流程如图 3-5 所示。",
    ),
    ("figure", "booking_flow", "五步预约业务流程图", 16.8),
    (
        "p",
        "页面挂载时并行读取门店列表、服务列表和当前用户车辆列表，并根据查询参数或 BookingStore 中保存的草稿恢复选择。"
        "切换门店时调用 `repos.stores.listServices(storeId)` 重新加载该门店可提供的服务，若已选服务不在新门店的服务列表中"
        "则自动清空；切换日期时调用 `listAvailableSlots` 按门店营业时间生成固定时段并逐一统计占用情况，"
        "已被占用的时段显示“已约满”且不可点击。进入确认步骤后展示门店、服务、车辆、日期时段摘要以及备注输入框；"
        "点击提交预约调用 `createAppointment`，成功后调用 `booking.reset()` 清空草稿，并通过 `router.replace` 跳转到新预约的"
        "详情页且携带 `created=1` 标记，用户返回时不会再次回到已提交的确认页。若服务层校验失败（如时段冲突），"
        "页面捕获异常并在当前页显示错误信息。",
    ),
    ("h3", "3.3.5.3 核心业务规则"),
    (
        "p",
        "系统将关键业务规则集中在服务层，页面层只做交互和展示，Repository 层只负责数据读写，"
        "从而保证 Android 端、浏览器端与测试环境执行同一套规则。主要业务约束及实现位置见表 3-12。",
    ),
    (
        "table",
        "核心业务规则与实现位置",
        ["规则域", "约束内容", "实现位置"],
        [
            [
                "账号与登录",
                "手机号须匹配 `^1[3-9]\\d{9}$`；密码长度不少于 6 位；手机号唯一；密码保存 SHA-256 摘要；"
                "注册成功后自动登录；登录失败统一提示手机号或密码错误；退出登录清除会话",
                "services/auth.ts、utils/hash.ts、stores/auth.ts",
            ],
            [
                "车辆管理",
                "品牌、车型、车牌号去除首尾空格后不能为空，车牌号转为大写；里程必须为非负整数；"
                "修改和删除前校验车辆存在且属于当前用户，越权按“车辆不存在”处理",
                "services/vehicles.ts",
            ],
            [
                "时段生成",
                "解析门店营业时间中逗号分隔的多个区间，按 120 分钟固定时长切分，不足 120 分钟的尾段舍弃；"
                "无法解析或无有效时段时回退到默认四个时段",
                "services/slots.ts",
            ],
            [
                "创建预约",
                "校验车辆存在且属于当前用户、门店存在、服务存在、门店提供该服务、日期格式合法且不早于今天、"
                "时段属于门店营业时间、同门店同日期同开始时间无待确认或已确认预约、备注不超过 200 字；"
                "创建后状态固定为 pending",
                "services/appointments.ts",
            ],
            [
                "取消与改期",
                "仅待确认和已确认状态可取消或改期；改期校验新日期和时段属于门店营业时间，冲突统计时通过 "
                "`excludeId` 排除当前预约自身；已完成和已取消状态拒绝取消与改期",
                "services/appointments.ts",
            ],
            [
                "数据初始化",
                "启动时执行建表与索引语句；按表计数为空时幂等写入 4 家门店、9 项服务、21 条门店服务关联、"
                "1 个演示用户、2 辆车和 4 条不同状态的预约；SQLite 初始化异常时回退到 Mock 数据",
                "db/schema.ts、db/seed.ts、repositories/",
            ],
        ],
        [2.2, 9.9, 4.4],
        8.5,
    ),
    ("h3", "3.3.6 关键技术实现"),
    ("h3", "3.3.6.1 类型定义与业务服务实现"),
    (
        "p",
        "工程使用 TypeScript 在 `src/types/index.ts` 中集中定义领域类型，包括 AppointmentStatus、User、UserRecord、"
        "Vehicle、Store、Service、Appointment、TimeSlot、SlotAvailability 以及注册、登录、车辆、预约和改期输入 DTO。"
        "业务服务采用模块化函数实现，统一把 `Repositories` 作为第一个参数注入，既避免了页面直接依赖具体数据库，"
        "又便于在测试中传入内存 Mock 仓库。以创建预约为例如代码 3-1 所示，任何一项校验失败都会抛出带有中文提示的异常，"
        "由页面统一捕获展示。",
    ),
    (
        "code",
        "创建预约的核心校验（src/services/appointments.ts 节选）",
        """export async function createAppointment(
  repos: Repositories, userId: number, input: AppointmentInput,
): Promise<Appointment> {
  const vehicle = await repos.vehicles.findById(input.vehicleId);
  if (!vehicle || vehicle.userId !== userId) throw new Error('请选择有效的车辆');
  const store = await repos.stores.findById(input.storeId);
  if (!store) throw new Error('门店不存在');
  const service = await repos.services.findById(input.serviceId);
  if (!service) throw new Error('服务项目不存在');
  if (!(await repos.stores.offersService(input.storeId, input.serviceId))) {
    throw new Error('该门店暂不提供此服务');
  }
  if (!isValidDateString(input.date)) throw new Error('请选择预约日期');
  if (input.date < todayString()) throw new Error('不能预约过去的日期');
  const slot = generateSlots(store.businessHours)
    .find((item) => item.startTime === input.startTime);
  if (!slot) throw new Error('请选择有效的预约时段');
  const conflict = await repos.appointments.countActiveAtSlot(
    input.storeId, input.date, input.startTime,
  );
  if (conflict > 0) throw new Error('该时段已被预约，请选择其他时段');
  const remark = (input.remark ?? '').trim();
  if (remark.length > 200) throw new Error('备注不能超过 200 字');
  return repos.appointments.create({
    userId, vehicleId: input.vehicleId, storeId: input.storeId,
    serviceId: input.serviceId, date: input.date,
    startTime: slot.startTime, endTime: slot.endTime,
    status: 'pending', remark, createdAt: new Date().toISOString(),
  });
}""",
    ),
    ("h3", "3.3.6.2 双环境数据访问与 SQLite 实现"),
    (
        "p",
        "数据访问层采用“接口 + 适配器 + 工厂”的方式。`src/repositories/types.ts` 定义 UserRepository、VehicleRepository、"
        "StoreRepository、ServiceRepository、AppointmentRepository 和 SessionRepository 接口；`sqlite` 适配器通过 "
        "`Database.load('sqlite:car_appointment.db')` 打开数据库，执行建表与种子逻辑，并把数据库查询返回的 snake_case "
        "行对象映射为 camelCase 领域对象；`mock` 适配器使用内存数据或 localStorage 实现同一组接口，其中会话存储使用 "
        "`localStorage` 保存当前用户编号；`RepositoryFactory` 负责按运行环境创建并缓存 Repositories 实例。"
        "SQLite 适配器中统计有效预约占用的核心查询如代码 3-2 所示，通过状态过滤与 `id != ?` 参数同时支持创建和改期校验。",
    ),
    (
        "code",
        "时段占用统计 SQL（src/repositories/sqlite/index.ts 节选）",
        """async countActiveAtSlot(storeId, date, startTime, excludeId) {
  const rows = await db.select<Array<{ count: number }>>(
    `SELECT COUNT(*) as count FROM appointments
     WHERE store_id = ? AND date = ? AND start_time = ?
       AND status IN ('pending', 'confirmed')
       AND id != ?`,
    [storeId, date, startTime, excludeId ?? -1],
  );
  return Number(rows[0]?.count ?? 0);
}""",
    ),
    (
        "p",
        "预约表及两个查询索引的建表语句如代码 3-3 所示。由于 SQLite 中使用 TEXT 保存日期和时段，"
        "索引按等值查询列顺序 `(store_id, date, start_time)` 组织；用户筛选则按 `(user_id, status)` 组织。"
        "`SCHEMA_STATEMENTS` 中全部使用 `IF NOT EXISTS`，配合种子数据的空表检查，保证应用重复启动时不会重复建表或重复插入演示数据。",
    ),
    (
        "code",
        "预约表与索引 DDL（src/db/schema.ts 节选）",
        """CREATE TABLE IF NOT EXISTS appointments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  vehicle_id INTEGER NOT NULL,
  store_id INTEGER NOT NULL,
  service_id INTEGER NOT NULL,
  date TEXT NOT NULL,
  start_time TEXT NOT NULL,
  end_time TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending',
  remark TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_appointments_slot
  ON appointments(store_id, date, start_time);
CREATE INDEX IF NOT EXISTS idx_appointments_user
  ON appointments(user_id, status);""",
    ),
    ("h3", "3.3.6.3 移动端界面与 Android 打包实现"),
    (
        "p",
        "界面层使用 Vue 3 组合式 API 与 `<script setup>` 单文件组件，配合 Tailwind CSS 工具类快速实现移动端布局。"
        "所有页面限制在 `max-w-md` 的移动画布内并居中显示，底部导航和预约操作栏使用固定定位，"
        "表单控件和按钮保持统一的圆角、边框与主色（blue-600），错误信息使用浅红背景提示，"
        "预约状态通过 StatusBadge 以不同颜色区分。登录页内置演示账号提示与一键填入按钮，"
        "方便课程验收时快速体验；预约页面对不可用时段使用禁用样式与“已约满”文字，避免用户误操作。",
    ),
    (
        "p",
        "Android 端由 Tauri 2 生成工程并打包：`src-tauri/tauri.conf.json` 配置应用标识 `com.you.carcareappointment`、"
        "窗口标题“汽车保养预约”、前端构建命令 `pnpm build` 与资源目录 `../dist`；Rust 侧注册 `tauri-plugin-sql`（启用 sqlite 特性）"
        "与 opener 插件。Android 工程 `src-tauri/gen/android/app/build.gradle.kts` 的关键配置如代码 3-4 所示，"
        "编译与目标 SDK 均为 36，最低支持 Android 7.0（minSdk 24），应用包名为 `com.you.carcareappointment`，"
        "Java/Kotlin 编译目标为 1.8。应用清单仅声明 INTERNET 权限；调试构建 `isDebuggable = true` 并保留本地库调试符号，"
        "发布构建启用代码压缩与 ProGuard，并预留了从 `keystore.properties` 读取签名信息的配置。",
    ),
    (
        "code",
        "Android 应用标识与 SDK 配置（build.gradle.kts 节选）",
        """android {
    compileSdk = 36
    namespace = "com.you.carcareappointment"
    defaultConfig {
        applicationId = "com.you.carcareappointment"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"
    }
    kotlinOptions { jvmTarget = "1.8" }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_1_8
        targetCompatibility = JavaVersion.VERSION_1_8
    }
}""",
    ),
    ("h2", "3.4 课程设计步骤"),
    (
        "p",
        "本次课程设计按照“需求分析 → 方案设计 → 数据与业务实现 → 页面交互实现 → 测试与构建验证 → "
        "Android 打包与文档总结”的工程流程推进。前期依据产品设计文档确定 MVP 范围，随后在技术方案中确定 "
        "Tauri 2 + Vue 3 + TypeScript + SQLite 的技术路线与分层架构，并依次完成概要设计和详细设计；"
        "编码阶段先打通类型、数据库 schema、种子数据和双适配器 Repository，再实现认证、车辆、预约与时段服务，"
        "之后完成 13 个页面与共享组件；最后补充自动化测试、执行类型检查与生产构建、生成 Android 调试 APK 并撰写报告。"
        "具体实施步骤与产出见表 3-13。",
    ),
    (
        "table",
        "课程设计实施步骤",
        ["阶段", "主要工作", "主要产出"],
        [
            ["1. 需求分析", "调研车主保养预约场景，明确目标用户、核心流程、MVP 范围与验收标准，梳理暂不实现的功能", "产品设计文档"],
            ["2. 方案设计", "确定技术栈、分层架构、目录结构、路由、状态管理、数据表与业务规则；展开类、接口、页面与数据库详细设计", "技术方案、概要设计、详细设计"],
            ["3. 数据层实现", "编写 SQLite 建表与索引语句、种子数据，实现 SQLite 与 Mock 两套 Repository 适配器及工厂回退逻辑", "src/db、src/repositories"],
            ["4. 业务层实现", "实现注册登录、车辆管理、时段生成、预约创建、冲突校验、取消与改期等业务函数及 Pinia 状态仓库", "src/services、src/stores"],
            ["5. 页面与交互实现", "实现登录注册、首页、门店、服务、五步预约、预约列表与详情、车辆管理、个人中心及共享组件", "src/pages、src/layouts、src/components"],
            ["6. 测试与构建验证", "编写 9 个测试文件共 32 项测试，运行 pnpm test 与 pnpm build，修复类型和交互问题", "测试代码、测试与构建报告"],
            ["7. 打包与总结", "执行 Android 打包生成调试 APK，收集截图与测试数据，完成课程设计报告、图表与文档验证", "Android 调试 APK、课程设计报告"],
        ],
        [2.7, 9.3, 4.5],
        9,
    ),
    (
        "p",
        "开发过程遵循项目 `AGENTS.md` 中的工程约定：每次改动完成后创建对应的 Git 提交，并同步编写或更新测试，"
        "在交付前确保测试与构建全部通过。文档与图表也尽可能通过脚本生成并配套结构校验测试，"
        "保证数据库字段、测试数量和安装包信息等内容与工程实际状态一致，便于后续追踪和复现。",
    ),
    ("h2", "3.5 系统测试与运行结果"),
    ("h3", "3.5.1 测试方法与测试范围"),
    (
        "p",
        "测试采用 Vitest 5 作为测试运行器，结合 @vue/test-utils 与 happy-dom 完成页面组件测试。"
        "服务层测试直接构造内存 Mock 仓库，无需启动浏览器、Tauri 或真实数据库，即可验证注册登录、车辆校验、"
        "时段生成、预约冲突、状态流转与改期排除自身等规则；页面测试挂载目标组件并替换路由、仓库与状态，"
        "验证表单提交、步骤切换、错误提示、取消确认和改期等关键交互；哈希测试验证纯 JavaScript SHA-256 实现"
        "与标准摘要一致。自动化测试文件及覆盖重点见表 3-14。",
    ),
    (
        "table",
        "自动化测试文件与覆盖内容",
        ["测试文件", "用例数", "覆盖重点"],
        [
            ["src/services/__tests__/auth.test.ts", "7", "手机号校验、密码长度、重复注册、登录成功与失败、会话恢复与退出"],
            ["src/services/__tests__/appointments.test.ts", "7", "创建预约校验、时段冲突、取消与改期状态限制、改期排除自身、时段生成"],
            ["src/services/__tests__/vehicles.test.ts", "3", "车辆输入校验与车牌大写、新增、编辑/删除归属校验"],
            ["src/utils/__tests__/hash.test.ts", "4", "SHA-256 已知向量、crypto.subtle 与纯 JS 回退结果一致"],
            ["src/pages/auth/__tests__/auth-pages.test.ts", "3", "登录页、注册页表单错误提示与成功导航"],
            ["src/pages/appointment/__tests__/booking.test.ts", "2", "五步预约步骤切换、提交预约与流程重置"],
            ["src/pages/appointment/__tests__/appointment-detail.test.ts", "3", "预约详情归属校验、取消确认、改期弹窗与冲突处理"],
            ["src/pages/vehicle/__tests__/vehicle-edit.test.ts", "2", "新增与编辑车辆表单校验和保存"],
            ["src/pages/profile/__tests__/profile.test.ts", "1", "个人中心用户信息展示与退出登录"],
            ["合计", "32", "覆盖 4 个服务与工具模块、5 个页面交互测试文件"],
        ],
        [7.4, 1.7, 7.4],
        8.5,
    ),
    ("h3", "3.5.2 典型功能测试用例"),
    (
        "p",
        "在自动化测试之外，结合浏览器生产预览对主要页面和业务流程进行了手工走查，使用演示账号 "
        "`13800138000` / `123456` 登录，并参考 390×844 移动视口检查界面布局与交互反馈。典型功能测试用例如表 3-15 所示。",
    ),
    (
        "table",
        "典型功能测试用例",
        ["编号", "测试项", "测试步骤与预期结果", "结果"],
        [
            ["T01", "注册校验", "输入非法手机号或少于 6 位密码时提示对应错误；输入已注册手机号提示已注册；合法信息注册后自动登录", "通过"],
            ["T02", "登录与会话", "演示账号登录成功进入首页；刷新后恢复登录态；退出后访问 /booking 等业务路由跳转登录页", "通过"],
            ["T03", "车辆管理", "品牌、车型、车牌为空或里程为负数时拒绝保存；合法车辆保存后在列表显示；可编辑和删除本人车辆", "通过"],
            ["T04", "门店与服务", "门店列表展示 4 家门店；门店详情仅展示该门店提供的服务；服务列表展示 9 项服务的分类、价格与工时", "通过"],
            ["T05", "五步预约", "依次选择门店、服务、车辆、日期与可用时段并提交；成功后跳转预约详情，状态为待确认且信息与选择一致", "通过"],
            ["T06", "时段冲突", "已被待确认/已确认预约占用的时段显示“已约满”且不可选择；绕过页面提交冲突时段时服务层拒绝并提示错误", "通过"],
            ["T07", "取消预约", "待确认或已确认预约在详情页可确认取消，状态变为已取消；已完成或已取消预约不显示可用的取消与改期按钮", "通过"],
            ["T08", "预约改期", "选择新日期与未占用时段改期成功且保持原状态；选择已占用时段提示冲突；原时段改到相同时间不会与自身冲突", "通过"],
            ["T09", "界面适配", "登录、首页、门店、服务、预约、车辆和个人中心在 390×844 视口下布局正常，底部导航与固定操作栏可用", "通过"],
            ["T10", "构建与安装", "pnpm test 与 pnpm build 全部通过；已生成 universal 与 x86_64 调试 APK，可供 Android 7.0 及以上安装", "通过"],
        ],
        [1.3, 2.3, 10.3, 1.5],
        8.5,
    ),
    ("h3", "3.5.3 自动化测试与构建结果"),
    (
        "p",
        "执行 `pnpm test` 运行全部自动化测试，9 个测试文件、32 项用例全部通过，无失败或跳过用例。"
        "执行 `pnpm build` 先由 `vue-tsc --noEmit` 完成严格类型检查，再由 Vite 8.4.6 完成生产构建，"
        "共转换 84 个模块并成功输出 dist 目录。构建产物中，`dist/index.html` 为 0.56 kB，"
        "样式文件为 22.71 kB（gzip 5.05 kB），入口 JavaScript 为 124.37 kB（gzip 47.28 kB），"
        "按路由懒加载拆分的页面中最大的 Booking 页面块为 10.77 kB。测试与构建结果说明类型定义、"
        "业务逻辑和页面引用关系完整，前端资源可正常生成并被 Tauri 打包进 Android 应用。",
    ),
]


SECTION_4 = [
    (
        "p",
        "本次课程设计形成了“课程设计报告 + 可运行 Android 安装包 + 完整项目源码与设计文档”的成果。"
        "应用围绕车主保养预约场景实现了注册登录、门店与服务浏览、车辆管理、五步预约、预约列表与详情、"
        "取消预约、改期和个人中心等功能，并通过自动化测试与生产构建验证。以下展示应用主要界面、"
        "Android 打包产物以及需求验收与交付清单。",
    ),
    ("h2", "4.1 应用界面与功能展示"),
    (
        "p",
        "界面截图采集自生产构建的后台预览（`http://localhost:4173`），视口为 390×844 CSS 像素、2 倍像素密度，"
        "使用浏览器 Mock 适配器持久化数据；Android 端使用同一套页面、状态和业务服务，仅数据适配器切换为 SQLite。"
        "登录页提供演示账号一键填入，首页聚合了预约保养、我的车辆快捷入口、五类服务分类和推荐门店，"
        "底部固定首页、预约、我的三个导航入口。登录、首页与门店列表界面如图 4-1 所示，"
        "门店详情、服务项目列表与服务详情界面如图 4-2 所示。",
    ),
    (
        "screens",
        "登录、首页与门店列表界面",
        [
            ("login.png", "（a）登录页"),
            ("home.png", "（b）首页"),
            ("stores.png", "（c）门店列表"),
        ],
        4.1,
    ),
    (
        "screens",
        "门店详情与服务项目浏览界面",
        [
            ("store-detail.png", "（a）门店详情"),
            ("services.png", "（b）服务项目列表"),
            ("service-detail.png", "（c）服务详情"),
        ],
        4.1,
    ),
    (
        "p",
        "预约流程按门店、服务、车辆、时间、确认五步推进，图 4-3（a）为第一步门店选择，页面列出 4 家门店的地址和营业时间；"
        "（b）为第四步日期与时段选择，次日 09:00-11:00 因已被演示数据占用而置灰并显示“已约满”，"
        "直观体现时段冲突结果；（c）为第五步确认页，汇总门店、服务、车辆与时段并支持填写备注后提交。对应界面如图 4-3 所示。",
    ),
    (
        "screens",
        "五步预约流程界面",
        [
            ("booking-1.png", "（a）预约第 1 步：选择门店"),
            ("booking-4.png", "（b）预约第 4 步：日期与时段"),
            ("booking-5.png", "（c）预约第 5 步：确认提交"),
        ],
        4.1,
    ),
    (
        "p",
        "我的预约列表支持按五种状态筛选并以不同颜色徽标区分；预约详情展示完整信息，对待确认预约提供改期与取消按钮；"
        "车辆列表展示当前用户车辆并支持进入编辑或新增。对应界面如图 4-4 所示。",
    ),
    (
        "screens",
        "预约管理、预约详情与车辆列表界面",
        [
            ("appointments.png", "（a）我的预约列表与状态筛选"),
            ("appointment-detail.png", "（b）待确认预约详情"),
            ("vehicles.png", "（c）我的车辆列表"),
        ],
        4.1,
    ),
    (
        "p",
        "车辆编辑页支持新增和编辑车辆，表单包含品牌、车型、车牌号与当前里程，保存前进行必填与里程格式校验；"
        "个人中心展示头像占位、用户昵称和手机号，提供我的车辆、我的预约、服务项目、门店列表四个功能入口、关于说明"
        "以及退出登录按钮。对应界面如图 4-5 所示。",
    ),
    (
        "screens",
        "车辆编辑与个人中心界面",
        [
            ("vehicle-edit.png", "（a）车辆编辑页"),
            ("profile.png", "（b）个人中心"),
        ],
        5.2,
    ),
    ("h2", "4.2 打包可运行 Android 应用"),
    (
        "p",
        "在完成前端生产构建后，通过 Tauri 2 的 Android 工程生成调试安装包，输出目录位于 "
        "`src-tauri/gen/android/app/build/outputs/apk/`。其中 universal 包包含多架构支持，适合课程验收时直接安装；"
        "x86_64 包适用于 x86_64 架构模拟器。两个安装包的路径、大小与 SHA-256 校验值见表 4-1。",
    ),
    (
        "table",
        "Android 调试安装包",
        ["产物", "文件路径", "大小（字节）", "SHA-256"],
        [
            [
                "universal 调试包",
                "src-tauri/gen/android/app/build/outputs/apk/universal/app-universal-debug.apk",
                "168,560,594",
                "5121F23B6852175D38221AD0748A49605258937DE031D78E14E43F711FB4D9DE",
            ],
            [
                "x86_64 调试包",
                "src-tauri/gen/android/app/build/outputs/apk/x86_64/app-x86_64-debug.apk",
                "180,628,776",
                "C438A66492CEAADEE7A6B5C09D6DFD3809E9C4A50C58A2C6FE6BAAC93D00F481",
            ],
        ],
        [2.3, 6.6, 2.1, 5.5],
        7.5,
    ),
    (
        "p",
        "将 universal 调试包复制到 Android 设备或通过 `adb install app-universal-debug.apk` 安装后即可在 Android 7.0 "
        "及以上系统运行。应用首次启动时创建 `car_appointment.db` 并写入种子数据，后续操作均在本机 SQLite 中完成。"
        "Android 工程的主要配置见表 4-2。",
    ),
    (
        "table",
        "Android 工程配置",
        ["配置项", "取值", "说明"],
        [
            ["应用包名", "com.you.carcareappointment", "Android 命名空间与 applicationId 一致"],
            ["版本信息", "versionName 1.0，versionCode 1", "由 tauri.properties 读取，当前为课程设计首版"],
            ["SDK 版本", "minSdk 24，targetSdk 36，compileSdk 36", "最低支持 Android 7.0，适配新版本系统"],
            ["Java/Kotlin 目标", "1.8", "与 Android 工程模板和依赖兼容"],
            ["权限声明", "INTERNET", "应用数据本地存储，无定位、存储等额外权限"],
            ["调试构建", "isDebuggable = true，保留本地库调试符号", "生成调试 APK，便于课程设计验收与调试"],
            ["发布构建", "isMinifyEnabled = true，ProGuard + release 签名配置", "正式发布前需提供 keystore.properties 签名文件"],
            ["应用标题", "汽车保养预约", "窗口标题与登录页产品名称保持一致"],
        ],
        [2.8, 6.5, 7.2],
        9,
    ),
    ("h2", "4.3 成果验收与交付清单"),
    (
        "p",
        "对照产品设计文档中的验收标准与本项目实际实现、自动化测试及构建产物，逐项核对结果见表 4-3。"
        "所有验收项均已通过，应用已形成可运行、可测试、可打包、可追溯的完整成果。",
    ),
    (
        "table",
        "需求验收对照",
        ["验收标准", "实现与验证证据", "结论"],
        [
            ["新用户可完成注册、登录并保持登录态", "AuthService、登录/注册页、路由守卫与会话恢复；auth.test.ts 7 项、auth-pages.test.ts 3 项测试通过", "通过"],
            ["可添加车辆并在预约时选择", "VehicleService、车辆列表与编辑页、预约第 3 步车辆选择；vehicles 与 vehicle-edit 共 5 项测试通过", "通过"],
            ["可浏览多家门店及其服务项目", "4 家门店、9 项服务、21 条门店服务关联；门店列表/详情、服务列表/详情截图（图 4-1、图 4-2）", "通过"],
            ["可完成一次预约并查看预约详情", "五步预约流程 BookingPage；booking.test.ts 2 项测试；预约确认与详情截图（图 4-3、图 4-4）", "通过"],
            ["可取消预约、改期，且时段冲突时提示", "AppointmentService 状态校验与排除自身冲突；appointments 7 项、appointment-detail 3 项测试；图 4-3（b）“已约满”", "通过"],
            ["所有测试与构建验证通过", "pnpm test：9 个文件 32 项测试全部通过；pnpm build：vue-tsc 类型检查与 Vite 生产构建通过", "通过"],
            ["生成可运行 Android 安装包", "universal 与 x86_64 调试 APK 已生成；包名 com.you.carcareappointment，minSdk 24（表 4-1、表 4-2）", "通过"],
            ["设计文档与报告完整", "产品设计文档、技术方案、概要设计、详细设计、课程设计报告及文档生成与校验脚本齐全", "通过"],
        ],
        [4.0, 10.4, 1.8],
        8.5,
    ),
    (
        "table",
        "成果交付清单",
        ["成果类别", "主要内容", "存放位置"],
        [
            ["课程设计报告", "按模板填写并扩展的六部分完整报告，含 5 幅设计图、14 张界面截图、数据表与测试结果", "docs/汽车保养预约APP课程设计报告.docx"],
            ["设计文档", "产品设计文档、技术方案、概要设计、详细设计", "docs/ 目录"],
            ["项目源码", "Vue 3 前端源码、Tauri 2 与 Android 工程、测试文件与构建配置", "src/、src-tauri/、配置文件"],
            ["Android 安装包", "universal 与 x86_64 调试 APK", "src-tauri/gen/android/app/build/outputs/apk/"],
            ["生成与校验脚本", "报告、概要设计、详细设计生成脚本、图表资源与结构测试", "scripts/ 目录"],
        ],
        [2.6, 8.2, 5.7],
        8.5,
    ),
]


SECTION_5 = [
    (
        "p",
        "通过本次“基于 Android 的移动端汽车保养预约 APP”课程设计，我完整经历了移动应用从需求分析、方案设计、"
        "编码实现、测试验证到 Android 打包和文档总结的全过程，对移动应用开发有了比课堂上更具体、更系统的认识。"
        "最大的体会是：一个课程设计项目能否顺利推进，很大程度上取决于前期是否把需求边界和核心流程想清楚。"
        "本项目在开始编码前先编写了产品设计文档和技术方案，把范围收敛到用户端 MVP，明确只做“选门店、选服务、"
        "选车辆、选时段、提交、查看、取消、改期”的闭环，把在线支付、商家端、消息推送等放入后续迭代。"
        "范围清晰之后，页面、数据表和业务规则都有了统一依据，开发过程中也减少了反复推翻设计的情况。",
    ),
    (
        "p",
        "在架构设计方面，分层思想和 Repository 抽象让我受益很多。页面只负责展示和交互，业务规则集中在 auth、"
        "vehicles、appointments、slots 等服务模块中，数据访问通过统一的 Repository 接口完成；Android/Tauri 环境使用 "
        "SQLite 持久化，浏览器和自动化测试使用 Mock 适配器。这样既保证了 Android 端离线可用，又让服务层测试"
        "不依赖真实设备或数据库即可快速运行。RepositoryFactory 根据运行环境自动选择适配器的设计也让我认识到，"
        "良好的抽象不仅能降低耦合，还能显著提升开发调试效率和代码的可测试性；如果后续需要接入真实后端，"
        "只需新增 HTTP 适配器，页面和业务层无需大改。",
    ),
    (
        "p",
        "业务规则实现是本次设计中思考最多、也最容易出错的部分。以预约为核心，我梳理了待确认、已确认、已完成、"
        "已取消四种状态，规定只有待确认和已确认可以取消或改期，已完成和已取消不可再修改；在创建和改期时，"
        "把同一门店、同一日期、同一开始时间且状态为待确认或已确认的预约视为占用。印象最深的是改期冲突校验："
        "如果不排除当前预约自身，把预约改到原日期原时段也会被误判为冲突，因此 Repository 的占用统计专门提供了 "
        "`excludeId` 参数。类似地，服务是否属于所选门店、车辆是否属于当前用户、日期是否早于今天、备注是否超过 200 字"
        "等校验都放在服务层完成，页面只负责展示友好提示。把这些规则集中起来并配套编写测试后，边界情况变得清晰可控，"
        "也让我体会到“把业务规则放在正确的位置”对系统可靠性的重要性。",
    ),
    (
        "p",
        "在界面与交互设计上，我第一次比较完整地按照移动端使用习惯组织页面结构。应用以底部三个 Tab 为主干，"
        "使用统一的顶部标题栏、状态徽标、空状态、确认弹窗和底部固定操作栏；预约流程拆成五步并配以进度指示，"
        "让用户始终知道当前处于哪一步；不可用时段置灰并标注“已约满”，比提交后再报错更直观；取消预约提供二次确认，"
        "避免误操作。Tailwind CSS 工具类配合 Vue 组件化开发，使页面样式和结构保持一致，修改成本也更低。"
        "同时，我也认识到移动端开发不仅是“把页面做出来”，还要考虑小屏布局、触控区域、加载与错误状态以及操作反馈，"
        "这些细节直接影响用户体验。",
    ),
    (
        "p",
        "在工程实践方面，本次设计让我熟悉了跨平台移动开发与 Android 打包流程。项目使用 Tauri 2 将 Vue 3 + TypeScript "
        "前端封装为 Android 应用，Android 端通过插件访问 SQLite；构建过程涉及前端 Vite 打包、Rust 编译、Gradle 构建和 "
        "Android SDK 配置，任何一层出现问题都会影响最终 APK 的生成。最终项目生成了 universal 和 x86_64 调试安装包，"
        "配置了 minSdk 24、targetSdk 36 和包名等参数。与原生 Java/Kotlin Android 开发相比，这种方案能够复用 Web 技术栈、"
        "开发迭代更快，但也要求我理解 WebView、插件桥接、权限与本地数据库路径等概念。通过排查构建与测试问题，"
        "我对“前端代码如何真正运行在 Android 设备上”有了更直观的理解。",
    ),
    (
        "p",
        "测试与规范方面，项目最终形成 9 个测试文件、32 项自动化测试，覆盖认证、车辆、预约、时段冲突、哈希工具以及"
        "登录、预约、预约详情、车辆编辑和个人中心等关键页面；`pnpm test` 全部通过，`pnpm build` 完成了 TypeScript 类型检查"
        "和生产构建。测试不仅在交付前给了我信心，也在开发过程中帮助我快速发现改期冲突、状态限制和表单校验等问题。"
        "此外，按照项目约定在每次改动后提交 Git commit、同步更新测试，并用脚本生成设计文档、图表和课程报告，"
        "再通过结构测试检查文档内容，让我体会到工程化规范对多人协作和长期维护的价值。",
    ),
    (
        "p",
        "当然，本次设计仍存在不足和可以继续完善的地方。当前交付的是调试签名 APK，正式发布还需配置 release keystore "
        "并进行真机兼容性测试；密码采用不加盐的 SHA-256 摘要，仅适用于课程设计场景，生产环境应使用加盐慢哈希并配合"
        "后端认证；预约状态中的“门店确认”和“服务完成”尚无商家端触发入口，目前通过演示数据展示；数据只保存在本机，"
        "不支持多设备同步。后续可以新增 HTTP Repository 接入后端服务，扩展商家管理端、技师与工位排班、在线支付、"
        "地图导航、消息提醒和评价体系，并补充端到端测试与正式签名发布流程。通过这次课程设计，我不仅巩固了 Vue、"
        "TypeScript、SQLite 与 Android 打包等知识，也提升了需求拆解、分层设计、测试意识和文档表达能力，这些经验对后续的"
        "毕业设计和实际项目开发都具有重要的参考价值。",
    ),
]


SECTION_6 = REFERENCES


SECTION_BLOCKS = {
    1: SECTION_1,
    3: SECTION_2,
    5: SECTION_3,
    7: SECTION_4,
    9: SECTION_5,
    11: SECTION_6,
}
