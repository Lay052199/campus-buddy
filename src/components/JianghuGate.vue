<template>
  <view class="gate-card" @tap="$emit('select')">
    <AssetImage :src="image" class="gate-art" width="100%" height="60rpx" mode="aspectFit" fallback-text="入口" />
    <view class="gate-caption"><text class="gate-title">{{ title }}</text><text class="gate-subtitle">{{ subtitle }}</text></view>
  </view>
</template>

<script setup lang="ts">
import AssetImage from "./AssetImage.vue";

defineProps<{ image: string; title: string; subtitle: string; count?: string }>();
defineEmits<{ select: [] }>();
</script>

<style lang="scss" scoped>
.gate-card { display: flex; align-items: center; flex-direction: column; height: 113rpx; min-height: 0; overflow: visible; background: transparent; }
.gate-art { width: 100%; height: 60rpx; min-height: 0; background: transparent; }
.gate-card :deep(.gate-art) { background: transparent; }
.gate-caption { display: flex; align-items: center; flex: 1; flex-direction: column; justify-content: center; min-height: 0; margin-top: 0; }
.gate-title { color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 23rpx; font-weight: 800; letter-spacing: 1rpx; line-height: 1.1; }
.gate-subtitle { margin-top: 2rpx; color: var(--muted); font-size: 15rpx; line-height: 1.15; }
</style>
