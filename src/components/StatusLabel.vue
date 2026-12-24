<template>
  <text class="status-label" :class="`tone-${tone}`">{{ label }}</text>
</template>

<script setup lang="ts">
import { computed } from "vue";
import { statusMeta, type ServiceStatus } from "@/data/mock";

const props = defineProps<{ status: ServiceStatus }>();
const label = computed(() => statusMeta[props.status].label);
const tone = computed(() => statusMeta[props.status].tone);
</script>

<style lang="scss" scoped>
.status-label {
  display: inline-flex;
  align-items: center;
  min-height: 36rpx;
  padding: 0 12rpx;
  border-radius: 2rpx;
  border: 1rpx solid currentColor;
  border-radius: 2rpx;
  font-size: 20rpx;
  line-height: 1.3;
  white-space: nowrap;
  font-family: "Songti SC", "STSong", serif;
  letter-spacing: 1rpx;
}

.tone-green { background: var(--green-pale); color: var(--green); }
.tone-blue { background: var(--blue-pale); color: var(--blue); }
.tone-muted { background: #eee8dc; color: #7c7060; }
</style>
