<template>
  <view class="asset-wrap" :class="{ 'is-failed': failed, 'is-filled': fill, 'is-rounded': rounded }" :style="wrapStyle">
    <image v-if="!failed" class="asset-image" :src="src" :mode="mode" @error="failed = true" />
    <view v-else class="asset-fallback">
      <text>{{ fallbackText }}</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref, watch } from "vue";

const props = withDefaults(defineProps<{
  src: string;
  mode?: "scaleToFill" | "aspectFit" | "aspectFill" | "widthFix" | "heightFix";
  width?: string;
  height?: string;
  fill?: boolean;
  rounded?: boolean;
  opacity?: number;
  fallbackText?: string;
}>(), {
  mode: "aspectFill",
  fill: false,
  rounded: false,
  fallbackText: "江湖留白",
});

const failed = ref(false);
watch(() => props.src, () => { failed.value = false; });
const wrapStyle = computed(() => ({
  ...(props.width ? { width: props.width } : {}),
  ...(props.height ? { height: props.height } : {}),
  ...(props.opacity !== undefined ? { opacity: props.opacity } : {}),
}));
</script>

<style lang="scss" scoped>
.asset-wrap { display: block; position: relative; overflow: hidden; background: var(--paper-deep); }
.asset-wrap.is-filled { position: absolute; top: 0; right: 0; bottom: 0; left: 0; width: 100%; height: 100%; }
.asset-wrap.is-rounded { border-radius: 50%; }
.asset-image { display: block; width: 100%; height: 100%; }
.asset-fallback { display: flex; align-items: center; justify-content: center; width: 100%; height: 100%; background: linear-gradient(135deg, rgba(244, 234, 212, .95), rgba(226, 216, 193, .8)); color: var(--muted); font-family: "Songti SC", serif; font-size: 20rpx; }
</style>
