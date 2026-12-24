<template>
  <view class="screen screen-with-tabs home-screen">
    <image class="screen-background-art screen-scroll-background" src="/static/jiangnan-bg.png" mode="aspectFill" />
    <view class="home-content">
      <view class="new-home-hero">
        <AssetImage :src="assetPath('newHomeTop')" class="new-home-top-art" fill :opacity="0.32" fallback-text="人在商湖" />
        <view class="new-home-top-mask" />
        <view class="brand-lockup"><text class="brand-name">{{ brand.name }}</text><text class="brand-caption">江湖 · {{ brand.college }}校园搭子</text></view>
        <picker class="campus-picker-wrap" :range="campusOptions" :value="campusIndex" @change="changeCampus">
          <view class="campus-picker"><uni-icons type="location" size="16" color="#a94432" /><text>{{ brand.school }} · {{ brand.college }} · {{ state.campus }}</text><uni-icons type="bottom" size="13" color="#776f62" /></view>
        </picker>
        <view class="home-search search-box" @tap="openDiscover">
          <uni-icons type="search" size="19" color="#8d7659" />
          <input v-model="keyword" placeholder="搜索搭子、活动、好物…" @confirm="openSearch" />
        </view>
      </view>

      <view class="scroll-banner" @tap="openDiscover">
        <AssetImage :src="assetPath('newHomeBanner')" class="banner-art" fill fallback-text="今日榜文" />
      </view>

      <view class="section-heading"><text class="section-title">八方快捷入口</text><text class="section-action" @tap="openDiscover">查看百事 <uni-icons type="arrow-right" size="12" color="#9a805d" /></text></view>
      <view class="gate-grid">
        <JianghuGate v-for="gate in gates" :key="gate.title" :image="assetPath(gate.asset)" :title="gate.title" :subtitle="gate.subtitle" @select="openGate(gate.type)" />
      </view>

      <view v-for="recommendation in recommendations" :key="recommendation.title" class="recommendation-section">
        <view class="section-heading"><text class="section-title">{{ recommendation.title }}</text><text class="section-caption">{{ recommendation.caption }}</text><text class="section-action" @tap="openGate(recommendation.type)">查看更多 ›</text></view>
        <view class="recommendation-grid">
          <view v-for="card in recommendation.cards" :key="card.asset" class="recommendation-card" @tap="openGate(recommendation.type)">
            <AssetImage :src="assetPath(card.asset)" width="100%" :height="recommendation.type === 'task' ? '172rpx' : recommendation.type === 'used' ? '149rpx' : '206rpx'" mode="aspectFit" :class="['recommendation-art', recommendation.type === 'task' ? 'help-art' : '', recommendation.type === 'used' ? 'goods-art' : '']" fallback-text="榜文" />
          </view>
        </view>
      </view>

      <view class="section-heading"><text class="section-title">最近更新</text><text class="section-action" @tap="openDiscover">查看全部 <uni-icons type="arrow-right" size="12" color="#9a805d" /></text></view>
      <view class="recent-list">
        <view v-for="post in recentPosts" :key="post.id" class="recent-row" @tap="openDetail(post.id)">
          <AssetImage :src="assetPath(recentAsset(post.type))" class="recent-thumb" width="66rpx" height="58rpx" mode="aspectFit" fallback-text="榜" />
          <SealBadge :label="serviceMeta[post.type].gate" tone="red" />
          <view class="recent-copy"><text class="recent-title">{{ post.title }}</text><text class="recent-meta">{{ post.summary }} · {{ post.updatedAt }}</text></view>
          <view class="recent-stats"><text>◉ {{ post.views || 0 }}</text><text>▢ {{ post.comments || 0 }}</text></view>
        </view>
      </view>
    </view>
    <BottomTabs active="home" />
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import BottomTabs from "@/components/BottomTabs.vue";
import AssetImage from "@/components/AssetImage.vue";
import JianghuGate from "@/components/JianghuGate.vue";
import SealBadge from "@/components/SealBadge.vue";
import { assetPath } from "@/config/asset-manifest";
import { brand, campusOptions } from "@/config/brand";
import { serviceItems, serviceMeta, type ServiceType } from "@/data/mock";
import { useAppStore } from "@/stores/app";

const { state, setCampus } = useAppStore();
const keyword = ref("");
const campusIndex = computed(() => campusOptions.indexOf(state.campus));
const todayLabel = computed(() => new Date().toLocaleDateString("zh-CN", { month: "numeric", day: "numeric" }));
const gates: { type: ServiceType; title: string; subtitle: string; asset: keyof typeof import("@/config/asset-manifest").assets; count: string }[] = [
  { type: "job", title: "找东家", subtitle: "求职招聘", asset: "newGateJobCutout", count: "12" },
  { type: "task", title: "镖局", subtitle: "校园跑腿", asset: "newGateTaskCutout", count: "8" },
  { type: "discussion", title: "茶话会", subtitle: "校园讨论", asset: "newGateDiscussionCutout", count: "26" },
  { type: "deal", title: "瓦市", subtitle: "吃饭优惠", asset: "newGateFoodCutout", count: "18" },
  { type: "group", title: "拼一刀", subtitle: "团购拼单", asset: "newGateGroupCutout", count: "6" },
  { type: "match", title: "找搭子", subtitle: "兴趣匹配", asset: "newGateMatchCutout", count: "24" },
  { type: "used", title: "典当行", subtitle: "二手闲置", asset: "newGatePawnshopCutout", count: "15" },
  { type: "directory", title: "龙虎榜", subtitle: "商学院名录", asset: "newGateDirectoryCutout", count: "32" },
];
const recommendations: { title: string; caption: string; type: ServiceType; cards: { asset: keyof typeof import("@/config/asset-manifest").assets }[] }[] = [
  { title: "正在招募", caption: "志同道合 · 即刻出发", type: "job", cards: [{ asset: "newRecruitingLeft" }, { asset: "newRecruitingRight" }] },
  { title: "附近互助", caption: "举手之劳 · 江湖有情", type: "task", cards: [{ asset: "newHelpLeftCard" }, { asset: "newHelpRightCard" }] },
  { title: "今日好物", caption: "闲置流转 · 好物相遇", type: "used", cards: [{ asset: "newGoodsLeft" }, { asset: "newGoodsRight" }] },
];
const recentPosts = computed(() => serviceItems.slice(0, 5));

