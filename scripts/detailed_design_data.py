"""Typed class-model and user-interface data for the detailed-design document."""

from __future__ import annotations


def entity(name, attributes, stereotype="实体类", readonly=("id", "createdAt")):
    methods = []
    attribute_lines = []
    for attr_name, attr_type in attributes:
        optional = attr_type.endswith("?")
        base_type = attr_type.rstrip("?")
        suffix = attr_name[0].upper() + attr_name[1:]
        attribute_lines.append(f"- {attr_name}{'?' if optional else ''}: {base_type}")
        methods.append(f"+ get{suffix}(): {base_type}{' | undefined' if optional else ''}")
        if attr_name not in readonly:
            methods.append(f"+ set{suffix}(value{'?' if optional else ''}: {base_type}): void")
    return {
        "name": name,
        "stereotype": stereotype,
        "attributes": attribute_lines,
        "methods": methods,
    }


def model(name, stereotype, attributes, methods):
    return {"name": name, "stereotype": stereotype, "attributes": attributes, "methods": methods}


USER = entity("User", [("id", "number"), ("phone", "string"), ("nickname", "string"), ("createdAt", "string")])
USER_RECORD = entity("UserRecord", [("passwordHash", "string")], readonly=())
VEHICLE = entity("Vehicle", [
    ("id", "number"), ("userId", "number"), ("brand", "string"), ("model", "string"),
    ("plateNo", "string"), ("mileage", "number"), ("createdAt", "string"),
])
STORE = entity("Store", [
    ("id", "number"), ("name", "string"), ("address", "string"), ("phone", "string"),
    ("businessHours", "string"), ("description", "string"),
])
SERVICE = entity("Service", [
    ("id", "number"), ("name", "string"), ("category", "string"), ("price", "number"),
    ("durationMin", "number"), ("description", "string"),
])
APPOINTMENT = entity("Appointment", [
    ("id", "number"), ("userId", "number"), ("vehicleId", "number"), ("storeId", "number"),
    ("serviceId", "number"), ("date", "string"), ("startTime", "string"), ("endTime", "string"),
    ("status", "AppointmentStatus"), ("remark", "string"), ("createdAt", "string"),
])
TIME_SLOT = entity("TimeSlot", [("startTime", "string"), ("endTime", "string")], "值对象", readonly=("startTime", "endTime"))
SLOT_AVAILABILITY = entity("SlotAvailability", [("available", "boolean")], "值对象", readonly=("available",))
APPOINTMENT_STATUS = model("AppointmentStatus", "枚举", [
    '+ pending = "pending"', '+ confirmed = "confirmed"', '+ completed = "completed"', '+ cancelled = "cancelled"',
], ["+ canModify(): boolean"])

REGISTER_INPUT = entity("RegisterInput", [("phone", "string"), ("password", "string"), ("nickname", "string?")], "DTO", readonly=())
LOGIN_INPUT = entity("LoginInput", [("phone", "string"), ("password", "string")], "DTO", readonly=())
VEHICLE_INPUT = entity("VehicleInput", [("brand", "string"), ("model", "string"), ("plateNo", "string"), ("mileage", "number")], "DTO", readonly=())
APPOINTMENT_INPUT = entity("AppointmentInput", [
    ("vehicleId", "number"), ("storeId", "number"), ("serviceId", "number"),
    ("date", "string"), ("startTime", "string"), ("remark", "string?"),
], "DTO", readonly=())
RESCHEDULE_INPUT = entity("RescheduleInput", [("date", "string"), ("startTime", "string")], "DTO", readonly=())

AUTH_STORE = model("AuthStore", "Pinia 状态类", [
    "- user: User | null", "- initialized: boolean", "+ isLoggedIn: boolean",
], [
    "+ restore(): Promise<void>", "+ login(input: LoginInput): Promise<void>",
    "+ register(input: RegisterInput): Promise<void>", "+ logout(): Promise<void>",
])
BOOKING_STORE = model("BookingStore", "Pinia 状态类", [
    "- storeId: number | null", "- serviceId: number | null", "- vehicleId: number | null",
    "- date: string", "- startTime: string", "- remark: string",
], ["+ reset(): void"])

