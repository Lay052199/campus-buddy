import { assetPath } from "@/config/asset-manifest";

export type ServiceType =
  | "deal"
  | "job"
  | "task"
  | "info"
  | "lost"
  | "used"
  | "group"
  | "discussion"
  | "match"
  | "directory";

export type ServiceStatus = "active" | "pending" | "paused" | "ongoing" | "complete" | "ended";

export interface ServiceItem {
  id: string;
  type: ServiceType;
  title: string;
  summary: string;
  detail: string;
  category: string;
  location: string;
  publisher: string;
  publisherStatus: string;
  status: ServiceStatus;
  updatedAt: string;
  time?: string;
  reward?: string;
  price?: string;
  originalPrice?: string;
  source?: string;
  image?: string;
  views?: number;
  comments?: number;
}

export const serviceMeta: Record<ServiceType, { label: string; icon: string; tone: string; gate: string }> = {
  deal: { label: "优惠团购", icon: "cart", tone: "orange", gate: "瓦市" },
  job: { label: "兼职招聘", icon: "personadd", tone: "blue", gate: "找东家" },
  task: { label: "校园互助", icon: "hand-up", tone: "green", gate: "镖局" },
  info: { label: "校园资讯", icon: "notification", tone: "blue", gate: "邸报" },
  lost: { label: "失物招领", icon: "help", tone: "orange", gate: "寻物榜" },
  used: { label: "二手闲置", icon: "shop", tone: "green", gate: "典当行" },
  group: { label: "团购拼单", icon: "cart", tone: "orange", gate: "拼一刀" },
  discussion: { label: "校园讨论", icon: "chat", tone: "blue", gate: "茶话会" },
  match: { label: "兴趣搭子", icon: "personadd", tone: "green", gate: "找搭子" },
  directory: { label: "商学院名录", icon: "list", tone: "orange", gate: "龙虎榜" },
};

export const statusMeta: Record<ServiceStatus, { label: string; tone: string }> = {
  active: { label: "进行中", tone: "green" },
  pending: { label: "待审核", tone: "muted" },
  paused: { label: "已暂停", tone: "muted" },
  ongoing: { label: "处理中", tone: "blue" },
  complete: { label: "已完成", tone: "muted" },
  ended: { label: "已结束", tone: "muted" },
};

