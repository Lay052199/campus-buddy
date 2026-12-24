<template>
  <view class="profile-topbar">
    <view class="profile-back" aria-label="返回名帖" @tap="goBack">
      <uni-icons type="arrow-left" size="20" color="#182b2d" />
    </view>
    <view class="topbar-copy">
      <text class="topbar-title">{{ title }}</text>
      <text v-if="subtitle" class="topbar-subtitle">{{ subtitle }}</text>
    </view>
    <view class="topbar-action"><slot name="action" /></view>
  </view>
</template>

<script setup lang="ts">
defineProps<{ title: string; subtitle?: string }>();

function goBack() {
  const pages = getCurrentPages();
  if (pages.length > 1) uni.navigateBack({ delta: 1 });
  else uni.reLaunch({ url: "/pages/me/index" });
}
</script>

<style lang="scss" scoped>
.profile-topbar { position: relative; display: flex; flex: none; align-items: center; height: 96rpx; padding: 0 22rpx; border-bottom: 1rpx solid rgba(118, 92, 53, .24); background: rgba(250, 244, 232, .84); box-shadow: 0 5rpx 15rpx rgba(62, 49, 32, .05); }
.profile-back, .topbar-action { display: flex; flex: none; align-items: center; justify-content: center; width: 62rpx; height: 62rpx; }
.profile-back { border: 1rpx solid rgba(181, 138, 74, .48); background: rgba(255, 250, 240, .5); }
.topbar-copy { display: flex; flex: 1; flex-direction: column; align-items: center; min-width: 0; }
.topbar-title { overflow: hidden; max-width: 100%; color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 30rpx; font-weight: 700; text-overflow: ellipsis; white-space: nowrap; }
.topbar-subtitle { margin-top: 4rpx; color: var(--muted); font-size: 17rpx; line-height: 1.2; }
</style>
