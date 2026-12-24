<template>
  <view class="screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <view class="page-content list-content">
      <JianghuHeader :title="title" :subtitle="`${filteredItems.length} 条榜文 · 江湖分类`" :image="categoryImage" show-back compact />

      <view class="search-box">
        <uni-icons type="search" size="18" color="#84918b" />
        <input v-model="keyword" confirm-type="search" placeholder="搜索标题、地点或分类" />
        <text v-if="keyword" class="clear-search" @tap="keyword = ''">清除</text>
      </view>

      <scroll-view class="filter-scroll" scroll-x show-scrollbar="false">
        <view class="filter-inner">
          <view v-for="option in statusOptions" :key="option.key" class="filter-chip" :class="{ chosen: statusFilter === option.key }" @tap="statusFilter = option.key">
            {{ option.label }}
          </view>
        </view>
      </scroll-view>

      <view v-if="filteredItems.length" class="list-results">
        <ServiceCard v-for="item in filteredItems" :key="item.id" :item="item" @select="openDetail" />
      </view>
      <view v-else class="empty-state surface">
        <uni-icons type="search" size="28" color="#a2ada6" />
        <text class="empty-title">暂时没有符合条件的信息</text>
        <text class="muted-copy">调整筛选条件后再试</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import { onLoad } from "@dcloudio/uni-app";
import ServiceCard from "@/components/ServiceCard.vue";
import JianghuHeader from "@/components/JianghuHeader.vue";
import { assetPath } from "@/config/asset-manifest";
import { serviceItems, serviceMeta, type ServiceStatus, type ServiceType } from "@/data/mock";

const type = ref<ServiceType>("deal");
const keyword = ref("");
const statusFilter = ref<"all" | "active" | "pending" | "ended">("all");
const title = computed(() => serviceMeta[type.value].label);
const categoryImage = computed(() => {
  const images: Partial<Record<ServiceType, string>> = {
    deal: assetPath("newCategoryFood"), job: assetPath("newCategoryJob"), task: assetPath("newCategoryTask"), group: assetPath("newCategoryGroup"), discussion: assetPath("newCategoryDiscussion"), match: assetPath("newCategoryMatch"), used: assetPath("newCategoryPawnshop"), directory: assetPath("newCategoryDirectory"), info: assetPath("categoryInfo"), lost: assetPath("categoryLost"),
  };
  return images[type.value] || assetPath("discoverHeader");
});
const statusOptions = [
  { key: "all" as const, label: "全部" },
  { key: "active" as const, label: "进行中" },
  { key: "pending" as const, label: "待审核" },
  { key: "ended" as const, label: "已结束" },
];
const filteredItems = computed(() => serviceItems.filter((item) => {
  if (item.type !== type.value) return false;
  if (statusFilter.value !== "all" && item.status !== statusFilter.value) return false;
  const q = keyword.value.trim().toLowerCase();
  return !q || `${item.title} ${item.summary} ${item.location} ${item.category} ${item.publisher}`.toLowerCase().includes(q);
}));

onLoad((query) => {
  const incomingType = query?.type;
  if (typeof incomingType === "string" && incomingType in serviceMeta) type.value = incomingType as ServiceType;
  if (query?.keyword) keyword.value = String(query.keyword);
});

function goBack() {
  uni.navigateBack({ delta: 1 });
}
function openDetail(id: string) {
  uni.navigateTo({ url: `/pages/service-detail/index?id=${id}` });
}
</script>

<style lang="scss" scoped>
.list-content { padding-top: 26rpx; }
.page-topbar { justify-content: flex-start; }
.back-button { display: flex; align-items: center; justify-content: center; flex-shrink: 0; width: 62rpx; height: 62rpx; margin-right: 10rpx; border: 1rpx solid var(--line); border-radius: 50%; background: #fff; }
.list-heading { flex: 1; min-width: 0; }
.list-heading .page-title { font-size: 32rpx; }
.list-heading .page-kicker { margin-top: 4rpx; }
.clear-search { margin-left: 10rpx; color: var(--green); font-size: 21rpx; }
.filter-scroll { margin: 20rpx -30rpx 18rpx; white-space: nowrap; }
.filter-inner { display: inline-flex; padding: 0 30rpx; }
.filter-chip { margin-right: 10rpx; padding: 12rpx 20rpx; border: 1rpx solid var(--line); border-radius: 2rpx; background: rgba(252, 248, 236, 0.86); color: var(--ink-soft); font-size: 21rpx; }
.filter-chip.chosen { border-color: var(--red); background: var(--red-pale); color: var(--red); font-weight: 600; }
.list-results { margin-top: 10rpx; }
.empty-state { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 310rpx; }
.empty-title { margin: 16rpx 0 7rpx; color: var(--ink-soft); font-size: 25rpx; }
</style>
