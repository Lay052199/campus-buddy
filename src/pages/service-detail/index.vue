<template>
  <view class="screen detail-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <view class="detail-topbar">
      <HomeBack />
      <text class="topbar-title">信息详情</text>
      <view class="detail-report" @tap="report"><uni-icons type="more" size="20" color="#586b63" /></view>
    </view>

    <scroll-view scroll-y class="detail-scroll">
      <view v-if="item" class="page-content detail-content">
        <view class="detail-type-row">
          <view class="type-line">
            <uni-icons :type="meta.icon" size="15" :color="iconColor" />
            <text>{{ meta.label }} · {{ item.category }}</text>
          </view>
          <StatusLabel :status="item.status" />
        </view>
        <view class="detail-title">{{ item.title }}</view>
        <view class="detail-summary">{{ item.summary }}</view>

        <view class="value-panel" v-if="item.reward || item.price">
          <view class="value-label">{{ item.reward ? "报酬参考" : "价格参考" }}</view>
          <view class="value-main">{{ item.reward || item.price }}</view>
          <view v-if="item.originalPrice" class="value-old">原价 {{ item.originalPrice }}</view>
        </view>

        <view class="detail-facts surface">
          <view class="fact-row">
            <text class="fact-label">地点</text><text class="fact-value">{{ item.location }}</text>
          </view>
          <view v-if="item.time" class="fact-row">
            <text class="fact-label">时间</text><text class="fact-value">{{ item.time }}</text>
          </view>
          <view class="fact-row">
            <text class="fact-label">发布方</text><text class="fact-value">{{ item.publisher }}</text>
          </view>
          <view class="fact-row">
            <text class="fact-label">身份状态</text><text class="fact-value">{{ item.publisherStatus }}</text>
          </view>
          <view class="fact-row">
            <text class="fact-label">更新时间</text><text class="fact-value">{{ item.updatedAt }}</text>
          </view>
          <view v-if="item.source" class="fact-row">
            <text class="fact-label">信息来源</text><text class="fact-value">{{ item.source }}</text>
          </view>
        </view>

        <view class="detail-section">
          <view class="section-title">详细说明</view>
          <text class="detail-body">{{ item.detail }}</text>
        </view>
        <view class="safety-note">
          <uni-icons type="info" size="15" color="#718278" />
          <text>原型演示内容，身份与信息均未核验。请在线下见面、工作或交易前自行确认细节。</text>
        </view>
      </view>
      <view v-else class="page-content"><view class="empty-state surface">未找到该信息</view></view>
    </scroll-view>

    <view v-if="item" class="detail-actions">
      <view class="favorite-action" @tap="toggleFavorite">
        <uni-icons :type="favorite ? 'heart-filled' : 'heart'" size="21" :color="favorite ? '#c65d51' : '#586b63'" />
        <text>{{ favorite ? "已收藏" : "收藏" }}</text>
      </view>
      <button class="primary-button action-button" :class="{ disabled: !canAct || submitted }" @tap="takeAction">
        {{ submitted ? "已记录（演示）" : actionLabel }}
      </button>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import { onLoad } from "@dcloudio/uni-app";
import StatusLabel from "@/components/StatusLabel.vue";
import HomeBack from "@/components/HomeBack.vue";
import { getServiceItem, serviceMeta, type ServiceItem } from "@/data/mock";
import { useAppStore } from "@/stores/app";

const item = ref<ServiceItem>();
const { state, toggleFavorite: toggleFavoriteState } = useAppStore();
const submitted = ref(false);
const favorite = computed(() => item.value ? state.favorites.includes(item.value.id) : false);
const meta = computed(() => item.value ? serviceMeta[item.value.type] : serviceMeta.deal);
const iconColor = computed(() => item.value?.type === "deal" || item.value?.type === "lost" ? "#d47b37" : item.value?.type === "job" || item.value?.type === "info" ? "#4f7d9b" : "#237a59");
const canAct = computed(() => item.value?.status === "active");
const actionLabel = computed(() => {
  if (!item.value) return "暂不可用";
  const labels = { deal: "领取优惠", job: "申请岗位", task: "接取任务", info: "标记已读", lost: "联系发布者", used: "联系发布者", group: "申请加入", discussion: "参与讨论", match: "寻找搭子", directory: "查看名录" };
  if (item.value.status !== "active") return "当前不可参与";
  return labels[item.value.type];
});

onLoad((query) => {
  if (query?.id) item.value = getServiceItem(String(query.id));
});

