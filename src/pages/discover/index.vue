<template>
  <view class="screen screen-with-tabs discover-screen">
    <image class="screen-background-art screen-scroll-background" src="/static/jiangnan-bg.png" mode="aspectFill" />
    <view class="page-content discover-content">
      <JianghuHeader title="百事" subtitle="商学院江湖百事" :image="assetPath('newDiscoverHeader')" :image-opacity="0.96" image-mode="aspectFit" compact image-back-hit />
      <view class="search-box discover-search">
        <uni-icons type="search" size="19" color="#806d54" />
        <input v-model="keyword" confirm-type="search" placeholder="搜一搜你感兴趣的百事" />
        <text v-if="keyword" class="clear" @tap="keyword = ''">清除</text>
      </view>

      <view class="category-grid">
        <view v-for="entry in categories" :key="entry.type" class="category-card" @tap="selectType(entry.type)">
          <AssetImage :src="assetPath(entry.asset)" class="category-art" fill mode="aspectFit" fallback-text="百事" />
        </view>
      </view>

      <view class="section-heading"><text class="section-title">最近更新榜文</text><text class="section-action" @tap="clearFilter">{{ activeType ? "清除筛选" : "查看全部" }} ›</text></view>
      <view class="filter-row">
        <view v-for="filter in statusFilters" :key="filter.key" class="filter-chip" :class="{ chosen: activeStatus === filter.key }" @tap="activeStatus = filter.key">{{ filter.label }}</view>
      </view>
      <view v-if="visibleItems.length" class="updates-list">
        <view v-for="item in visibleItems" :key="item.id" class="update-row surface" @tap="openDetail(item.id)">
          <SealBadge :label="serviceMeta[item.type].gate" tone="red" />
          <view class="update-copy"><text class="update-title">{{ item.title }}</text><text class="update-summary">{{ item.summary }}</text><text class="update-meta">{{ item.updatedAt }} · {{ item.location }}</text></view>
          <view class="update-side"><StatusLabel :status="item.status" /><text>◉ {{ item.views || 0 }}</text><text>▢ {{ item.comments || 0 }}</text></view>
        </view>
      </view>
      <view v-else class="empty-state surface"><SealBadge label="空" tone="muted" /><text class="empty-title">暂无相关榜文</text><text class="muted-copy">换个关键词或分类再试试</text></view>
    </view>
    <BottomTabs active="discover" />
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import { onLoad } from "@dcloudio/uni-app";
import BottomTabs from "@/components/BottomTabs.vue";
import AssetImage from "@/components/AssetImage.vue";
import JianghuHeader from "@/components/JianghuHeader.vue";
import SealBadge from "@/components/SealBadge.vue";
import StatusLabel from "@/components/StatusLabel.vue";
import { assetPath } from "@/config/asset-manifest";
import { serviceItems, serviceMeta, type ServiceStatus, type ServiceType } from "@/data/mock";

const keyword = ref("");
const activeType = ref<ServiceType | "">("");
const activeStatus = ref<"all" | "active" | "ended">("all");
const statusFilters = [{ key: "all" as const, label: "全部" }, { key: "active" as const, label: "进行中" }, { key: "ended" as const, label: "已结束" }];
const categories: { type: ServiceType; title: string; caption: string; asset: keyof typeof import("@/config/asset-manifest").assets }[] = [
  { type: "job", title: "找东家", caption: "求职招聘 · 校园兼职", asset: "newCategoryJob" },
  { type: "task", title: "镖局", caption: "校园跑腿 · 帮忙互助", asset: "newCategoryTask" },
  { type: "deal", title: "瓦市", caption: "吃饭优惠 · 校园美食", asset: "newCategoryFood" },
  { type: "group", title: "拼一刀", caption: "团购拼单 · 共同出发", asset: "newCategoryGroup" },
  { type: "discussion", title: "茶话会", caption: "校园讨论 · 兴趣交流", asset: "newCategoryDiscussion" },
  { type: "match", title: "找搭子", caption: "兴趣匹配 · 同行相遇", asset: "newCategoryMatch" },
  { type: "used", title: "典当行", caption: "二手闲置 · 数码周边", asset: "newCategoryPawnshop" },
  { type: "directory", title: "龙虎榜", caption: "商学院通讯录 · 校园名录", asset: "newCategoryDirectory" },
];
const recentOrder = ["deal-01", "job-01", "discussion-01", "task-01", "used-01", "info-01", "lost-01", "deal-02", "job-02", "task-02", "used-02", "group-01"];
const visibleItems = computed(() => serviceItems.filter((item) => {
  const typeMatch = !activeType.value || item.type === activeType.value;
  const statusMatch = activeStatus.value === "all" || item.status === activeStatus.value;
  const q = keyword.value.trim().toLowerCase();
  const keywordMatch = !q || `${item.title} ${item.summary} ${item.location} ${item.category}`.toLowerCase().includes(q);
  return typeMatch && statusMatch && keywordMatch;
}).sort((a, b) => recentOrder.indexOf(a.id) - recentOrder.indexOf(b.id)));

