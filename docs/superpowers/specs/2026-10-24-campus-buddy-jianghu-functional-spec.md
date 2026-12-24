# 校园搭子「商学院江湖志」功能与界面规格文档

## 1. 文档目的

本文档定义「校园搭子」微信小程序的产品范围、页面结构、视觉系统、组件约束、交互状态和数据接口形状，用于指导后续 `uni-app + Vue 3 + TypeScript + SCSS` 的实现与 OpenDesign 高保真原型生成。

图片附件中的**参考图 2**是主视觉基准。参考图 1只用于说明当前版本过于简单的问题。用户提供的站酷和 ArtStation 链接只作为辅助灵感，不要求复刻其中的作品内容或布局：

- [站酷参考链接](https://www.zcool.com.cn/work/ZNzI2OTAxMDA%3D.html)
- [ArtStation 参考链接](https://yigoui.artstation.com/projects/1nXrQ8)

本文档描述的是一个可点击的本地原型。首版不接真实账号、后端、支付、实时消息或真实交易。

## 2. 产品定义

### 2.1 产品名称

- 产品名：校园搭子
- 主题名：商学院江湖志
- 目标用户：三亚学院商学院内部学生
- 使用场景：校园服务浏览、求职招聘、跑腿互助、讨论交流、商家优惠、团购拼单、兴趣匹配、二手闲置和通讯录查询

### 2.2 核心目标

用户打开小程序后，应在 3 秒内理解三件事：

1. 这是商学院内部的校园生活服务平台。
2. 可以通过“江湖入口”快速进入具体业务。
3. 每一项业务都能查看真实校园示例、进入详情并执行下一步操作。

### 2.3 设计判断标准

- UI 必须有明确的中式复古时代氛围，而不是只有米白色背景。
- 每个业务入口都要有与业务相符的古风视觉隐喻。
- “镖局”应表现为古代镖局的木牌、旗幡、包裹或驿路语义。
- “典当行”应表现为典当柜、当票、铜钱、木牌或柜台语义。
- “瓦市”应表现为市集、店招、茶盏、食案、灯笼或街巷语义。
- “茶话会”应表现为茶盏、书信、桌案、卷轴或雅集语义。
- “找东家”应表现为招募榜、雇工文书、印章或岗位牌语义。
- 视觉装饰必须服务信息层级，不能遮挡标题、价格、地点和操作按钮。

## 3. 技术与工程边界

### 3.1 当前技术栈

```ts
type Stack = {
  runtime: "uni-app";
  framework: "Vue 3";
  language: "TypeScript";
  style: "SCSS";
  targets: ["微信小程序", "H5"];
  data: "local mock data";
};
```

### 3.2 目录约定

```text
src/
  components/
    BottomTabs.vue
    HomeBack.vue
    JianghuGate.vue
    JianghuCard.vue
    StatusLabel.vue
    ServiceCard.vue
  data/
    mock.ts
  pages/
    home/index.vue
    discover/index.vue
    service-list/index.vue
    service-detail/index.vue
    publish/index.vue
    messages/index.vue
    me/index.vue
  static/
    illustrations/
    ornaments/
    products/
  styles/
    tokens.scss
```

### 3.3 不在首版范围内

- 真实微信登录与学生身份认证
- 真实支付、退款、订单结算和库存锁定
- 真实聊天长连接、推送通知和消息同步
- 真实商家后台、审核后台和举报工单系统
- 生产级图片上传和对象存储
- 复杂推荐算法、积分、等级、会员和广告系统

这些能力可在原型确认后另行拆分为后端和运营后台需求。

## 4. 视觉系统

### 4.1 主视觉关键词

```ts
const visualDirection = [
  "中式复古校园", "米白宣纸", "黛青墨色", "朱砂印章",
  "古铜金细线", "淡墨山水", "校园建筑线稿", "木牌榜文",
  "花鸟枝叶", "飞鸟", "亭台", "街巷店招", "纸张颗粒",
];
```

主背景必须使用带有时代特征的中式复古背景图或插画素材：远山、江南式屋檐、校园钟楼、亭台、树枝、花鸟、飞鸟、窗棂和街巷店招可以作为背景层。背景不应是纯色，也不应只依靠简单 CSS 图案完成。

### 4.2 色彩令牌

```scss
:root {
  --paper: #f4eddd;       // 宣纸底色
  --paper-light: #fcf8ec; // 内容卡片
  --paper-deep: #e8ddc8;  // 纸张分层
  --ink: #263f3b;         // 黛青主色
  --ink-deep: #17322f;    // 深黛青
  --ink-soft: #6e7166;    // 次级文本
  --vermilion: #ad3f32;   // 朱砂红
  --vermilion-pale: #f2dfd5;
  --bronze: #aa8143;      // 古铜金
  --line: #d8cbb5;        // 暖灰铜线
  --success: #47735d;
  --warning: #c07b39;
  --shadow: 0 8rpx 24rpx rgba(62, 49, 32, .10);
}
```

约束：

- 黛青应占据导航、主标题、主按钮和主要边框。
- 朱砂红只用于价格、未读数、重要状态、印章和关键动作。
- 古铜金用于线条、次级标签、印章边框和局部图标。
- 禁止紫蓝渐变、赛博霓虹、大面积发光、黑金商业风和高饱和撞色。

### 4.3 字体与文字层级

```scss
$display-font: "Songti SC", "STSong", "Noto Serif SC", serif;
$body-font: "PingFang SC", "Microsoft YaHei", sans-serif;
```

- 古风名称：`$display-font`，用于页面标题、牌匾、榜文和主要入口。
- 现代副标题：`$body-font`，用于分类说明、状态、时间、地点和辅助信息。
- 标题格式：`古风名称｜现代副标题`。
- 价格和数量用朱砂红或深黛青，必须可快速扫描。
- 不用超大营销式标题，不用难以阅读的书法字体。

### 4.4 背景与插画层

每个页面由 4 层组成：

```ts
type PageArtDirection = {
  paper: "full-bleed paper texture";
  landscape: "low-contrast ink landscape or campus architecture";
  object: "business-specific ornament";
  content: "readable UI surfaces above illustration";
};
```

- `paper`：全屏米白宣纸和轻微颗粒。
- `landscape`：页面顶部或底部的淡墨山水、校园建筑或街巷。
- `object`：跟业务相符的器物插画，例如镖旗、当票、茶盏、卷轴、店招。
- `content`：米白卡片、木牌、榜文和列表内容，保持高对比度。

插画应作为背景和组件的一部分参与构图，不能只放一张小装饰图标充数。

## 5. 信息架构与路由

### 5.1 底部导航

```ts
type RootTab = "jianghu" | "baishi" | "publish" | "messages" | "mingtie";

const rootTabs = [
  { key: "jianghu", label: "江湖", path: "/pages/home/index" },
  { key: "baishi", label: "百事", path: "/pages/discover/index" },
  { key: "publish", label: "发帖", path: "/pages/publish/index" },
  { key: "messages", label: "消息", path: "/pages/messages/index" },
  { key: "mingtie", label: "名帖", path: "/pages/me/index" },
] as const;
```

底部导航固定在安全区上方。当前项使用黛青文字、朱砂小印或朱砂点突出。中心“发帖”可以使用圆形朱砂按钮，但按钮必须仍然是可点击的真实操作。

### 5.2 页面路由

```ts
type RouteName =
  | "home"          // 江湖
  | "discover"      // 百事
  | "service-list"  // 某个业务列表
  | "service-detail"// 服务详情
  | "publish"       // 发帖
  | "messages"      // 消息
  | "chat"          // 私信详情，可作为消息页内状态
  | "me";           // 名帖
```

业务入口通过查询参数复用服务列表：

```ts
uni.navigateTo({
  url: `/pages/service-list/index?type=${serviceType}`,
});
```

服务详情通过服务 ID 定位数据：

```ts
uni.navigateTo({
  url: `/pages/service-detail/index?id=${serviceId}`,
});
```

所有二级页面顶部必须有 `HomeBack`，点击后直接：

```ts
uni.reLaunch({ url: "/pages/home/index" });
```

这样用户不需要依赖页面栈，也不会迷失在业务列表里。

## 6. 核心数据结构

### 6.1 服务分类

```ts
type ServiceType =
  | "job"        // 找东家｜求职招聘
  | "task"       // 镖局｜校园跑腿
  | "discussion" // 茶话会｜校园讨论
  | "deal"       // 瓦市｜餐饮优惠
  | "group"      // 拼一刀｜团购拼单
  | "match"      // 找搭子｜兴趣匹配
  | "used"       // 典当行｜二手闲置
  | "directory"; // 龙虎榜｜通讯录
```

### 6.2 服务数据

```ts
interface ServiceItem {
  id: string;
  type: ServiceType;
  title: string;
  subtitle: string;
  description: string;
  image?: string;
  badge?: string;
  price?: string;
  originalPrice?: string;
  reward?: string;
  location: string;
  time?: string;
  distance?: string;
  publisher: {
    id: string;
    name: string;
    avatar?: string;
    school: "三亚学院";
    college: "商学院";
    grade?: string;
    verified: boolean;
  };
  status: "active" | "pending" | "ongoing" | "ended" | "complete";
  createdAt: string;
  favoriteCount: number;
  commentCount: number;
}
```

### 6.3 帖子数据

```ts
interface CampusPost {
  id: string;
  type: "help" | "used" | "group" | "event" | "job" | "discussion";
  title: string;
  body: string;
  author: UserProfile;
  location?: string;
  price?: string;
  images: string[];
  likes: number;
  comments: number;
  createdAt: string;
}
```

### 6.4 用户名帖

```ts
interface UserProfile {
  id: string;
  nickname: string;
  avatar?: string;
  school: "三亚学院";
  college: "商学院";
  major: string;
  grade: string;
  interests: string[];
  verified: boolean;
}
```

## 7. 页面功能规格

### 7.1 首页「江湖」

页面目标：让用户快速理解平台并进入业务。

页面结构：

```text
顶部信息条
  三亚学院 · 商学院
  校园搭子 / 商学院江湖志
  当前校区、消息、名帖入口
榜文头图
  淡墨山水 + 校园建筑 + 时代装饰
  今日榜文、活动和校园提醒
搜索框
八方入口
  找东家 / 镖局 / 茶话会 / 瓦市
  拼一刀 / 找搭子 / 典当行 / 龙虎榜
内容区
  正在招募
  附近互助
  本日热帖
  今日好物
底部导航
```

入口组件必须是 `JianghuGate`，不允许只使用普通文字按钮：

```vue
<JianghuGate
  title="镖局"
  subtitle="校园跑腿"
  business="errand-office"
  ornament="escort-flag"
  @tap="openServiceList('task')"
/>
```

### 7.2 「百事」分类页

- 顶部使用淡墨山水或校园建筑背景。
- 提供搜索、分类、排序和状态筛选。
- 入口展示八种业务，并显示示例数量。
- 下方展示最近更新的服务卡片。
- 点击卡片进入服务详情。

### 7.3 「找东家｜求职招聘」

古风视觉语义：招募榜、东家牌、雇工文书、朱砂录用印。

内容示例：

- 图书馆活动协助：周六 13:00–17:00，¥100/半日。
- 咖啡店周末兼职：西门生活区，¥22/小时。
- 市场营销课程助理：商学院教学楼，按次结算。
- 校园活动摄影：中心广场，招募 1 人。

交互：分类筛选、查看详情、报名应聘、联系发布者、收藏。

### 7.4 「镖局｜校园跑腿」

古风视觉语义：镖旗、驿站、包裹、木牌任务单、路线和印章。

内容示例：

- 东区菜鸟驿站代取快递，悬赏 ¥5。
- 南门代买午餐，截止今天 12:00。
- 图书馆打印文件，悬赏 ¥8。
- 西区 3 号楼搬书，预计 15 分钟，悬赏 ¥12。

交互：接单、发布任务、查看地点、联系发布者、任务状态反馈。

### 7.5 「茶话会｜校园讨论」

古风视觉语义：茶盏、书卷、信笺、桌案和雅集牌。

内容示例：

- 管理学期末怎么复习？
- 英语四六级资料互换。
- 图书馆东区自习室几点关门？
- 商业案例挑战赛组队。

交互：点赞、评论、收藏、分享、发起讨论。

### 7.6 「瓦市｜餐饮优惠」

古风视觉语义：街巷、店招、酒旗、灯笼、茶馆、食案和铜钱。

内容示例：

- 海棠湾咖啡第二杯半价。
- 凤凰路烧烤双人套餐 ¥39.9。
- 南门咖啡学生证折扣。
- 校园周边海鲜粥拼单。

交互：领取优惠、加入团购、查看门店、查看有效期。

### 7.7 「拼一刀｜团购拼单」

古风视觉语义：剪纸、拼单木牌、铜钱、成团印章。

展示当前人数、目标人数、剩余时间、价格和进度。朱砂红突出“还差 2 人”“即将成团”。

### 7.8 「找搭子｜兴趣匹配」

古风视觉语义：名帖、交友帖、操场、树影、纸签兴趣标签。

兴趣范围：运动、桌游、摄影、音乐、旅行、学习、商赛、社团。

交互：想认识、发起邀请、查看名帖、发送私信。

### 7.9 「典当行｜二手闲置」

古风视觉语义：典当柜台、当票、铜钱、木牌、账册和旧物标签。

示例商品：MacBook Air、教材、计算器、台灯、背包、自行车、摄影器材。

交互：收藏、联系卖家、查看详情、标记交易状态。

### 7.10 「龙虎榜｜商学院通讯录」

古风视觉语义：龙虎榜、名帖、榜文、商学院印章和楼宇线稿。

展示学生、班级联系人、社团负责人和校园组织。支持昵称、专业、年级、职务和擅长领域搜索。

### 7.11 「发帖」

表单类型：求助、闲置、拼单、活动、招聘、讨论。

```ts
interface PublishForm {
  type: CampusPost["type"];
  title: string;
  body: string;
  location: string;
  price?: string;
  time?: string;
  images: string[];
}
const canSubmit = title.trim().length >= 4 && body.trim().length >= 8;
```

按钮在必填项不满足时禁用。发布成功后显示朱砂印章反馈，并返回对应榜单或首页。

### 7.12 「消息」

- 私信：搭子、发布者、卖家和商家。
- 系统通知：审核、收藏、报名和状态更新。
- 订单消息：团购、优惠、跑腿和交易示例。
- 活动提醒：商学院活动、社团和课程相关提醒。

消息详情使用纸张气泡、书信头像、发送栏、图片按钮和表情按钮。

### 7.13 「名帖｜个人中心」

名帖头部展示头像、昵称、学院、专业、年级和认证状态。下方展示：

```ts
const profileMenus = [
  "我的关注", "我的收藏", "我的消息", "我的订单", "我的拼单", "我的发布", "帮助与反馈", "设置",
];
```

顶部和底部背景应包含淡墨山水、个人印章或商学院建筑细节。

### 7.14 服务详情

服务详情应根据 `ServiceType` 显示不同的操作文案：

```ts
const actionLabel: Record<ServiceType, string> = {
  job: "报名应聘",
  task: "立即接单",
  discussion: "参与讨论",
  deal: "领取优惠",
  group: "加入拼单",
  match: "发起邀请",
  used: "联系卖家",
  directory: "查看名帖",
};
```

底部固定操作栏包含收藏、联系和主操作。操作后显示明确反馈，例如“已收藏”“已发送联系请求”“报名成功”“已加入拼单”。

## 8. 组件设计

### 8.1 `JianghuGate`

```ts
interface JianghuGateProps {
  title: string;
  subtitle: string;
  business: string;
  ornament: "escort-flag" | "pawn-ticket" | "tea-set" | "shop-sign" | "coin" | "name-card";
  tone: "ink" | "vermilion" | "bronze" | "sage";
  count?: number;
}
```

组件内部必须包含业务专属插画或器物元素、古风名称、现代副标题和点击反馈。

### 8.2 `JianghuCard`

```ts
interface JianghuCardProps {
  item: ServiceItem | CampusPost;
  showImage: boolean;
  showPrice: boolean;
  showPublisher: boolean;
  action?: "detail" | "join" | "contact" | "accept";
}
```

卡片必须有标题、摘要、地点或时间、状态、发布者和至少一个可执行操作。不能出现视觉上像按钮但没有事件的元素。

### 8.3 `BottomTabs`

固定五项导航，必须通过 `uni.reLaunch` 或明确的页面导航事件切换页面，不使用无行为的装饰按钮。

### 8.4 `HomeBack`

所有二级页面顶部显示“‹ 江湖”，点击直接返回首页。该行为不依赖页面栈。

## 9. 交互与状态

### 9.1 必须可点击的元素

- 首页所有业务入口
- 搜索框和搜索结果
- 分类、排序和筛选标签
- 服务卡片和帖子卡片
- 收藏、点赞、评论、联系、报名、接单、购买、拼单按钮
- 发帖类型、输入框、图片上传占位、提交按钮
- 消息行和聊天输入框
- 名帖菜单和底部导航
- 所有返回首页按钮

### 9.2 状态管理

```ts
interface PrototypeState {
  route: RouteName;
  selectedServiceId?: string;
  selectedType?: ServiceType;
  favorites: string[];
  likedPosts: string[];
  messages: Message[];
  drafts: PublishForm[];
  toast?: string;
}
```

原型使用 `ref`、`reactive`、`computed` 和 `localStorage` 保存关键状态。刷新后至少保留当前页面、收藏列表、草稿和已提交状态。

### 9.3 必须提供的反馈

- 加载态：服务列表加载时显示纸张骨架或“正在翻阅榜文”。
- 空态：筛选无结果时显示“这块榜文还在等人”。
- 错误态：详情找不到时显示返回入口。
- 成功态：操作后显示朱砂印章或轻量 toast。
- 禁用态：发帖必填项不完整时，提交按钮不可用。
- 按压态：所有入口和按钮有轻微下压或颜色变化。

## 10. 真实示例数据要求

数据必须来自三亚学院商学院语境，避免 Lorem ipsum 和随机西方姓名。建议使用：

- 地点：三亚学院、商学院、凤凰路、荔枝沟校区、海棠湾、南门商业街、图书馆东区、风雨球场。
- 课程：管理学、市场营销、商英、商务数据分析。
- 活动：商业案例挑战赛、商学院迎新茶话会、校园二手市集。
- 服务：咖啡店兼职、校园快递代取、文件打印、羽毛球搭子、教材转让、海鲜粥拼单。
- 时间：今天 18:30 前、周三 19:30、周六 13:00–17:00、有效至 10 月 25 日。

## 11. 图片与素材规范

### 11.1 素材目录

```text
src/static/illustrations/
  campus-gate.png
  academy-roofline.png
  mountain-birds.png
  street-market.png
  library-pavilion.png

src/static/ornaments/
  escort-flag.png
  pawn-ticket.png
  tea-set.png
  shop-sign.png
  name-card.png
  vermilion-seal.png

src/static/products/
  coffee.png
  meal.png
  laptop.png
  textbook.png
  calculator.png
```

### 11.2 素材使用规则

- 首页顶部至少出现校园建筑或远山线稿。
- 每个业务页必须有至少一个业务专属器物元素。
- 商品和商家卡片使用真实感图片或明确的产品插画，不使用模糊、过暗或纯氛围图。
- 插画不应覆盖正文和操作按钮。
- 图片必须有 `mode="aspectFill"` 或稳定的宽高比，防止布局跳动。

## 12. OpenDesign 生成约束

以下文字可作为 OpenDesign 的实现约束：

```text
以参考图 2 为唯一主视觉基准，生成一套可点击的微信小程序高保真原型。不要把页面做成简单的米白背景加几个方形卡片。每个页面都需要完整的中式复古背景图、淡墨山水、校园建筑、花鸟枝叶、飞鸟、亭台、木牌、榜文、印章和业务专属器物。镖局必须像古代镖局，典当行必须像古代典当行，瓦市必须像古代市集，茶话会必须像茶馆雅集，找东家必须像招募榜文。插画必须成为页面构图的一部分，而不是孤立的小图标。

使用 390×844 手机画布，统一 iPhone 外框、状态栏、底部导航、米白宣纸、黛青、朱砂红和古铜金。所有页面都有真实的三亚学院商学院示例内容，卡片、筛选、搜索、收藏、发帖、消息和详情操作都可点击。输出 8 到 14 个页面，保证页面之间使用同一设计系统，并包含首页、优惠团购、兼职招聘、校园互助、校园资讯、失物招领、二手闲置、个人中心和服务详情。
```

## 13. 验收标准

### 13.1 视觉验收

- [ ] 首屏第一眼能看到“校园搭子 / 商学院江湖志”。
- [ ] 页面背景具有宣纸、山水或校园建筑层次。
- [ ] 八个业务入口具有明显且不同的古风业务语义。
- [ ] 参考图 2 的丰富程度和信息密度得到体现。
- [ ] 黛青、朱砂红、古铜金和米白宣纸形成统一系统。
- [ ] 文字可读，插画不遮挡内容。

### 13.2 功能验收

- [ ] 首页八方入口可以进入对应业务列表。
- [ ] 服务列表可以搜索、筛选和排序。
- [ ] 服务卡片可以进入详情。
- [ ] 详情页可收藏、联系、报名、接单或加入拼单。
- [ ] 发帖表单具备必填校验和提交成功反馈。
- [ ] 消息页可以进入聊天状态并发送本地示例消息。
- [ ] 所有二级页面都有“‹ 江湖”返回首页按钮。
- [ ] 刷新后收藏和当前原型状态不会丢失。

### 13.3 技术验收

- [ ] `npm run type-check` 通过。
- [ ] `npm run build:h5` 通过。
- [ ] `npm run build:mp-weixin` 通过。
- [ ] 微信开发者工具导入 `dist/build/mp-weixin` 后可以编译。
- [ ] 不依赖真实 API、真实认证、真实支付或外部数据库。

## 14. 后续拆分建议

当高保真原型确认后，再拆分以下实现任务：

1. 设计素材落地：补齐山水、校园建筑和八类业务器物素材。
2. 页面重构：将通用榜文、木牌、印章和业务卡片组件化。
3. 数据接入：定义服务、帖子、消息、订单和用户接口。
4. 账号与认证：接入微信登录、学生身份和商家认证。
5. 审核与举报：增加运营后台、内容审核和纠纷处理。
6. 真实交易：在规则、支付和退款方案确认后再实现。

