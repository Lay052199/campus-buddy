# 商学院江湖志界面改造 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 将校园搭子小程序现有现代浅绿界面改造成可预览的中式复古“商学院江湖志”界面。

**Architecture:** 保留现有 uni-app + Vue 3 页面与 mock 数据结构，集中修改全局设计令牌、公共组件和现有页面模板。首版只改变视觉和信息架构，不新增后端能力、支付、地图或实时消息依赖。

**Tech Stack:** uni-app, Vue 3, TypeScript, SCSS, uni-ui icons.

**Spec:** `docs/superpowers/specs/2026-10-22-campus-buddy-retro-ui-design.md`

## Global Constraints

- 所有古风入口使用“古风名 + 现代副标题”。
- 继续使用现有 mock 数据和页面路由。
- 兼容 H5 和微信小程序，不引入平台不支持的组件。
- 使用米白、黛青、朱砂红、古铜金和墨黑作为主视觉颜色。
- 页面首屏和底部导航必须在窄屏下不横向溢出。

### Task 1: 建立复古视觉令牌

**Files:**
- Modify: `src/styles/tokens.scss`
- Modify: `src/App.vue`

- [x] 更新 CSS 变量、页面背景、字体、按钮和基础容器规则，加入宣纸、黛青、朱砂红、古铜金和纸张阴影。
- [x] 保留现有通用类名，确保现有组件不因令牌变更失效。
- [x] 运行 H5 构建验证；类型检查受 Windows node_modules 权限阻断。

### Task 2: 重做公共导航和服务卡

**Files:**
- Modify: `src/components/BottomTabs.vue`
- Modify: `src/components/ServiceCard.vue`
- Modify: `src/components/StatusLabel.vue`

- [x] 将底部导航改为“江湖、百事、发帖、消息、名帖”，保留原路由和点击行为。
- [x] 将 ServiceCard 改成榜文卡结构，展示现代标题、地点/时间、发布者和印章状态。
- [x] 将 StatusLabel 的状态颜色统一到朱砂、竹青、古铜金和墨灰。
- [x] 通过 H5 预览验证公共组件。

### Task 3: 重做首页信息架构

**Files:**
- Modify: `src/pages/home/index.vue`
- Modify: `src/data/mock.ts` only if a display label needs a safe local alias

- [x] 将首页头部改为商学院身份、日期/节气和通知入口。
- [x] 增加搜索框、今日邸报、六组入口牌匾和精选榜文。
- [x] 使用现有 `openList`、`openDetail`、`openMessages`、`search` 行为，不改变路由契约。
- [x] 将入口映射为找东家、镖局、茶话会、找搭子、典当行和瓦市，并为每项添加现代副标题。
- [x] 通过 H5 预览检查首屏、入口点击和底部导航。

### Task 4: 统一内页视觉

**Files:**
- Modify: `src/pages/discover/index.vue`
- Modify: `src/pages/publish/index.vue`
- Modify: `src/pages/messages/index.vue`
- Modify: `src/pages/me/index.vue`
- Modify: `src/pages/service-list/index.vue`
- Modify: `src/pages/service-detail/index.vue`

- [x] 统一页面头部、搜索、筛选、表单、消息项、个人资料和详情页为宣纸/榜文/印章样式。
- [x] 保留现有交互和 mock 数据，避免大范围修改业务逻辑。
- [x] `build:h5` 构建通过；`type-check` 受 Windows node_modules 权限阻断。
- [x] 启动 H5 服务，检查移动宽度下无溢出、文字不遮挡、列表卡片不变形。
