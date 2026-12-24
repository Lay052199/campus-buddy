<template>
  <view class="screen profile-sub-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <ProfilePageTopbar :title="currentTab.label" subtitle="我的服务记录" />
    <scroll-view scroll-y class="subpage-scroll">
      <view class="page-content services-content">
        <view class="service-tabs">
          <view v-for="tab in tabs" :key="tab.key" class="service-tab" :class="{ chosen: activeType === tab.key }" @tap="activeType = tab.key">{{ tab.label }}</view>
        </view>
        <view class="list-heading"><view><text class="list-title">{{ currentTab.label }}</text><text class="list-caption">{{ currentTab.description }}</text></view><text class="list-count">{{ entries.length }} 条</text></view>

        <view v-if="entries.length" class="service-records surface">
          <ServiceRecordItem v-for="entry in entries" :key="entry.item.id + entry.description" :image="imageFor(entry.item)" :title="entry.item.title" :description="entry.description" :status="entry.status" @select="openDetail(entry.item.id)" />
        </view>
        <view v-else class="empty-state surface">
          <uni-icons type="folder-add" size="30" color="#a38a65" />
          <text class="empty-title">还没有{{ currentTab.label }}记录</text>
          <text class="empty-copy">参与对应的校园榜文后，进度会整理在这里。</text>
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

type ServiceView = "job" | "task" | "deal" | "used";
interface ServiceEntry { item: ServiceItem; status: ServiceStatus; description: string; }
const tabs: { key: ServiceView; label: string; description: string }[] = [
  { key: "job", label: "兼职申请", description: "申请岗位与审核进度" },
  { key: "task", label: "互助任务", description: "接单、求助与任务进度" },
  { key: "deal", label: "优惠参与", description: "已参与的校园优惠" },
  { key: "used", label: "二手闲置", description: "发布或购买的闲置物品" },
];
const activeType = ref<ServiceView>("job");
const currentTab = computed(() => tabs.find((tab) => tab.key === activeType.value) || tabs[0]);
const entries = computed<ServiceEntry[]>(() => {
  const records: Record<ServiceView, { id: string; status: ServiceStatus; description: string }[]> = {
    job: [
      { id: "job-01", status: "ongoing", description: "已提交申请 · 等待招聘方回复" },
      { id: "job-02", status: "pending", description: "已投递申请 · 资料审核中" },
    ],
    task: [
      { id: "task-01", status: "ongoing", description: "已接单 · 等待任务交接" },
      { id: "task-02", status: "complete", description: "任务已完成 · 已确认" },
    ],
    deal: [
      { id: "deal-01", status: "active", description: "已参与 · 今日有效" },
      { id: "deal-02", status: "complete", description: "已使用 · 本周优惠" },
    ],
    used: [
      { id: "used-01", status: "active", description: "我发布的闲置 · 等待联系" },
      { id: "used-02", status: "complete", description: "交易已完成 · 已归档" },
    ],
  };
  return records[activeType.value].flatMap((record) => {
    const item = serviceItems.find((service) => service.id === record.id);
    return item ? [{ item, status: record.status, description: record.description }] : [];
  });
});

onLoad((query) => {
  const type = String(query?.type || "job") as ServiceView;
  if (tabs.some((tab) => tab.key === type)) activeType.value = type;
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
.services-content { padding-top: 22rpx; }
.service-tabs { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border: 1rpx solid rgba(181, 138, 74, .42); background: rgba(255, 250, 240, .42); }
.service-tab { display: flex; align-items: center; justify-content: center; min-height: 72rpx; padding: 6rpx 2rpx; color: var(--ink-soft); font-size: 18rpx; text-align: center; white-space: nowrap; }
.service-tab + .service-tab { border-left: 1rpx solid rgba(181, 138, 74, .25); }
.service-tab.chosen { background: rgba(169, 68, 50, .9); color: #fffaf0; font-family: "Songti SC", serif; font-weight: 650; }
.list-heading { display: flex; align-items: center; justify-content: space-between; margin: 25rpx 2rpx 12rpx; }
.list-heading view { display: flex; flex-direction: column; min-width: 0; }
.list-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 25rpx; font-weight: 700; }
.list-caption { margin-top: 5rpx; color: var(--muted); font-size: 18rpx; }
.list-count { flex: none; color: var(--muted); font-size: 18rpx; }
.service-records { padding: 0 20rpx; background: rgba(255, 250, 240, .68); }
.empty-state { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 360rpx; padding: 34rpx; background: rgba(255, 250, 240, .62); text-align: center; }
.empty-title { margin-top: 18rpx; color: var(--ink); font-family: "Songti SC", serif; font-size: 25rpx; font-weight: 700; }
.empty-copy { margin-top: 8rpx; color: var(--muted); font-size: 19rpx; line-height: 1.55; }
.empty-action { display: flex; align-items: center; gap: 5rpx; margin-top: 22rpx; padding: 11rpx 16rpx; border: 1rpx solid rgba(36, 80, 90, .34); color: var(--green); font-size: 20rpx; }
</style>
