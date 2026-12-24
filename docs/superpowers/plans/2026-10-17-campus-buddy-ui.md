# 校园搭子移动端界面原型实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a navigable WeChat mini-program front-end prototype for the seven campus-service views, using local sample data and simulated user actions.

**Architecture:** Use uni-app pages for the five primary tabs and secondary service-list/detail views. Keep repeated navigation, service cards, status labels, and visual tokens in shared components; keep all prototype content in local mock data so no backend is implied.

**Tech Stack:** Proposed: uni-app, Vue 3, TypeScript, and SCSS, targeting the WeChat mini-program. This matches the direction recorded in `PROJECT_CONTEXT.md`, but remains subject to user approval before scaffolding.

**Spec:** `docs/superpowers/specs/2026-10-17-campus-buddy-design.md`

## Global Constraints

- Use the visual direction recorded in `PROJECT_CONTEXT.md`: light surfaces, green as the primary color, orange for offers and prices, and a clean, trustworthy campus-services feel.
- Use the five-tab navigation labels：首页、发现、发布、消息、我的.
- Cover the five service groups in the approved product specification: 优惠团购、兼职招聘、校园互助、校园资讯与办事指南、失物招领与二手闲置.
- Keep the prototype front-end only. Do not add authentication, backend APIs, payment, settlement, real messaging, or cloud resources.
- Label sample identities and content as prototype data; never imply that a person, merchant, job, notice, or transaction has been verified.
- Use stable mobile layouts and make long Chinese titles wrap without overlapping actions or status labels.
- Keep the specified pending decisions in the product spec open; do not silently choose authentication, moderation, privacy, or real transaction policies.

---

## Proposed File Structure

- `src/main.ts`: Vue application entry.
- `src/App.vue`: global application shell and shared page lifecycle setup.
- `src/pages.json`: mini-program page routes and native tab configuration.
- `src/manifest.json`: uni-app target configuration.
- `src/styles/tokens.scss`: colors, spacing, typography, borders, and shared page surfaces.
- `src/components/BottomTabs.vue`: five-item primary navigation.
- `src/components/ServiceCard.vue`: reusable service summary for list and home sections.
- `src/components/StatusLabel.vue`: content and participation status display.
- `src/data/mock.ts`: clearly fictional local data for each service group and activity state.
- `src/pages/home/index.vue`: search, service shortcuts, and compact service sections.
- `src/pages/discover/index.vue`: service group entry and discovery filters.
- `src/pages/service-list/index.vue`: filtered lists for deals, jobs, tasks, campus info, lost/found, and second-hand items.
- `src/pages/service-detail/index.vue`: type-aware content details, status, and simulated participation/report actions.
- `src/pages/publish/index.vue`: content type selection and prototype form states.
- `src/pages/messages/index.vue`: local application, task, and system-message examples.
- `src/pages/me/index.vue`: profile/verification presentation and personal record entry points.

## Task 1: Establish the Mini-Program Shell

**Files:** Create the application entry, manifest, route configuration, global tokens, and `BottomTabs.vue` listed above. Add only the minimal package scripts and dependencies needed for the selected uni-app toolchain.

**Interfaces:** `BottomTabs.vue` receives the active route key and emits navigation to one of `home`, `discover`, `publish`, `messages`, or `me`. Global tokens define the colors and spacing used by every page.

- [x] Confirm the proposed uni-app/Vue 3/TypeScript stack and supported WeChat Mini Program development environment before running scaffolding.
- [x] Scaffold the uni-app project in the workspace root and configure the five primary tab routes.
- [x] Define global light surfaces, green primary actions, orange offer/price emphasis, neutral text colors, spacing, and compact card radii in `tokens.scss`.
- [x] Implement the shared bottom navigation with an unmistakable active state and fixed item dimensions.
- [x] Run the WeChat Mini Program development build and confirm the shell loads with all five tabs.

## Task 2: Define Prototype Data and Shared Service Components

**Files:** Create `src/data/mock.ts`, `src/components/ServiceCard.vue`, and `src/components/StatusLabel.vue`.

