# 山水长卷中式复古 UI 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 将校园搭子现有原型统一为参考图风格的中式复古校园服务界面，并保留全部本地演示流程。

**Architecture:** 使用一张真实山水长卷作为全局场景背景，使用 SCSS 令牌控制纸张、黛青、朱砂和古铜色；复用现有页面与组件，通过统一类名和局部样式完成换肤，不改变路由与 mock 数据。

**Tech Stack:** uni-app, Vue 3, TypeScript, SCSS, H5/微信小程序。

**Spec:** `docs/superpowers/specs/2026-10-24-campus-buddy-jiangnan-background-ui-design.md`

## Global Constraints

- 继续使用现有 `uni-app + Vue 3 + TypeScript + SCSS`。
- 继续使用本地 mock 数据和当前页面路由。
- 背景资源必须来自 `src/static/jiangnan-bg.png`。
- 不引入后端、支付、真实认证、实时消息或新依赖。

---

### Task 1: 接入山水背景与全局令牌

**Files:**
- Create: `src/static/jiangnan-bg.png`
- Modify: `src/styles/tokens.scss`
- Modify: `src/App.vue`
- Modify: `src/pages.json`

- [x] 复制用户提供的背景图到静态资源目录。
- [x] 统一页面背景、纸张表面、边框、阴影、按钮和文字令牌。
- [x] 让导航栏与全局页面背景同步到宣纸色。

### Task 2: 统一可复用组件

**Files:**
- Modify: `src/components/BottomTabs.vue`
- Modify: `src/components/HomeBack.vue`
- Modify: `src/components/ServiceCard.vue`
- Modify: `src/components/StatusLabel.vue`

- [x] 将底部导航、返回控件、榜文卡和状态标签换成纸张/印章/木牌视觉。
- [x] 保留现有 props、事件和路由行为。

### Task 3: 重做首页入口语义

**Files:**
- Modify: `src/pages/home/index.vue`

- [x] 使用参考图的山水留白作为首页首屏层次。
- [x] 将八方入口改成牌匾式功能键，并为典当行、镖局、瓦市、茶话会设置业务器物字样。
- [x] 保留搜索、本日热帖、今日好物和底部导航的演示动作。

### Task 4: 统一业务页与个人页

**Files:**
- Modify: `src/pages/discover/index.vue`
- Modify: `src/pages/service-list/index.vue`
- Modify: `src/pages/service-detail/index.vue`
- Modify: `src/pages/publish/index.vue`
- Modify: `src/pages/messages/index.vue`
- Modify: `src/pages/me/index.vue`

- [x] 将分类、筛选、详情、表单、消息和名帖表面统一为榜文纸张组件风格。
- [x] 保留现有字段、演示提示和交互逻辑。

### Task 5: 生成可复用提示词并验证

**Files:**
- Create: `docs/jiangnan-retro-ui-codex-prompt.md`

- [x] 写出可直接复制给 Codex 的视觉、工程、组件、禁止项和验收提示词。
- [x] 执行 H5 与微信小程序构建，确认无编译回归。
