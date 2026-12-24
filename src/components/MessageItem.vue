<template>
  <view class="message-item" :class="{ unread }" @tap="$emit('select')">
    <AssetImage :src="image" class="message-art" width="112rpx" height="112rpx" fallback-text="信" />
    <view class="message-copy">
      <view class="message-title-row"><text class="message-title">{{ title }}</text><text class="message-time">{{ time }}</text></view>
      <text class="message-body">{{ body }}</text>
      <text v-if="related" class="message-related">{{ related }}</text>
    </view>
    <SealBadge v-if="unread" label="新" />
    <uni-icons type="arrow-right" size="14" color="#a38a65" />
  </view>
</template>

<script setup lang="ts">
import AssetImage from "./AssetImage.vue";
import SealBadge from "./SealBadge.vue";

withDefaults(defineProps<{ image: string; title: string; body: string; related?: string; time: string; unread?: boolean }>(), { unread: false });
defineEmits<{ select: [] }>();
</script>

<style lang="scss" scoped>
.message-item { display: flex; align-items: center; gap: 14rpx; min-height: 150rpx; padding: 14rpx 12rpx; border-bottom: 1rpx solid rgba(187, 165, 127, .32); }
.message-item.unread { background: rgba(255, 248, 229, .56); }
.message-art { flex: none; width: 112rpx; height: 112rpx; border: 1rpx solid rgba(143, 112, 69, .26); }
.message-copy { flex: 1; min-width: 0; }
.message-title-row { display: flex; align-items: baseline; justify-content: space-between; gap: 8rpx; }
.message-title { overflow: hidden; color: var(--ink); font-family: "Songti SC", serif; font-size: 25rpx; font-weight: 700; text-overflow: ellipsis; white-space: nowrap; }
.message-time { flex: none; color: var(--muted); font-size: 18rpx; }
.message-body { display: block; margin-top: 8rpx; overflow: hidden; color: var(--ink-soft); font-size: 20rpx; line-height: 1.5; text-overflow: ellipsis; white-space: nowrap; }
.message-related { display: block; margin-top: 8rpx; color: var(--gold); font-size: 18rpx; }
.seal-badge { flex: none; }
</style>
