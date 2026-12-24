<template><text class="seal-badge" :class="`tone-${tone}`">{{ label }}</text></template>

<script setup lang="ts">
withDefaults(defineProps<{ label: string; tone?: "red" | "gold" | "jade" | "muted" }>(), { tone: "red" });
</script>

<style lang="scss" scoped>
.seal-badge { display: inline-flex; align-items: center; justify-content: center; min-width: 58rpx; min-height: 42rpx; padding: 0 10rpx; border: 2rpx solid currentColor; font-family: "Songti SC", serif; font-size: 18rpx; line-height: 1; transform: rotate(-4deg); }
.tone-red { color: var(--red); }
.tone-gold { color: var(--gold); }
.tone-jade { color: var(--green); }
.tone-muted { color: var(--muted); }
</style>
