<template>
  <view class="service-card surface" @tap="$emit('select', item.id)">
    <view class="card-topline">
      <view class="type-line">
        <uni-icons :type="meta.icon" size="15" :color="iconColor" />
        <text>{{ meta.label }} · {{ item.category }}</text>
      </view>
      <StatusLabel :status="item.status" />
    </view>
    <view class="card-title"><text class="seal-mark">帖</text>{{ item.title }}</view>
    <view class="card-summary">{{ item.summary }}</view>
    <view class="card-bottom">
      <view class="meta-line">
        <uni-icons type="location" size="13" color="#89968f" />
        <text>{{ item.location }}</text>
      </view>
      <text v-if="item.reward || item.price" class="card-value">{{ item.reward || item.price }}</text>
    </view>
    <view class="publisher-line">
      <text>{{ item.publisher }}</text>
      <text class="publisher-state">{{ item.publisherStatus }}</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed } from "vue";
import StatusLabel from "./StatusLabel.vue";
import { serviceMeta, type ServiceItem } from "@/data/mock";

const props = defineProps<{ item: ServiceItem }>();
defineEmits<{ select: [id: string] }>();
const meta = computed(() => serviceMeta[props.item.type]);
const iconColor = computed(() => props.item.type === "deal" || props.item.type === "lost" ? "#d47b37" : props.item.type === "job" || props.item.type === "info" ? "#4f7d9b" : "#237a59");
</script>

<style lang="scss" scoped>
.service-card {
  margin-bottom: 16rpx;
  padding: 24rpx 22rpx 20rpx;
  background: var(--paper);
  background-image: linear-gradient(90deg, rgba(170, 129, 67, 0.08), transparent 28%);
}

.card-topline,
.card-bottom,
.type-line,
.meta-line,
.publisher-line {
  display: flex;
  align-items: center;
}

.card-topline,
.card-bottom,
.publisher-line {
  justify-content: space-between;
}

.type-line,
.meta-line {
  gap: 8rpx;
  color: var(--ink-soft);
  font-size: 21rpx;
}

.card-title {
  margin-top: 18rpx;
  color: var(--ink);
  font-size: 29rpx;
  font-weight: 650;
  line-height: 1.45;
  word-break: break-all;
  font-family: "Songti SC", "STSong", serif;
}
.seal-mark { display: inline-flex; align-items: center; justify-content: center; width: 34rpx; height: 34rpx; margin-right: 10rpx; border: 2rpx solid var(--red); border-radius: 3rpx; color: var(--red); font-family: "Songti SC", serif; font-size: 18rpx; font-weight: 700; vertical-align: 3rpx; transform: rotate(-4deg); }

.card-summary {
  margin-top: 7rpx;
  color: var(--ink-soft);
  font-size: 23rpx;
  line-height: 1.5;
}

.card-bottom {
  margin-top: 20rpx;
}

.card-value {
  flex-shrink: 0;
  margin-left: 14rpx;
  color: var(--orange);
  font-size: 25rpx;
  font-weight: 700;
}

.publisher-line {
  margin-top: 16rpx;
  padding-top: 14rpx;
  border-top: 1rpx solid var(--line);
  color: var(--muted);
  font-size: 20rpx;
  gap: 10rpx;
}

.publisher-state {
  flex-shrink: 0;
  color: #88958f;
}
</style>
