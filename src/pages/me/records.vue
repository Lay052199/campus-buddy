<template>
  <view class="screen profile-sub-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <ProfilePageTopbar :title="currentTitle" subtitle="我的江湖记录" />
    <scroll-view scroll-y class="subpage-scroll">
      <view class="page-content records-content">
        <view class="record-tabs">
          <view v-for="tab in tabs" :key="tab.key" class="record-tab" :class="{ chosen: activeView === tab.key }" @tap="activeView = tab.key">{{ tab.label }}</view>
        </view>
        <view class="record-summary"><text class="record-caption">{{ currentDescription }}</text><text class="record-count">{{ entries.length }} 条</text></view>

        <view v-if="entries.length" class="record-list surface">
          <ServiceRecordItem v-for="entry in entries" :key="entry.item.id" :image="imageFor(entry.item)" :title="entry.item.title" :description="entry.description" :status="entry.status" @select="openDetail(entry.item.id)" />
        </view>
        <view v-else class="empty-state surface">
          <uni-icons :type="activeView === 'favorites' ? 'star' : 'list'" size="30" color="#a38a65" />
          <text class="empty-title">{{ activeView === "favorites" ? "还没有收藏内容" : "还没有相关记录" }}</text>
          <text class="empty-copy">{{ activeView === "favorites" ? "在榜文详情中点亮收藏，内容会收录在这里。" : "发布或参与榜文后，相关记录会显示在这里。" }}</text>
          <view class="empty-action" @tap="browse">去百事看看 <uni-icons type="arrow-right" size="13" color="#24505a" /></view>
        </view>
      </view>
    </scroll-view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import { onLoad } from "@dcloudio/uni-app";
import ProfilePageTopbar from "@/components/ProfilePageTopbar.vue";
import ServiceRecordItem from "@/components/ServiceRecordItem.vue";
import { assetPath } from "@/config/asset-manifest";
import { serviceItems, type ServiceItem, type ServiceStatus } from "@/data/mock";
import { useAppStore } from "@/stores/app";

type RecordView = "posts" | "applications" | "favorites";
interface RecordEntry { item: ServiceItem; status: ServiceStatus; description: string; }
const tabs: { key: RecordView; label: string; description: string }[] = [
  { key: "posts", label: "我的发布", description: "我发布的校园榜文" },
  { key: "applications", label: "申请 / 接单", description: "我提交的申请与接下的任务" },
  { key: "favorites", label: "我的收藏", description: "收藏的榜文与校园内容" },
];
const activeView = ref<RecordView>("posts");
const { state } = useAppStore();
const currentTab = computed(() => tabs.find((tab) => tab.key === activeView.value) || tabs[0]);
const currentTitle = computed(() => currentTab.value.label);
const currentDescription = computed(() => currentTab.value.description);
const entries = computed<RecordEntry[]>(() => {
  if (activeView.value === "favorites") {
    return state.favorites.flatMap((id) => {
      const item = serviceItems.find((service) => service.id === id);
      return item ? [{ item, status: item.status, description: "已收藏 · " + item.updatedAt }] : [];
    });
  }
  const rows = activeView.value === "posts"
    ? [
      { id: "task-02", status: "active" as ServiceStatus, description: "我发布 · 正在招募" },
      { id: "used-01", status: "active" as ServiceStatus, description: "我发布 · 等待同学联系" },
      { id: "discussion-01", status: "complete" as ServiceStatus, description: "我发布 · 已结束" },
    ]
    : [
      { id: "job-01", status: "ongoing" as ServiceStatus, description: "兼职申请 · 等待对方回复" },
      { id: "task-01", status: "ongoing" as ServiceStatus, description: "互助接单 · 等待任务交接" },
      { id: "task-02", status: "complete" as ServiceStatus, description: "互助接单 · 已完成" },
    ];
  return rows.flatMap((row) => {
    const item = serviceItems.find((service) => service.id === row.id);
    return item ? [{ item, status: row.status, description: row.description }] : [];
  });
});

onLoad((query) => {
  const view = String(query?.view || "posts") as RecordView;
  if (tabs.some((tab) => tab.key === view)) activeView.value = view;
});

function imageFor(item: ServiceItem) {
  if (item.image) return item.image;
  const imageByType = { job: "categoryJob", task: "categoryTask", deal: "categoryFood", used: "categoryUsed", group: "categoryGroup", discussion: "categoryInfo", info: "categoryInfo", lost: "categoryLost", match: "categoryGroup", directory: "categoryInfo" } as const;
  return assetPath(imageByType[item.type]);
}
function openDetail(id: string) { uni.navigateTo({ url: "/pages/service-detail/index?id=" + id }); }
function browse() { uni.reLaunch({ url: "/pages/discover/index" }); }
</script>

<style lang="scss" scoped>
.records-content { padding-top: 22rpx; }
.record-tabs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1rpx solid rgba(181, 138, 74, .42); background: rgba(255, 250, 240, .44); }
.record-tab { display: flex; align-items: center; justify-content: center; min-height: 74rpx; padding: 6rpx; color: var(--ink-soft); font-size: 20rpx; text-align: center; }
.record-tab + .record-tab { border-left: 1rpx solid rgba(181, 138, 74, .28); }
.record-tab.chosen { background: rgba(169, 68, 50, .9); color: #fffaf0; font-family: "Songti SC", serif; font-weight: 650; }
.record-summary { display: flex; align-items: center; justify-content: space-between; margin: 22rpx 2rpx 12rpx; }
.record-caption { color: var(--ink-soft); font-family: "Songti SC", serif; font-size: 22rpx; }
.record-count { color: var(--muted); font-size: 18rpx; }
.record-list { padding: 0 20rpx; background: rgba(255, 250, 240, .68); }
.empty-state { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 360rpx; padding: 34rpx; background: rgba(255, 250, 240, .62); text-align: center; }
.empty-title { margin-top: 18rpx; color: var(--ink); font-family: "Songti SC", serif; font-size: 25rpx; font-weight: 700; }
.empty-copy { margin-top: 8rpx; color: var(--muted); font-size: 19rpx; line-height: 1.55; }
.empty-action { display: flex; align-items: center; gap: 5rpx; margin-top: 22rpx; padding: 11rpx 16rpx; border: 1rpx solid rgba(36, 80, 90, .34); color: var(--green); font-size: 20rpx; }
</style>