function changeCampus(event: { detail: { value: string } }) {
  setCampus(campusOptions[Number(event.detail.value)]);
  uni.showToast({ title: `已切换至${state.campus}`, icon: "none" });
}
function openDiscover() { uni.reLaunch({ url: "/pages/discover/index" }); }
function openSearch() { uni.reLaunch({ url: `/pages/discover/index?keyword=${encodeURIComponent(keyword.value)}` }); }
function openGate(type: ServiceType) { uni.navigateTo({ url: `/pages/service-list/index?type=${type}` }); }
function openDetail(id: string) { uni.navigateTo({ url: `/pages/service-detail/index?id=${id}` }); }
function recentAsset(type: ServiceType): keyof typeof import("@/config/asset-manifest").assets {
  if (type === "job") return "newGateJobCutout";
  if (type === "task") return "newGateTaskCutout";
  if (type === "used") return "newGatePawnshopCutout";
  if (type === "deal") return "newGateFoodCutout";
  return "newGateDiscussionCutout";
}
</script>

<style lang="scss" scoped>
.home-content { padding: 16rpx 28rpx 38rpx; }
.new-home-hero { position: relative; min-height: 286rpx; overflow: hidden; background: transparent; }
.new-home-top-art { position: absolute; inset: 0; width: 100%; height: 100%; opacity: .32; }
.new-home-top-mask { position: absolute; inset: 0; background: rgba(251, 246, 233, .64); }
.brand-lockup { position: relative; z-index: 2; padding: 30rpx 22rpx 0; }
.brand-name { display: block; color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 60rpx; font-weight: 800; letter-spacing: 5rpx; line-height: 1; }
.brand-caption { display: block; margin-top: 10rpx; color: var(--ink-soft); font-family: "Songti SC", serif; font-size: 23rpx; letter-spacing: 3rpx; }
.campus-picker-wrap { position: absolute; z-index: 3; top: 22rpx; right: 18rpx; max-width: 51%; }
.campus-picker { display: flex; align-items: center; gap: 5rpx; padding: 7rpx 10rpx; border-bottom: 1rpx solid rgba(118, 92, 53, .35); color: var(--ink-soft); font-size: 17rpx; white-space: nowrap; }
.home-search { position: absolute; z-index: 3; right: 18rpx; bottom: 22rpx; left: 18rpx; height: 68rpx; background: rgba(255, 250, 240, .9); }
.home-search input { flex: 1; min-width: 0; margin-left: 12rpx; color: var(--ink); font-size: 22rpx; }
.scroll-banner { position: relative; min-height: 92rpx; margin-top: 14rpx; overflow: hidden; border: 1rpx solid rgba(118, 92, 53, .32); box-shadow: var(--paper-shadow); }
.banner-art { position: absolute; inset: 0; width: 100%; height: 100%; }
.banner-copy { position: relative; z-index: 1; display: flex; align-items: flex-start; flex-direction: column; padding: 24rpx 112rpx 18rpx 104rpx; }
.banner-title { color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 30rpx; font-weight: 700; letter-spacing: 4rpx; }
.banner-subtitle { margin-top: 7rpx; color: var(--muted); font-size: 17rpx; }
.section-heading { display: flex; align-items: baseline; justify-content: space-between; gap: 10rpx; margin: 28rpx 0 14rpx; }
.section-title { flex: none; font-size: 30rpx; }
.section-caption { flex: 1; min-width: 0; color: var(--muted); font-family: "Songti SC", serif; font-size: 18rpx; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.section-action { display: flex; align-items: center; gap: 4rpx; flex: none; color: var(--gold); font-size: 18rpx; }
.gate-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10rpx; }
.gate-grid :deep(.gate-card) { height: 113rpx; min-height: 0; border: 0; box-shadow: none; }
.gate-grid :deep(.gate-art) { min-height: 0; }
.recommendation-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12rpx; }
.recommendation-card { overflow: hidden; min-width: 0; border: 1rpx solid rgba(118, 92, 53, .25); background: var(--paper); box-shadow: var(--paper-shadow); }
.recommendation-art { display: block; }
.recommendation-section + .recommendation-section { margin-top: 4rpx; }
.recent-list { overflow: hidden; border: 1rpx solid rgba(187, 165, 127, .26); background: transparent; box-shadow: var(--paper-shadow); }
.recent-row { display: flex; align-items: center; gap: 10rpx; min-height: 126rpx; padding: 13rpx 12rpx; border-bottom: 1rpx solid rgba(187, 165, 127, .32); background: rgba(255, 248, 229, .56); }
.recent-row:last-child { border-bottom: 0; }
.recent-thumb { flex: none; background: transparent; }
.recent-row .seal-badge { flex: none; min-width: 58rpx; }
.recent-copy { flex: 1; min-width: 0; }
.recent-title, .recent-meta { display: block; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.recent-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 22rpx; font-weight: 700; }
.recent-meta { margin-top: 5rpx; color: var(--muted); font-size: 17rpx; }
.recent-stats { display: flex; flex-direction: column; gap: 5rpx; flex: none; color: var(--muted); font-size: 16rpx; }
</style>