**Interfaces:** Each service item has a stable `id`, `type`, `title`, `summary`, `location`, `publisherName`, `publisherStatus`, `status`, and `updatedAt`. Type-specific fields carry price/discount, pay, time, deadline, or source. `ServiceCard` accepts one item and emits selection by `id`; `StatusLabel` accepts a status key and renders its localized label.

- [x] Add a small, varied sample set for each of the five service groups, including active, expired, and pending-review examples.
- [x] Implement cards that prioritize title, location/time, price or reward when relevant, publisher state, and current status.
- [x] Implement status labels with consistent colors and text; do not use color alone to communicate a status.
- [ ] Confirm long titles and missing optional fields do not break card alignment in the mini-program simulator; the H5 mobile viewport was reviewed, but the WeChat simulator was unavailable.

## Task 3: Build Home and Discovery

**Files:** Create `src/pages/home/index.vue` and `src/pages/discover/index.vue`.

**Interfaces:** Home and discovery read local mock data and navigate to service lists with a service `type`. Search text is passed as a route query where supported or retained in local page state.

- [x] Build the home page with campus selector, search field, four primary service shortcuts, and compact offer, job, task, and campus-notice sections.
- [x] Build discovery with clear entry points for all five service groups and useful category controls.
- [x] Connect service cards and shortcuts to the correct service-list type.
- [x] Verify the home page shows the campus-service content immediately without a marketing hero or explanatory feature copy.

## Task 4: Build Service Lists and Details

**Files:** Create `src/pages/service-list/index.vue` and `src/pages/service-detail/index.vue`.

**Interfaces:** The list page accepts `type`, optional search text, and local filter state; selecting an item opens its `id`. The detail page loads an item by `id` from `mock.ts` and exposes simulated actions appropriate to its type.

- [x] Build type-aware list headings, category/filter controls, result counts, and empty states for all service groups.
- [x] Build details for offers, jobs, help tasks, campus information, lost/found, and second-hand items using the fields defined in the product spec.
- [x] Hide or disable participation actions on pending, closed, expired, or completed content and show the reason in text.
- [x] Make apply, join, accept, favorite, and report actions produce local confirmation states only.
- [x] Verify official-looking information shows its source and update time, while sample user posts remain clearly user-published.

## Task 5: Build Publish, Messages, and Personal Center

**Files:** Create `src/pages/publish/index.vue`, `src/pages/messages/index.vue`, and `src/pages/me/index.vue`.

**Interfaces:** These pages use local prototype state. Publish selection chooses a content type; submission displays a simulated pending-review result. Messages and personal records use the same sample service identifiers and status vocabulary as the list/detail views.

- [x] Build a publish type selector and type-specific form fields for offers, jobs, help tasks, campus posts, lost/found, and second-hand posts.
- [x] Validate visible required fields locally and show an explicit prototype submission result; do not claim a real post was published.
- [x] Build message rows for application, task, and system events with readable timestamps and statuses.
- [x] Build the personal center with a sample profile, visibly unverified identity state, and links to published/participating records, favorites, help, feedback, and reports.
- [x] Ensure the personal center only shows order/record categories that have corresponding prototype flows.

## Task 6: Visual and Interaction Review

**Files:** Refine the created page and component files only where the review finds issues.

- [ ] Run the mini-program build and open the prototype in the WeChat Mini Program simulator (build completed; simulator import remains pending).
- [x] Review all five tabs and secondary list/detail routes at a narrow phone viewport; inspect long Chinese text, empty states, disabled actions, and status labels.
- [x] Walk through browse → detail → simulated apply/accept, publish → pending state, and report → receipt flows.
- [x] Remove accidental claims of verified identity, successful payment, official source, or live message delivery.
- [x] Record any unresolved product decisions without implementing behavior that depends on them.

## Coverage Check

- Navigation, home modules, service discovery, search/category entry, five service groups, detail states, publishing, personal records, messages, and reporting map to Tasks 1–6.
- Payment, authentication, moderation operations, real notifications, and backend persistence are intentionally excluded by the spec and Global Constraints.
- The plan cannot be executed until the proposed stack and mini-program development environment are approved. No repository build configuration exists yet.
