<template>
  <view class="screen screen-with-tabs">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <view class="page-content profile-content">
      <JianghuHeader title="名帖" :subtitle="`${brand.name} · 山高水长，终会和更好的自己相遇`" :image="assetPath('profileHeader')" :image-opacity="0.94" image-mode="aspectFit" badge="我的" />
      <view class="profile-hero">
        <view class="profile-hero-frame">
          <AssetImage :src="assetPath('profileCard')" class="profile-hero-art" fill mode="aspectFit" fallback-text="个人名帖" />
          <view class="edit-profile" @tap="editProfile">编辑资料 ›</view>
        </view>
      </view>

      <view class="stats-art">
        <AssetImage :src="assetPath('profileStats')" class="section-art" fill :opacity="0.82" mode="aspectFit" fallback-text="数据" />
        <view class="stats-hit-grid"><view v-for="stat in stats" :key="stat.label" class="stats-hit" @tap="openRecord(stat.label)" /></view>
      </view>

      <view class="services-art">
        <AssetImage :src="assetPath('profileServices')" class="section-art" fill :opacity="0.82" mode="aspectFit" fallback-text="我的服务" />
        <view class="service-hit-list"><view v-for="entry in services" :key="entry.title" class="service-hit" @tap="openService(entry.title)" /></view>
      </view>

      <view class="settings-art">
        <AssetImage :src="assetPath('profileSettings')" class="section-art" fill :opacity="0.82" mode="aspectFit" fallback-text="更多设置" />
        <view class="setting-hit-list"><view v-for="entry in settings" :key="entry.label" class="setting-hit" @tap="openSetting(entry.label)" /></view>
      </view>
      <text class="profile-footnote">{{ brand.school }} · {{ brand.college }} · {{ brand.name }}</text>
    </view>
    <BottomTabs active="me" />
  </view>
</template>

<script setup lang="ts">
import BottomTabs from "@/components/BottomTabs.vue";
import AssetImage from "@/components/AssetImage.vue";
import JianghuHeader from "@/components/JianghuHeader.vue";
import { assetPath } from "@/config/asset-manifest";
import { brand } from "@/config/brand";
import type { ServiceStatus } from "@/data/mock";

const stats = [{ label: "我的发布", value: "12", note: "发起了 12 个需求" }, { label: "申请 / 接单", value: "8", note: "进行中 2 · 已完成 6" }, { label: "我的收藏", value: "26", note: "收藏了 26 个内容" }];
const services: { title: string; description: string; image: string; status: ServiceStatus }[] = [
  { title: "兼职申请", description: "我申请的兼职岗位", image: assetPath("categoryJob"), status: "ongoing" },
  { title: "互助任务", description: "我发布或参与的互助", image: assetPath("summaryHelp"), status: "ongoing" },
  { title: "优惠参与", description: "我参与的校园优惠活动", image: assetPath("categoryFood"), status: "complete" },
  { title: "二手闲置", description: "我发布或购买的二手物品", image: assetPath("categoryUsed"), status: "active" },
];
const settings = [{ label: "我的收藏", icon: "star" }, { label: "帮助与反馈", icon: "help" }, { label: "举报记录", icon: "info" }, { label: "隐私设置", icon: "gear" }];

function editProfile() { uni.navigateTo({ url: "/pages/me/edit" }); }
function openRecord(label: string) {
  const views: Record<string, string> = { "我的发布": "posts", "申请 / 接单": "applications", "我的收藏": "favorites" };
  uni.navigateTo({ url: `/pages/me/records?view=${views[label] || "posts"}` });
}
function openService(title: string) {
  const views: Record<string, string> = { "兼职申请": "job", "互助任务": "task", "优惠参与": "deal", "二手闲置": "used" };
  uni.navigateTo({ url: `/pages/me/services?type=${views[title] || "job"}` });
}
function openSetting(label: string) {
  if (label === "我的收藏") {
    uni.navigateTo({ url: "/pages/me/records?view=favorites" });
    return;
  }
  const views: Record<string, string> = { "帮助与反馈": "help", "举报记录": "reports", "隐私设置": "privacy" };
  uni.navigateTo({ url: `/pages/me/settings?view=${views[label] || "help"}` });
}
</script>

<style lang="scss" scoped>
.profile-content { padding-top: 18rpx; }
.profile-content :deep(.jianghu-header) { min-height: 190rpx; margin-bottom: 14rpx; padding-top: 18rpx; padding-bottom: 14rpx; }
.profile-hero, .stats-art, .services-art, .settings-art { position: relative; overflow: hidden; border: 1rpx solid rgba(187, 165, 127, .32); border-radius: 6rpx; background: rgba(255, 248, 229, .56); box-shadow: var(--paper-shadow); }
.profile-hero { height: 274rpx; margin-top: 2rpx; border: 1rpx solid rgba(118, 92, 53, .28); background: var(--paper); box-shadow: var(--paper-shadow); }
.profile-hero-frame { position: relative; width: 100%; max-width: 690rpx; height: 100%; margin: 0 auto; }
.edit-profile { position: absolute; z-index: 2; top: 28rpx; right: 28rpx; display: flex; align-items: center; justify-content: center; box-sizing: border-box; width: 120rpx; height: 42rpx; border: 1rpx solid rgba(181, 138, 74, .52); border-radius: 999rpx; background: rgba(255, 250, 240, .46); color: #8b714d; font-size: 17rpx; line-height: 1; white-space: nowrap; }
.stats-art { height: 161rpx; margin-top: 16rpx; }
.stats-hit-grid { position: absolute; inset: 0; display: grid; grid-template-columns: repeat(3, 1fr); }
.stats-hit { min-width: 0; }
.services-art { height: 443rpx; margin-top: 24rpx; }
.service-hit-list { position: absolute; top: 17%; right: 0; bottom: 0; left: 0; display: grid; grid-template-rows: repeat(4, 1fr); }
.service-hit { min-height: 0; }
.settings-art { height: 257rpx; margin-top: 24rpx; }
.setting-hit-list { position: absolute; top: 16%; right: 0; bottom: 0; left: 0; display: grid; grid-template-rows: repeat(4, 1fr); }
.setting-hit { min-height: 0; }
.profile-footnote { display: block; padding: 28rpx 0 6rpx; color: #a2947e; font-size: 18rpx; text-align: center; }
</style>