function goBack() {
  uni.navigateBack({ delta: 1 });
}
function toggleFavorite() {
  if (!item.value) return;
  toggleFavoriteState(item.value.id);
  uni.showToast({ title: favorite.value ? "已收藏（演示）" : "已取消收藏", icon: "none" });
}
function takeAction() {
  if (!item.value || !canAct.value || submitted.value) return;
  if (item.value.type === "info") {
    submitted.value = true;
    uni.showToast({ title: "已标记已读（演示）", icon: "none" });
    return;
  }
  submitted.value = true;
  uni.showToast({ title: "操作已记录（演示）", icon: "none" });
}
function report() {
  uni.showActionSheet({
    itemList: ["疑似虚假信息", "内容不当", "其他问题"],
    success: () => {
      uni.showToast({ title: "举报已记录（演示）", icon: "none" });
    },
  });
}
</script>

<style lang="scss" scoped>
.detail-screen { min-height: 100vh; padding-bottom: calc(116rpx + env(safe-area-inset-bottom)); }
.detail-topbar { position: relative; display: flex; align-items: center; justify-content: space-between; height: 92rpx; padding: 0 28rpx; border-bottom: 1rpx solid var(--line); background: rgba(250, 244, 232, 0.98); box-shadow: 0 5rpx 15rpx rgba(62, 49, 32, 0.06); }
.detail-back, .detail-report { display: flex; align-items: center; justify-content: center; width: 54rpx; height: 54rpx; }
.topbar-title { position: absolute; left: 50%; transform: translateX(-50%); color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 28rpx; font-weight: 650; }
.detail-report { margin-left: auto; }
.detail-scroll { height: calc(100vh - 210rpx - env(safe-area-inset-bottom)); }
.detail-content { padding-top: 26rpx; }
.detail-type-row { display: flex; align-items: center; justify-content: space-between; }
.type-line { display: flex; align-items: center; gap: 8rpx; color: var(--ink-soft); font-size: 21rpx; }
.detail-title { margin-top: 20rpx; color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 36rpx; font-weight: 720; line-height: 1.38; word-break: break-all; }
.detail-summary { margin-top: 12rpx; color: var(--ink-soft); font-size: 25rpx; line-height: 1.6; }
.value-panel { display: flex; align-items: baseline; margin-top: 24rpx; padding: 22rpx; border: 1rpx solid rgba(173, 63, 50, 0.28); border-radius: 3rpx; background: rgba(242, 223, 213, 0.78); }
.value-label { margin-right: 18rpx; color: #9b6a43; font-size: 22rpx; }
.value-main { color: var(--orange); font-size: 32rpx; font-weight: 750; }
.value-old { margin-left: auto; color: #9aa59e; font-size: 20rpx; }
.detail-facts { margin-top: 24rpx; padding: 4rpx 22rpx; }
.fact-row { display: flex; align-items: flex-start; padding: 18rpx 0; border-bottom: 1rpx solid var(--line); }
.fact-row:last-child { border-bottom: 0; }
.fact-label { flex-shrink: 0; width: 130rpx; color: var(--muted); font-size: 22rpx; }
.fact-value { flex: 1; color: var(--ink); font-size: 23rpx; line-height: 1.5; word-break: break-all; }
.detail-section { margin-top: 32rpx; }
.detail-body { display: block; margin-top: 14rpx; color: #43564c; font-size: 24rpx; line-height: 1.8; white-space: pre-wrap; }
.safety-note { display: flex; align-items: flex-start; margin-top: 24rpx; padding: 18rpx; border-radius: 6rpx; background: #eef2ef; color: #718278; font-size: 20rpx; line-height: 1.55; }
.safety-note uni-icons { flex-shrink: 0; margin-right: 8rpx; }
.detail-actions { position: fixed; right: 0; bottom: 0; left: 0; display: flex; align-items: center; height: calc(112rpx + env(safe-area-inset-bottom)); padding: 12rpx 28rpx env(safe-area-inset-bottom); border-top: 1rpx solid var(--line); background: rgba(250, 244, 232, 0.98); box-shadow: 0 -6rpx 18rpx rgba(62, 49, 32, 0.08); }
.favorite-action { display: flex; flex-direction: column; align-items: center; justify-content: center; width: 96rpx; color: var(--ink-soft); font-size: 18rpx; }
.favorite-action text { margin-top: 3rpx; }
.action-button { flex: 1; margin-left: 20rpx; }
.action-button.disabled { background: #d8dfda; color: #6e7a73; }
</style>