AUTH_SERVICE = model("AuthService", "业务服务类", ["- repos: Repositories", "- phonePattern: RegExp"], [
    "+ constructor(repos: Repositories)", "+ validatePhone(phone: string): string",
    "+ registerUser(input: RegisterInput): Promise<User>", "+ loginUser(input: LoginInput): Promise<User>",
    "+ restoreSession(): Promise<User | null>", "+ logoutUser(): Promise<void>",
    "- toPublicUser(record: UserRecord): User",
])
VEHICLE_SERVICE = model("VehicleService", "业务服务类", ["- repos: Repositories"], [
    "+ constructor(repos: Repositories)", "+ validateVehicleInput(input: VehicleInput): VehicleInput",
    "+ listVehicles(userId: number): Promise<Vehicle[]>",
    "+ createVehicle(userId: number, input: VehicleInput): Promise<Vehicle>",
    "+ updateVehicle(userId: number, vehicleId: number, input: VehicleInput): Promise<Vehicle>",
    "+ deleteVehicle(userId: number, vehicleId: number): Promise<void>",
])
STORE_CATALOG_SERVICE = model("StoreCatalogService", "业务服务类", ["- repos: Repositories"], [
    "+ constructor(repos: Repositories)", "+ listStores(): Promise<Store[]>",
    "+ getStoreDetail(id: number): Promise<Store | null>",
    "+ listStoreServices(storeId: number): Promise<Service[]>",
    "+ offersService(storeId: number, serviceId: number): Promise<boolean>",
])
SERVICE_CATALOG_SERVICE = model("ServiceCatalogService", "业务服务类", ["- repos: Repositories"], [
    "+ constructor(repos: Repositories)", "+ listServices(): Promise<Service[]>",
    "+ getServiceDetail(id: number): Promise<Service | null>",
])
APPOINTMENT_SERVICE = model("AppointmentService", "业务服务类", [
    "- repos: Repositories", "- slotService: SlotService", '+ STATUS_LABELS: Record<AppointmentStatus, string>',
], [
    "+ constructor(repos: Repositories, slotService: SlotService)",
    "+ canModifyAppointment(status: AppointmentStatus): boolean",
    "+ listAvailableSlots(storeId: number, date: string, excludeAppointmentId?: number): Promise<SlotAvailability[]>",
    "+ createAppointment(userId: number, input: AppointmentInput): Promise<Appointment>",
    "+ listAppointments(userId: number): Promise<Appointment[]>",
    "+ getAppointmentDetail(userId: number, appointmentId: number): Promise<Appointment | null>",
    "+ cancelAppointment(userId: number, appointmentId: number): Promise<Appointment>",
    "+ rescheduleAppointment(userId: number, appointmentId: number, input: RescheduleInput): Promise<Appointment>",
    "- validateDate(date: string): void", "- validateRemark(remark?: string): string",
    "- ensureNoConflict(storeId: number, date: string, startTime: string, excludeId?: number): Promise<void>",
])
SLOT_SERVICE = model("SlotService", "业务服务类", ['+ SLOT_DURATION_MIN: number = 120', "- DEFAULT_SLOTS: TimeSlot[]"], [
    "+ generateSlots(businessHours: string): TimeSlot[]", "- parseTime(value: string): number | null",
    "- formatTime(minutes: number): string",
])

