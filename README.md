# 汽车保养预约 APP

基于 **Tauri 2 + Vue 3 + TypeScript + TailwindCSS** 的 Android 移动端汽车保养预约应用（MVP，课程设计）。

## 功能概览

- **登录/注册**：手机号注册登录、登录态保持、路由守卫（内置演示账号 `13800138000` / `123456`）
- **首页**：服务分类入口、推荐门店、快捷预约
- **门店**：多门店列表、门店详情、门店服务项目
- **服务项目**：按门店与分类筛选、服务详情
- **预约流程**：选择门店 → 服务 → 车辆 → 日期时段 → 确认提交
- **我的预约**：按状态筛选、预约详情、取消预约、改期（含时段冲突校验）
- **我的车辆**：添加、编辑、删除车辆
- **个人中心**：用户信息、退出登录
- **数据存储**：Tauri/Android 环境使用 SQLite，浏览器预览使用 localStorage 模拟数据

## 技术栈

- Tauri 2 + Vue 3 + TypeScript + Vite
- TailwindCSS 4
- Vue Router + Pinia
- `@tauri-apps/plugin-sql`（SQLite）
- Vitest + `@vue/test-utils` + happy-dom

## 开发与运行

```bash
# 安装依赖
pnpm install

# 浏览器预览（使用 localStorage 模拟数据）
pnpm dev

# Android 调试
pnpm tauri android dev

# Android 构建 APK
pnpm tauri android build --apk
```

## 测试与验证

```bash
# 运行全部测试
pnpm test

# 类型检查 + 前端构建
pnpm build
```

## 文档

- `docs/产品设计文档.md`：产品定位、MVP 范围、功能模块与验收标准
- `docs/技术方案.md`：技术选型、分层架构、数据层设计与开发里程碑
