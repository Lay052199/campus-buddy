<template>
  <view class="jianghu-header" :class="{ compact }">
    <view v-if="showBack" class="header-back" @tap="goBack">
      <uni-icons type="arrow-left" size="21" color="#182b2d" />
      <text>返回江湖</text>
    </view>
    <AssetImage v-if="image" class="header-art" :src="image" :mode="imageMode" fill :opacity="imageOpacity" fallback-text="江湖" />
    <view v-if="image && imageBackHit" class="header-image-back-hit" @tap="goBack" />
    <view v-if="!image" class="header-copy">
      <text class="header-title">{{ title }}</text>
      <text v-if="subtitle" class="header-subtitle">{{ subtitle }}</text>
    </view>
    <view v-if="badge" class="header-badge">{{ badge }}</view>
  </view>
</template>

<script setup lang="ts">
import AssetImage from "./AssetImage.vue";

withDefaults(defineProps<{
  title: string;
  subtitle?: string;
  badge?: string;
  image?: string;
  imageOpacity?: number;
  imageMode?: "scaleToFill" | "aspectFit" | "aspectFill" | "widthFix" | "heightFix";
  showBack?: boolean;
  imageBackHit?: boolean;
  compact?: boolean;
}>(), { showBack: false, compact: false, imageMode: "aspectFill", imageOpacity: 0.82 });

function goBack() {
  uni.navigateBack({ delta: 1 });
}
</script>

<style lang="scss" scoped>
.jianghu-header { position: relative; min-height: 220rpx; margin: -22rpx -30rpx 22rpx; padding: 28rpx 30rpx 22rpx; overflow: hidden; border-bottom: 1rpx solid rgba(116, 89, 50, .22); background: rgba(244, 234, 212, .72); }
.jianghu-header.compact { min-height: 152rpx; }
.header-copy { position: relative; z-index: 1; display: flex; flex-direction: column; align-items: center; padding-top: 42rpx; text-align: center; }
.header-title { color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 48rpx; font-weight: 800; letter-spacing: 7rpx; }
.header-subtitle { margin-top: 8rpx; color: #6e5c46; font-size: 21rpx; letter-spacing: 3rpx; }
.header-back { position: relative; z-index: 2; display: flex; align-items: center; gap: 8rpx; color: var(--ink); font-family: "Songti SC", serif; font-size: 23rpx; }
.header-image-back-hit { position: absolute; z-index: 2; top: 0; left: 0; width: 82rpx; height: 132rpx; background: transparent; }
.header-badge { position: absolute; z-index: 2; top: 32rpx; right: 30rpx; padding: 7rpx 12rpx; border: 1rpx solid var(--gold); color: var(--gold); font-family: "Songti SC", serif; font-size: 18rpx; transform: rotate(4deg); }
</style>