USER_REPOSITORY = model("UserRepository", "数据访问接口", [], [
    "+ findByPhone(phone: string): Promise<UserRecord | null>",
    "+ findById(id: number): Promise<UserRecord | null>",
    "+ create(input: Omit<UserRecord, \"id\">): Promise<UserRecord>",
])
VEHICLE_REPOSITORY = model("VehicleRepository", "数据访问接口", [], [
    "+ listByUser(userId: number): Promise<Vehicle[]>", "+ findById(id: number): Promise<Vehicle | null>",
    '+ create(input: Omit<Vehicle, "id">): Promise<Vehicle>',
    "+ update(id: number, input: VehicleInput): Promise<Vehicle>", "+ remove(id: number): Promise<void>",
])
STORE_REPOSITORY = model("StoreRepository", "数据访问接口", [], [
    "+ list(): Promise<Store[]>", "+ findById(id: number): Promise<Store | null>",
    "+ listServices(storeId: number): Promise<Service[]>",
    "+ offersService(storeId: number, serviceId: number): Promise<boolean>",
])
SERVICE_REPOSITORY = model("ServiceRepository", "数据访问接口", [], [
    "+ list(): Promise<Service[]>", "+ findById(id: number): Promise<Service | null>",
])
APPOINTMENT_REPOSITORY = model("AppointmentRepository", "数据访问接口", [], [
    "+ listByUser(userId: number): Promise<Appointment[]>", "+ findById(id: number): Promise<Appointment | null>",
    '+ create(input: Omit<Appointment, "id">): Promise<Appointment>',
    "+ updateStatus(id: number, status: AppointmentStatus): Promise<void>",
    "+ reschedule(id: number, date: string, startTime: string, endTime: string): Promise<void>",
    "+ countActiveAtSlot(storeId: number, date: string, startTime: string, excludeId?: number): Promise<number>",
])
SESSION_REPOSITORY = model("SessionRepository", "数据访问接口", [], [
    "+ getUserId(): Promise<number | null>", "+ setUserId(userId: number | null): Promise<void>",
])

SQLITE_ADAPTER = model("SqliteRepositoryAdapter", "数据访问适配器", ["- db: Database", "- session: SessionRepository"], [
    "+ createSqliteRepositories(session?: SessionRepository): Promise<Repositories>",
    "- seedDatabase(db: Database): Promise<void>", "- countRows(db: Database, table: string): Promise<number>",
    "- mapUser(row: UserRow): UserRecord", "- mapVehicle(row: VehicleRow): Vehicle",
    "- mapStore(row: StoreRow): Store", "- mapService(row: ServiceRow): Service",
    "- mapAppointment(row: AppointmentRow): Appointment",
])
MOCK_ADAPTER = model("MockRepositoryAdapter", "数据访问适配器", [
    "- state: MockState", "- persistKey?: string", "- session: SessionRepository",
], [
    "+ createMockRepositories(options?: MockOptions): Repositories",
    "+ createMemorySession(): SessionRepository", "+ createLocalStorageSession(key?: string): SessionRepository",
    "- createSeedState(seed: boolean): MockState", "- loadState(persistKey?: string): MockState | null",
    "- persist(): void", "- clone<T>(value: T): T",
])
REPOSITORY_FACTORY = model("RepositoryFactory", "工厂类", ["- current: Repositories | null"], [
    "+ isTauriRuntime(): boolean", "+ initRepositories(): Promise<Repositories>",
    "+ getRepositories(): Repositories", "+ setRepositories(repositories: Repositories | null): void",
])
REPOSITORIES = model("Repositories", "数据访问上下文", [
    "+ users: UserRepository", "+ vehicles: VehicleRepository", "+ stores: StoreRepository",
    "+ services: ServiceRepository", "+ appointments: AppointmentRepository", "+ session: SessionRepository",
], [])

