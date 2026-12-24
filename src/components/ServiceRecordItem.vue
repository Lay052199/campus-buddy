<template>
  <view class="record-item" @tap="$emit('select')">
    <AssetImage :src="image" class="record-art" width="102rpx" height="94rpx" fallback-text="帖" />
    <view class="record-copy"><text class="record-title">{{ title }}</text><text class="record-desc">{{ description }}</text></view>
    <view class="record-state"><StatusLabel :status="status" /><uni-icons type="arrow-right" size="14" color="#a38a65" /></view>
  </view>
</template>

<script setup lang="ts">
import AssetImage from "./AssetImage.vue";
import StatusLabel from "./StatusLabel.vue";
import type { ServiceStatus } from "@/data/mock";

defineProps<{ image: string; title: string; description: string; status: ServiceStatus }>();
defineEmits<{ select: [] }>();
</script>

<style lang="scss" scoped>
.record-item { display: flex; align-items: center; gap: 14rpx; min-height: 128rpx; padding: 12rpx 0; border-bottom: 1rpx solid rgba(187, 165, 127, .32); }
.record-item:last-child { border-bottom: 0; }
.record-art { flex: none; width: 102rpx; height: 94rpx; }
.record-copy { flex: 1; min-width: 0; }
.record-title { display: block; color: var(--ink); font-family: "Songti SC", serif; font-size: 24rpx; font-weight: 700; }
.record-desc { display: block; margin-top: 7rpx; color: var(--muted); font-size: 19rpx; line-height: 1.4; }
.record-state { display: flex; align-items: center; gap: 8rpx; flex: none; }
</style>
