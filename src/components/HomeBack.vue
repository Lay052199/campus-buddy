<template>
  <view class="home-back" @tap="goHome">
    <uni-icons type="arrow-left" size="18" color="#263f3b" />
    <text>江湖</text>
  </view>
</template>

<script setup lang="ts">
function goHome() {
  uni.reLaunch({ url: "/pages/home/index" });
}
</script>

<style lang="scss" scoped>
.home-back { display: flex; align-items: center; gap: 4rpx; min-width: 86rpx; height: 62rpx; padding: 0 8rpx; border: 1rpx solid var(--line); background: rgba(252, 248, 236, 0.82); color: var(--ink); font-family: "Songti SC", serif; font-size: 21rpx; box-shadow: 2rpx 3rpx 0 rgba(112, 84, 59, 0.08); }
</style>