CLASS_GROUPS = [
    ("核心实体类图（一）", [USER, VEHICLE, STORE, SERVICE], "User 与 Vehicle、Store 与 Service 为独立实体；类名采用 PascalCase，属性采用 camelCase。"),
    ("核心实体类图（二）", [USER_RECORD, APPOINTMENT_STATUS, TIME_SLOT, SLOT_AVAILABILITY], "UserRecord 继承 User；SlotAvailability 继承 TimeSlot；Appointment.status 使用 AppointmentStatus 枚举。"),
    ("预约实体完整类图", [APPOINTMENT], "Appointment 通过 userId、vehicleId、storeId、serviceId 与四个实体关联。"),
    ("输入 DTO 完整类图（一）", [REGISTER_INPUT, LOGIN_INPUT, VEHICLE_INPUT], "DTO 仅用于服务方法输入，字段后的 ? 表示可选参数。"),
    ("输入 DTO 完整类图（二）", [APPOINTMENT_INPUT, RESCHEDULE_INPUT], "AppointmentInput 用于创建预约，RescheduleInput 用于预约改期。"),
    ("状态管理类完整类图", [AUTH_STORE, BOOKING_STORE], "AuthStore 依赖 AuthService；BookingStore 保存 AppointmentService 所需的预约草稿。"),
    ("认证与车辆服务类图", [AUTH_SERVICE, VEHICLE_SERVICE], "服务类通过构造注入 Repositories，方法返回 Promise 以表达异步数据访问。"),
    ("门店、服务与时段服务类图", [STORE_CATALOG_SERVICE, SERVICE_CATALOG_SERVICE, SLOT_SERVICE], "SlotService 被 AppointmentService 调用，负责营业时间解析与固定时段生成。"),
    ("预约服务完整类图", [APPOINTMENT_SERVICE], "AppointmentService 是预约用例的核心，封装创建、冲突校验、取消与改期。"),
    ["数据访问接口类图（一）", [USER_REPOSITORY, VEHICLE_REPOSITORY, STORE_REPOSITORY], "Repository 接口只声明数据访问方法，不包含业务规则。"],
    ["数据访问接口类图（二）", [SERVICE_REPOSITORY, APPOINTMENT_REPOSITORY, SESSION_REPOSITORY], "countActiveAtSlot 返回有效预约数量，excludeId 用于改期时排除自身。"],
    ("数据访问适配器类图", [SQLITE_ADAPTER, MOCK_ADAPTER], "两个适配器实现同一组 Repository 接口，分别面向 Tauri SQLite 和浏览器 Mock 环境。"),
    ("数据访问工厂与上下文类图", [REPOSITORY_FACTORY, REPOSITORIES], "RepositoryFactory 创建并缓存 Repositories；业务服务依赖 Repositories 上下文。"),
]

ALL_CLASSES = [cls for _, classes, _ in CLASS_GROUPS for cls in classes]

SHARED_COMPONENTS = [
    ("AppHeader", "title: string；showBack?: boolean；right 插槽", "页面顶部标题、返回及右侧操作"),
    ("TabBar", "tabs: TabItem[]；route: RouteLocationNormalized", "首页 / 预约 / 我的底部导航"),
    ("EmptyState", "title: string；description?: string；default 插槽", "空列表、数据不存在及空状态操作"),
    ("StatusBadge", "status: AppointmentStatus", "以统一颜色和文案显示预约状态"),
    ("ConfirmDialog", "open: boolean；title: string；message?: string；danger?: boolean", "删除车辆、取消预约、退出登录二次确认"),
    ("TabLayout", "RouterView；TabBar", "为底部导航页面提供固定布局和安全区间距"),
]

