<template>
  <view class="message-section paper-card">
    <view class="section-title-row"><view class="section-title-mark">卷</view><text class="section-title">{{ title }}</text><view class="section-line" /><text class="section-action">查看全部 ›</text></view>
    <slot />
  </view>
</template>

<script setup lang="ts">
defineProps<{ title: string; image?: string }>();
</script>

<style lang="scss" scoped>
.message-section { margin-bottom: 18rpx; padding: 0 13rpx; overflow: hidden; }
.section-title-row { display: flex; align-items: center; gap: 9rpx; min-height: 76rpx; border-bottom: 1rpx solid rgba(187, 165, 127, .32); }
.section-title-mark { display: flex; align-items: center; justify-content: center; width: 42rpx; height: 42rpx; border: 1rpx solid var(--gold); color: var(--gold); font-family: "Songti SC", serif; font-size: 19rpx; transform: rotate(-4deg); }
.section-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 28rpx; font-weight: 800; }
.section-line { flex: 1; height: 1rpx; background: rgba(187, 165, 127, .4); }
.section-action { color: var(--muted); font-size: 18rpx; }
</style>