export const serviceItems: ServiceItem[] = [
  { id: "job-01", type: "job", title: "图书馆活动协助｜周六半日", summary: "协助签到、物料整理与现场引导", detail: "商学院活动招募示例。工作安排、结算方式和录用结果请与发布方核实。", category: "校园活动", location: "图书馆一层报告厅", publisher: "小林", publisherStatus: "学生身份已认证", status: "active", updatedAt: "今天 09:45", time: "周六 13:00–17:00", reward: "¥100/半日", views: 128, comments: 12 },
  { id: "job-02", type: "job", title: "咖啡店周末兼职｜商学院优先", summary: "收银协助与简单饮品制作", detail: "班次与薪酬以双方确认的信息为准，申请会进入业务进度。", category: "门店兼职", location: "西门生活区", publisher: "晴天咖啡", publisherStatus: "商家状态待核验", status: "active", updatedAt: "昨天 18:20", time: "周末 10:00–16:00", reward: "¥22/小时", views: 102, comments: 18 },
  { id: "task-01", type: "task", title: "帮取一份快递到东区宿舍", summary: "包裹较轻，取件码可站内确认", detail: "请在公共区域交接，核对包裹信息后再完成任务。", category: "代取快递", location: "东区菜鸟驿站", publisher: "阿周", publisherStatus: "学生身份已认证", status: "active", updatedAt: "今天 11:05", time: "今天 18:30 前", reward: "¥5", views: 56, comments: 12 },
  { id: "task-02", type: "task", title: "求一位同学帮忙搬两箱书", summary: "宿舍楼内，预计 15 分钟", detail: "请事先确认地点、时间和是否需要电梯。", category: "校园帮忙", location: "西区 3 号楼", publisher: "小唐", publisherStatus: "学生身份已认证", status: "ongoing", updatedAt: "今天 10:50", time: "今天 16:00", reward: "¥12", views: 44, comments: 5 },
  { id: "deal-01", type: "deal", title: "三食堂川味窗口｜学生专享套餐 8 折", summary: "今天中午一起去三食堂拼单，川味小碗菜价格很香", detail: "校园优惠示例，具体价格、使用规则和有效期以现场为准。", category: "吃饭优惠", location: "三食堂川味窗口", publisher: "瓦市小掌柜", publisherStatus: "商家状态待核验", status: "active", updatedAt: "2 分钟前", time: "今日有效", price: "¥18", originalPrice: "¥22", views: 56, comments: 12 },
  { id: "deal-02", type: "deal", title: "校园打印店装订优惠", summary: "论文打印满 30 页可选基础装订", detail: "示例优惠，具体价格、纸张规格和交付时间请与门店确认。", category: "学习优惠", location: "图书馆东侧", publisher: "青禾图文", publisherStatus: "商家状态待核验", status: "active", updatedAt: "昨天更新", time: "本周可用", price: "¥0.08/页", originalPrice: "¥0.12/页", views: 36, comments: 3 },
  { id: "group-01", type: "group", title: "周五去江湾校区拼车", summary: "周五下午出发，已有 2 人，寻找同路同学", detail: "拼车信息示例，请在平台内确认时间、费用和上车地点。", category: "团购拼单", location: "邯郸校区南门", publisher: "阿禾", publisherStatus: "学生身份已认证", status: "active", updatedAt: "18 分钟前", time: "周五 16:30", reward: "均摊车费", views: 31, comments: 8 },
  { id: "discussion-01", type: "discussion", title: "商学院新生说明会通知", summary: "时间：9 月 6 日 14:00，地点：经管楼报告厅", detail: "校园讨论和资讯示例，正式活动信息请以学院官方通知为准。", category: "校园讨论", location: "经管楼报告厅", publisher: "商学院邸报", publisherStatus: "来源待核验", status: "active", updatedAt: "1 小时前", time: "9 月 6 日 14:00", views: 320, comments: 24 },
  { id: "info-01", type: "info", title: "本周校园社团招新咨询会", summary: "多个学生社团将在中心广场设置咨询点", detail: "原型演示信息，来源尚未核验。活动时间与地点请以学校官方渠道发布内容为准。", category: "校园活动", location: "中心广场", publisher: "校园资讯", publisherStatus: "来源待核验", status: "active", updatedAt: "今天 08:30", time: "周五 12:00–17:00", source: "示例来源 · 待核验", views: 86, comments: 4 },
  { id: "lost-01", type: "lost", title: "在教学楼附近捡到一串钥匙", summary: "黑色钥匙圈，已交至服务台", detail: "认领时请描述钥匙特征，并通过校园服务台等公共地点交接。", category: "招领", location: "理科楼 A 座", publisher: "小许", publisherStatus: "学生身份已认证", status: "active", updatedAt: "昨天 17:40", time: "拾取时间：昨天 16:30", views: 97, comments: 6 },
  { id: "used-01", type: "used", title: "九成新台灯，暖光三档", summary: "宿舍搬离转让，附原装电源线", detail: "请线下当面检查物品状态并自行决定是否交易。", category: "宿舍用品", location: "北区宿舍", publisher: "小孟", publisherStatus: "学生身份已认证", status: "active", updatedAt: "今天 09:10", price: "¥25", image: assetPath("summaryGoods"), views: 72, comments: 9 },
  { id: "used-02", type: "used", title: "专业课程笔记合集", summary: "商学院专业课重点整理，适合期末复习", detail: "笔记图片与实物状态以双方确认内容为准。", category: "学习资料", location: "校内当面", publisher: "林同学", publisherStatus: "学生身份已认证", status: "active", updatedAt: "昨天更新", price: "¥15", image: assetPath("summaryHelp"), views: 41, comments: 2 },
];

export function getServiceItem(id: string): ServiceItem | undefined {
  return serviceItems.find((item) => item.id === id);
}