PAGE_SPECS = [
    {
        "name": "LoginPage", "title": "登录页", "route": "/login",
        "purpose": "输入手机号和密码完成登录，支持演示账号填充与注册入口。",
        "blocks": [("title", "汽车保养预约", "选门店、选服务，在线预约更省心"), ("input", "手机号", "13800138000"), ("input", "密码", "••••••"), ("button", "登录"), ("link", "还没有账号？  立即注册"), ("notice", "演示账号：13800138000 / 123456")],
        "components": [("phoneInput", "input[type=tel]", "手机号，maxlength=11"), ("passwordInput", "input[type=password]", "登录密码"), ("loginButton", "button[submit]", "提交登录，加载时禁用"), ("registerLink", "RouterLink", "跳转 /register"), ("demoFillButton", "button", "填充演示账号"), ("errorMessage", "p", "显示登录校验错误")],
    },
    {
        "name": "RegisterPage", "title": "注册页", "route": "/register",
        "purpose": "完成手机号、昵称和密码注册，校验两次密码一致。",
        "blocks": [("title", "注册账号", "注册后即可预约门店保养服务"), ("input", "手机号", "请输入 11 位手机号"), ("input", "昵称（选填）", "不填将自动生成"), ("input", "密码", "至少 6 位"), ("input", "确认密码", "请再次输入密码"), ("button", "注册并登录"), ("link", "已有账号？  返回登录")],
        "components": [("phoneInput", "input[type=tel]", "注册手机号"), ("nicknameInput", "input[text]", "选填昵称，maxlength=20"), ("passwordInput", "input[type=password]", "至少 6 位密码"), ("confirmPasswordInput", "input[type=password]", "确认密码"), ("registerButton", "button[submit]", "注册并自动登录"), ("loginLink", "RouterLink", "返回 /login")],
    },
    {
        "name": "HomePage", "title": "首页", "route": "/",
        "purpose": "展示快捷预约、车辆入口、服务分类和推荐门店。",
        "blocks": [("hero", "你好，车主", "今天也要好好养车"), ("chips", "服务分类", "常规保养  深度保养  检查"), ("card", "推荐门店", ["悦养车·中关村店", "营业时间 09:00-18:00"], ["查看"]), ("card", "推荐门店", ["驰加汽车服务·五道口店", "营业时间 09:00-19:00"], ["查看"]), ("tabbar", "首页")],
        "components": [("bookingShortcut", "RouterLink", "进入 /booking"), ("vehicleShortcut", "RouterLink", "进入 /vehicles"), ("categoryList", "div.grid", "服务分类快捷筛选"), ("storeRecommendList", "section", "最多展示 3 家门店"), ("allServicesLink", "RouterLink", "进入 /services"), ("TabBar", "共享组件", "底部主导航")],
    },
    {
        "name": "StoreListPage", "title": "门店列表页", "route": "/stores",
        "purpose": "展示营业门店，支持查看详情或直接进入预约。",
        "blocks": [("header", "门店列表"), ("card", "悦养车·中关村店", ["北京市海淀区中关村大街 1 号", "09:00-18:00 · 营业中"], ["门店详情", "去预约"]), ("card", "驰加汽车服务·五道口店", ["北京市海淀区成府路 28 号", "09:00-19:00 · 营业中"], ["门店详情", "去预约"]), ("card", "车享家·朝阳门店", ["北京市朝阳区朝阳门外大街 12 号", "08:30-18:30 · 营业中"], ["门店详情", "去预约"])],
        "components": [("AppHeader", "共享组件", "标题与返回"), ("storeList", "div.space-y-3", "门店卡片列表"), ("storeDetailLink", "RouterLink", "进入 /stores/:id"), ("bookingLink", "RouterLink", "携带 storeId 进入预约"), ("loadingText", "p", "加载状态提示")],
    },
    {
        "name": "StoreDetailPage", "title": "门店详情页", "route": "/stores/:id",
        "purpose": "展示门店资料及其可预约服务。",
        "blocks": [("header", "门店详情"), ("card", "悦养车·中关村店", ["地址：北京市海淀区中关村大街 1 号", "电话：010-88886666", "营业时间：09:00-18:00"], ["预约本店服务"]), ("card", "可预约服务：常规小保养", ["常规保养 · 约 60 分钟 · ¥299", "更换机油、机滤并进行基础检查"], ["预约此服务"]), ("card", "可预约服务：空调系统养护", ["深度保养 · 约 90 分钟 · ¥399"], ["预约此服务"])],
        "components": [("AppHeader", "共享组件", "页面导航"), ("storeInfoSection", "section", "门店地址、电话和营业时间"), ("storePhoneLink", "a[href=tel:]", "拨打门店电话"), ("storeServiceList", "section", "门店可提供服务"), ("serviceBookingLink", "RouterLink", "携带 storeId、serviceId 预约"), ("EmptyState", "共享组件", "门店不存在时显示")],
    },
    {
        "name": "ServiceListPage", "title": "服务项目页", "route": "/services",
        "purpose": "按门店和服务分类组合筛选服务项目。",
        "blocks": [("header", "服务项目"), ("select", "按门店筛选", "全部门店"), ("chips", "服务分类", "全部  常规保养  深度保养  检查"), ("card", "常规小保养", ["常规保养 · 约 60 分钟", "更换机油、机滤并进行基础检查", "¥299"], []), ("card", "刹车系统检查", ["安全检查 · 约 45 分钟", "检查刹车片、刹车盘与制动液", "¥99"], [])],
        "components": [("storeFilter", "select", "门店筛选，默认 all"), ("categoryFilter", "button 组", "分类单选筛选"), ("serviceList", "div", "筛选后的服务列表"), ("serviceDetailLink", "RouterLink", "进入 /services/:id"), ("EmptyState", "共享组件", "无匹配服务时显示")],
    },
    {
        "name": "ServiceDetailPage", "title": "服务详情页", "route": "/services/:id",
        "purpose": "展示服务价格、工时、说明以及可提供该服务的门店。",
        "blocks": [("header", "服务详情"), ("card", "常规小保养", ["常规保养", "¥299 · 预计 60 分钟", "更换机油、机滤，检查轮胎、灯光和油液"], []), ("card", "可选门店：悦养车·中关村店", ["北京市海淀区中关村大街 1 号", "营业时间 09:00-18:00"], ["预约此门店"]), ("card", "可选门店：驰加汽车服务", ["北京市海淀区成府路 28 号"], ["预约此门店"])],
        "components": [("AppHeader", "共享组件", "页面导航"), ("serviceInfoSection", "section", "服务分类、价格、工时和说明"), ("availableStoreList", "section", "提供服务关联校验后的门店"), ("storeBookingLink", "RouterLink", "携带门店和服务参数预约"), ("EmptyState", "共享组件", "服务不存在时显示")],
    },
    {
        "name": "AppointmentListPage", "title": "我的预约页", "route": "/appointments",
        "purpose": "按状态筛选并查看当前用户的预约记录。",
        "blocks": [("title", "我的预约", "按状态筛选预约记录"), ("chips", "状态", "全部  待确认  已确认  已完成  已取消"), ("card", "悦养车·中关村店  [待确认]", ["常规小保养", "12 月 28 日 09:00-11:00", "车辆：大众朗逸 · 京A12345"], []), ("card", "驰加汽车服务  [已完成]", ["刹车系统检查", "12 月 20 日 14:00-16:00", "车辆：大众朗逸 · 京A12345"], []), ("tabbar", "预约")],
        "components": [("statusFilter", "button 组", "all / pending / confirmed / completed / cancelled"), ("appointmentList", "div", "当前用户预约列表"), ("StatusBadge", "共享组件", "显示预约状态"), ("appointmentDetailLink", "RouterLink", "进入 /appointments/:id"), ("EmptyState", "共享组件", "无预约时提供去预约入口"), ("TabBar", "共享组件", "底部主导航")],
    },
    {
        "name": "AppointmentDetailPage", "title": "预约详情页", "route": "/appointments/:id",
        "purpose": "展示预约完整信息，并对可修改状态提供取消和改期操作。",
        "blocks": [("header", "预约详情"), ("notice", "预约提交成功，门店确认后会更新预约状态。"), ("card", "常规小保养  [待确认]", ["常规保养 · 约 60 分钟", "服务价格：¥299"], []), ("card", "预约信息", ["门店：悦养车·中关村店", "车辆：大众朗逸（京A12345）", "时间：12 月 28 日 09:00-11:00", "备注：车辆有轻微异响"], []), ("buttons", "改期", "取消预约")],
        "components": [("StatusBadge", "共享组件", "预约状态及提示"), ("appointmentInfoSection", "section / dl", "门店、车辆、时间和备注"), ("rescheduleButton", "button", "打开改期弹窗"), ("cancelButton", "button[danger]", "打开取消确认框"), ("ConfirmDialog", "共享组件", "确认取消预约"), ("messageText / errorText", "p", "操作结果反馈")],
    },
    {
        "name": "AppointmentRescheduleDialog", "title": "预约改期弹窗", "route": "/appointments/:id（改期弹窗）",
        "purpose": "重新选择日期和可用时段，改期冲突校验时排除当前预约。",
        "blocks": [("header", "修改预约时间"), ("notice", "门店：悦养车·中关村店"), ("chips", "选择新的日期", "今天  明天  周六  周日"), ("slots", "09:00-11:00", "11:00-13:00", "14:00-16:00", "16:00-18:00"), ("buttons", "取消", "确认改期")],
        "components": [("rescheduleDialog", "div[role=dialog]", "底部弹层，aria-modal=true"), ("rescheduleDateOptions", "button 横向列表", "选择新日期并重新查询时段"), ("rescheduleSlotOptions", "button 网格", "不可用时禁用，排除当前预约占用"), ("confirmRescheduleButton", "button[submit]", "未选时段时提示，保存时禁用"), ("closeRescheduleButton", "button", "关闭弹窗，保存中禁止关闭"), ("rescheduleErrorText", "p", "显示改期校验错误")],
    },
    {
        "name": "VehicleListPage", "title": "我的车辆页", "route": "/vehicles",
        "purpose": "查看当前用户车辆，进入新增、编辑或删除流程。",
        "blocks": [("header", "我的车辆  +"), ("card", "大众朗逸  京A12345", ["当前里程：32000 km"], ["编辑", "删除"]), ("card", "丰田卡罗拉  京B67890", ["当前里程：18500 km"], ["编辑", "删除"]), ("notice", "删除车辆前由 ConfirmDialog 进行二次确认")],
        "components": [("AppHeader", "共享组件", "right 插槽放置新增按钮"), ("addVehicleLink", "RouterLink", "进入 /vehicles/new"), ("vehicleList", "div", "当前用户车辆列表"), ("editVehicleLink", "RouterLink", "进入 /vehicles/:id/edit"), ("deleteVehicleButton", "button[danger]", "设置 deletingId"), ("ConfirmDialog", "共享组件", "确认删除车辆"), ("EmptyState", "共享组件", "无车辆时显示新增入口")],
    },
    {
        "name": "VehicleEditPage", "title": "车辆编辑页", "route": "/vehicles/new、/vehicles/:id/edit",
        "purpose": "新增或编辑车辆，校验必填项和非负整数里程。",
        "blocks": [("header", "添加 / 编辑车辆"), ("input", "车辆品牌", "大众"), ("input", "车辆型号", "朗逸"), ("input", "车牌号", "京A12345"), ("input", "当前里程（km）", "32000"), ("button", "保存")],
        "components": [("brandInput", "input[text]", "品牌，maxlength=20"), ("modelInput", "input[text]", "车型，maxlength=30"), ("plateNoInput", "input[text]", "车牌号，自动大写"), ("mileageInput", "input[number]", "min=0，step=1"), ("saveVehicleButton", "button[submit]", "新增或更新车辆"), ("errorMessage", "p", "显示校验与保存错误")],
    },
    {
        "name": "ProfilePage", "title": "个人中心页", "route": "/profile",
        "purpose": "展示用户资料、业务入口和退出登录操作。",
        "blocks": [("profile", "车", "车主用户", "13800138000"), ("menu", "我的车辆", "我的预约", "服务项目", "门店列表"), ("card", "关于", ["汽车保养预约 APP · 课程设计演示版本", "数据保存在本机，仅用于展示预约流程"], []), ("button", "退出登录"), ("tabbar", "我的")],
        "components": [("userAvatar", "div", "显示昵称首字符"), ("userInfo", "header", "昵称和手机号"), ("profileMenu", "RouterLink 组", "车辆、预约、服务和门店入口"), ("logoutButton", "button[danger]", "打开退出确认框"), ("ConfirmDialog", "共享组件", "确认退出登录"), ("TabBar", "共享组件", "底部主导航")],
    },
]

