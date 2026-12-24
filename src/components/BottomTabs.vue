<template>
  <view class="bottom-tabs">
    <view v-for="tab in tabs" :key="tab.key" class="tab-item" @tap="open(tab)">
      <view class="tab-icon" :class="{ selected: active === tab.key }">
        <AssetImage :src="tab.asset" class="tab-image" width="68rpx" height="52rpx" :opacity="active === tab.key ? 1 : 0.62" mode="aspectFit" fallback-text="" />
        <view v-if="tab.key === 'messages'" class="unread-dot" />
      </view>
      <text class="tab-label" :class="{ selected: active === tab.key }">{{ tab.label }}</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { assetPath } from "@/config/asset-manifest";
import AssetImage from "./AssetImage.vue";

type TabKey = "home" | "discover" | "publish" | "messages" | "me";
const props = defineProps<{ active: TabKey }>();
const tabs: { key: TabKey; label: string; asset: string; path: string }[] = [
  { key: "home", label: "江湖", asset: assetPath("navJianghuCutout"), path: "/pages/home/index" },
  { key: "discover", label: "百事", asset: assetPath("navBaishiCutout"), path: "/pages/discover/index" },
  { key: "publish", label: "发帖", asset: assetPath("navPublishCutout"), path: "/pages/publish/index" },
  { key: "messages", label: "消息", asset: assetPath("navMessagesCutout"), path: "/pages/messages/index" },
  { key: "me", label: "名帖", asset: assetPath("navProfileCutout"), path: "/pages/me/index" },
];

function open(tab: (typeof tabs)[number]) {
  if (tab.key === props.active) return;
  uni.reLaunch({ url: tab.path });
}
</script>

<style lang="scss" scoped>
.bottom-tabs {
  position: fixed;
  z-index: 20;
  right: 0;
  bottom: 0;
  left: 0;
  display: flex;
  align-items: flex-start;
  justify-content: space-around;
  height: calc(112rpx + env(safe-area-inset-bottom));
  padding: 12rpx 12rpx env(safe-area-inset-bottom);
  border-top: 1rpx solid var(--line);
  background: rgba(250, 244, 232, 0.98);
  box-shadow: 0 -8rpx 22rpx rgba(62, 49, 32, 0.08);
}

.tab-item {
  display: flex;
  flex: 1;
  flex-direction: column;
  align-items: center;
  min-width: 0;
  height: 88rpx;
}

.tab-icon,
.publish-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  width: 68rpx;
  height: 42rpx;
  overflow: hidden;
}
.tab-image { display: block; width: 68rpx; height: 52rpx; background: transparent; opacity: .62; }
.tab-icon.selected .tab-image { opacity: 1; transform: translateY(-2rpx); }
.unread-dot { position: absolute; top: 2rpx; right: 0; width: 14rpx; height: 14rpx; border: 2rpx solid #f8efde; border-radius: 50%; background: var(--red); }

.tab-label {
  margin-top: 5rpx;
  color: #978d7c;
  font-size: 19rpx;
  line-height: 1;
}

.tab-label.selected {
  color: var(--green);
  font-weight: 650;
}
</style>
