<template>
  <view class="paper-card" :class="`tone-${tone}`"><slot /></view>
</template>

<script setup lang="ts">
withDefaults(defineProps<{ tone?: "paper" | "wood" | "jade" }>(), { tone: "paper" });
</script>

<style lang="scss" scoped>
.paper-card { border: 1rpx solid rgba(118, 92, 53, .34); background: rgba(255, 250, 240, .92); box-shadow: var(--paper-shadow); }
.tone-wood { border-color: rgba(74, 41, 29, .65); background: rgba(74, 41, 29, .93); color: #fff5db; }
.tone-jade { border-color: rgba(36, 80, 90, .46); background: rgba(228, 235, 226, .92); }
</style>