BOOKING_STEPS = [
    ("步骤 1：选择门店", [("header", "预约保养"), ("stepper", "1 门店  2 服务  3 车辆  4 时间  5 确认"), ("card", "悦养车·中关村店  [已选择]", ["北京市海淀区中关村大街 1 号", "营业时间 09:00-18:00"], []), ("card", "驰加汽车服务·五道口店", ["北京市海淀区成府路 28 号"], []), ("button", "下一步")]),
    ("步骤 2：选择服务", [("header", "预约保养"), ("stepper", "1 门店  2 服务  3 车辆  4 时间  5 确认"), ("card", "常规小保养  [已选择]", ["常规保养 · 约 60 分钟 · ¥299"], []), ("card", "空调系统养护", ["深度保养 · 约 90 分钟 · ¥399"], []), ("buttons", "上一步", "下一步")]),
    ("步骤 3：选择车辆", [("header", "预约保养"), ("stepper", "1 门店  2 服务  3 车辆  4 时间  5 确认"), ("link", "请选择预约车辆                 + 添加车辆"), ("card", "大众朗逸  [已选择]", ["京A12345 · 当前里程 32000 km"], []), ("card", "丰田卡罗拉", ["京B67890 · 当前里程 18500 km"], []), ("buttons", "上一步", "下一步")]),
    ("步骤 4：选择时间", [("header", "预约保养"), ("stepper", "1 门店  2 服务  3 车辆  4 时间  5 确认"), ("chips", "预约日期", "今天  明天  周六  周日"), ("slots", "09:00-11:00", "11:00-13:00", "14:00-16:00", "16:00-18:00"), ("buttons", "上一步", "下一步")]),
    ("步骤 5：确认提交", [("header", "预约保养"), ("stepper", "1 门店  2 服务  3 车辆  4 时间  5 确认"), ("card", "确认预约信息", ["门店：悦养车·中关村店", "服务：常规小保养（¥299）", "车辆：大众朗逸（京A12345）", "时间：12 月 28 日 09:00-11:00"], []), ("textarea", "备注（选填）", "例如：车辆有异响、需要提前联系等"), ("buttons", "上一步", "提交预约")]),
]

BOOKING_COMPONENTS = [
    ("stepIndicator", "div + span", "显示门店、服务、车辆、时间、确认五步进度"),
    ("storeOptionList / serviceOptionList", "button 列表", "单选门店和服务，选中项使用蓝色边框"),
    ("vehicleOptionList / addVehicleLink", "button 列表 / RouterLink", "选择车辆或跳转新增车辆"),
    ("dateOptionList", "button 横向列表", "选择未来 7 天日期并触发时段查询"),
    ("slotOptionList", "button 网格", "显示固定时段，不可用时禁用并标记已约满"),
    ("remarkInput", "textarea", "选填备注，maxlength=200"),
    ("prevStepButton / nextStepButton", "button", "步骤校验、返回及最终提交"),
    ("BookingStore", "Pinia 状态类", "保存五步预约草稿，提交成功后 reset"),
]