onLoad((query) => {
  if (query?.type && query.type in serviceMeta) activeType.value = query.type as ServiceType;
  if (query?.keyword) keyword.value = String(query.keyword);
});

function countByType(type: ServiceType) { return serviceItems.filter((item) => item.type === type).length; }
function selectType(type: ServiceType) { activeType.value = activeType.value === type ? "" : type; }
function clearFilter() { activeType.value = ""; activeStatus.value = "all"; keyword.value = ""; }
function openDetail(id: string) { uni.navigateTo({ url: `/pages/service-detail/index?id=${id}` }); }
</script>

<style lang="scss" scoped>
.discover-content { padding-top: 18rpx; }
.discover-content :deep(.jianghu-header) { min-height: 154rpx; margin-bottom: 14rpx; padding-top: 20rpx; padding-bottom: 14rpx; }
.discover-search { margin-top: -7rpx; }
.discover-search input { flex: 1; min-width: 0; margin-left: 12rpx; color: var(--ink); font-size: 23rpx; }
.clear { color: var(--red); font-size: 18rpx; }
.category-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14rpx; margin-top: 18rpx; }
.category-card { position: relative; min-width: 0; height: 94rpx; overflow: hidden; }
.section-heading { margin-top: 34rpx; }
.section-action { color: var(--gold); font-size: 19rpx; }
.filter-row { display: flex; gap: 10rpx; margin-bottom: 16rpx; }
.filter-chip { padding: 11rpx 22rpx; border: 1rpx solid var(--line); background: rgba(252, 248, 236, .85); color: var(--ink-soft); font-size: 21rpx; }
.filter-chip.chosen { border-color: var(--red); background: var(--red-pale); color: var(--red); }
.updates-list { overflow: hidden; border: 1rpx solid rgba(187, 165, 127, .26); background: transparent; box-shadow: var(--paper-shadow); }
.update-row { display: flex; align-items: center; gap: 14rpx; min-height: 150rpx; padding: 14rpx 12rpx; border: 0; border-bottom: 1rpx solid rgba(187, 165, 127, .32); border-radius: 0; background: rgba(255, 248, 229, .56); box-shadow: none; }
.update-row:last-child { border-bottom: 0; }
.update-row .seal-badge { flex: none; min-width: 64rpx; }
.update-copy { flex: 1; min-width: 0; }
.update-title, .update-summary, .update-meta { display: block; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.update-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 23rpx; font-weight: 700; }
.update-summary { margin-top: 7rpx; color: var(--ink-soft); font-size: 19rpx; }
.update-meta { margin-top: 7rpx; color: var(--muted); font-size: 17rpx; }
.update-side { display: flex; align-items: flex-end; flex-direction: column; gap: 6rpx; flex: none; color: var(--muted); font-size: 16rpx; }
.empty-state { display: flex; align-items: center; justify-content: center; flex-direction: column; min-height: 300rpx; }
.empty-title { margin: 15rpx 0 6rpx; color: var(--ink-soft); font-family: "Songti SC", serif; font-size: 26rpx; }
</style>
