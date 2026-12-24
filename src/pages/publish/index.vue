<template>
  <view class="screen screen-with-tabs publish-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <view class="page-content publish-content">
      <view class="publish-hero">
        <AssetImage :src="assetPath(selectedType === 'job' ? 'publishHeader' : 'publishHeaderNeutral')" class="publish-hero-art" fill mode="aspectFit" fallback-text="发帖" />
        <view class="publish-back" @tap="goBack" />
        <view class="publish-type-hit-grid" aria-label="榜文类型">
          <view v-for="option in typeOptions" :key="option.type" class="publish-type-hit" @tap.stop="selectType(option.type)">
            <view v-if="option.type === 'job' && selectedType !== 'job'" class="publish-type-visual publish-type-visual--idle">
              <uni-icons :type="option.icon" size="13" color="#806848" /><text class="publish-type-label">{{ option.label }}</text>
            </view>
            <view v-else-if="selectedType === option.type && option.type !== 'job'" class="publish-type-visual publish-type-visual--selected">
              <uni-icons :type="option.icon" size="17" color="#fffaf0" /><text class="publish-type-label">{{ option.label }}</text>
            </view>
          </view>
        </view>
      </view>

      <PaperCard class="form-card">
        <view class="form-title"><text class="form-mark">帖</text><text>{{ selectedOption.label }}榜文</text><SealBadge label="必填" tone="red" /></view>
        <view class="field-block"><text class="field-label">标题 <text class="required">*</text></text><input v-model="form.title" maxlength="30" placeholder="请用一句话说明你要发布什么" /><text class="counter">{{ form.title.length }}/30</text></view>
        <view class="field-block"><text class="field-label">详细内容 <text class="required">*</text></text><textarea v-model="form.detail" maxlength="500" placeholder="请写清楚内容、要求、时间和注意事项" /><text class="counter">{{ form.detail.length }}/500</text></view>
        <view class="field-row"><text class="field-label">地点 <text class="required">*</text></text><input v-model="form.location" maxlength="40" placeholder="校区、楼栋或线上" /><uni-icons type="location" size="17" color="#a38a65" /></view>
        <view v-if="showTime" class="field-row"><text class="field-label">时间</text><input v-model="form.time" maxlength="32" placeholder="截止时间或可用时段" /><uni-icons type="calendar" size="17" color="#a38a65" /></view>
        <view v-if="showValue" class="field-row"><text class="field-label">{{ valueLabel }}</text><input v-model="form.value" maxlength="24" :placeholder="valuePlaceholder" /><uni-icons type="wallet" size="17" color="#a38a65" /></view>
        <view v-if="showPeople" class="field-row"><text class="field-label">人数</text><input v-model="form.people" maxlength="8" placeholder="请输入人数" /><text class="suffix">人</text></view>
        <view class="field-row"><text class="field-label">联系方式 <text class="required">*</text></text><input v-model="form.contact" maxlength="40" placeholder="微信号或手机号" /></view>
        <view class="privacy-note"><uni-icons type="locked" size="15" color="#9a805d" /><text>仅用于沟通联系，审核通过后才对其他用户可见</text></view>
        <view class="upload-block"><view class="upload-title"><text class="field-label">图片上传</text><text class="muted-copy">最多 9 张</text></view><UploadSlots :images="form.images" @update="form.images = $event" /></view>
      </PaperCard>

      <view v-if="errorMessage" class="error-note"><uni-icons type="info" size="16" color="#a94432" /><text>{{ errorMessage }}</text></view>
      <view v-if="submitted" class="submitted-state"><SealBadge label="审" tone="jade" /><view><text class="submitted-title">榜文已送至掌柜案头</text><text class="muted-copy">当前状态：待审核，已保存到本地演示状态</text></view></view>
      <view class="action-row"><button class="secondary-button" @tap="previewPost">预览榜文</button><button class="primary-button" :class="{ disabled: !canSubmit || submitted }" @tap="submit">{{ submitted ? "审核中" : "提交审核" }}</button></view>
      <AssetImage :src="assetPath('publishFooter')" class="publish-footer" width="calc(100% + 60rpx)" height="49rpx" :opacity="0.68" fallback-text="山水" />
    </view>
    <BottomTabs active="publish" />
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from "vue";
import BottomTabs from "@/components/BottomTabs.vue";
import AssetImage from "@/components/AssetImage.vue";
import PaperCard from "@/components/PaperCard.vue";
import SealBadge from "@/components/SealBadge.vue";
import UploadSlots from "@/components/UploadSlots.vue";
import { assetPath } from "@/config/asset-manifest";
import type { ServiceType } from "@/data/mock";
import { useAppStore } from "@/stores/app";

const { state, saveDraft } = useAppStore();
const typeOptions: { type: ServiceType; label: string; icon: string }[] = [
  { type: "task", label: "求助", icon: "hand-up" }, { type: "used", label: "闲置", icon: "shop" }, { type: "deal", label: "求购", icon: "cart" }, { type: "group", label: "拼单", icon: "cart" }, { type: "discussion", label: "活动", icon: "flag" }, { type: "job", label: "招聘", icon: "personadd" }, { type: "info", label: "讨论", icon: "chat" },
];
const selectedType = ref<ServiceType>("job");
const submitted = ref(false);
const errorMessage = ref("");
const form = reactive({ title: state.draft.title || "", detail: state.draft.detail || "", location: state.draft.location || "", time: state.draft.time || "", value: state.draft.value || "", people: state.draft.people || "", contact: state.draft.contact || "", images: [] as string[] });
const selectedOption = computed(() => typeOptions.find((item) => item.type === selectedType.value) || typeOptions[0]);
const showValue = computed(() => ["job", "task", "deal", "used", "group"].includes(selectedType.value));
const showTime = computed(() => !["used", "discussion"].includes(selectedType.value));
const showPeople = computed(() => ["job", "task", "group", "discussion"].includes(selectedType.value));
const valueLabel = computed(() => selectedType.value === "job" ? "薪酬待遇" : selectedType.value === "task" ? "感谢方式" : selectedType.value === "group" ? "费用说明" : "价格说明");
const valuePlaceholder = computed(() => selectedType.value === "job" ? "如：20 元/小时、面议" : selectedType.value === "task" ? "如：一杯咖啡、提供餐食" : selectedType.value === "group" ? "如：AA 约 30 元、满减说明" : "如：18 元、可小刀、面议");
const canSubmit = computed(() => form.title.trim().length > 0 && form.detail.trim().length > 0 && form.location.trim().length > 0 && form.contact.trim().length > 0);

function selectType(type: ServiceType) { selectedType.value = type; submitted.value = false; errorMessage.value = ""; }
function goBack() { uni.navigateBack({ delta: 1 }); }
function previewPost() {
  if (!form.title.trim() || !form.detail.trim()) { errorMessage.value = "请先填写标题和详细内容，再预览榜文。"; return; }
  uni.showModal({ title: `${selectedOption.value.label}榜文预览`, content: `${form.title}\n\n${form.detail}\n\n地点：${form.location || "待补充"}`, showCancel: false });
}
function submit() {
  errorMessage.value = "";
  if (!canSubmit.value) { errorMessage.value = "标题、详细内容、地点和联系方式都需要填写。"; return; }
  saveDraft({ ...form, images: form.images.join(",") });
  submitted.value = true;
  uni.showToast({ title: "已提交审核", icon: "none" });
}
</script>

<style lang="scss" scoped>
.publish-content { padding-top: 0; }
.publish-hero { position: relative; width: calc(100% + 60rpx); height: 323rpx; margin: 0 -30rpx 12rpx; overflow: hidden; border-bottom: 1rpx solid rgba(118, 92, 53, .24); background: var(--paper); }
.publish-back { position: absolute; z-index: 3; top: 44rpx; left: 20rpx; width: 76rpx; height: 82rpx; background: transparent; }
.publish-type-hit-grid { position: absolute; z-index: 2; top: 46%; left: 4.6%; display: grid; grid-template-columns: repeat(7, 1fr); gap: 1.2%; width: 59%; height: 49%; }
.publish-type-hit { position: relative; min-width: 0; min-height: 0; }
.publish-type-visual { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; flex-direction: column; padding: 9% 3% 8%; border: 1rpx solid rgba(181, 138, 74, .7); box-shadow: inset 0 0 0 2rpx rgba(255, 250, 234, .8), 0 3rpx 6rpx rgba(62, 49, 32, .12); clip-path: polygon(50% 0, 88% 4%, 100% 11%, 96% 88%, 50% 100%, 4% 88%, 0 11%, 12% 4%); font-family: "Songti SC", "STSong", serif; font-size: 17rpx; line-height: 1.15; text-align: center; }
.publish-type-visual::before { position: absolute; z-index: 1; top: 1.5%; left: calc(50% - 5rpx); width: 10rpx; height: 10rpx; border: 1rpx solid rgba(112, 84, 59, .8); border-radius: 50%; background: radial-gradient(circle at 35% 30%, #f5e6c5 0 22%, #c8a675 24% 70%, #947148 74%); box-shadow: 0 1rpx 2rpx rgba(61, 43, 26, .25); content: ""; }
.publish-type-visual::after { position: absolute; top: 5%; left: 50%; width: 1rpx; height: 7%; background: linear-gradient(180deg, rgba(112, 84, 59, .75), rgba(112, 84, 59, .18)); content: ""; }
.publish-type-visual .uni-icons { margin-bottom: 5%; }
.publish-type-visual--idle { border: 0; color: #49351f; background: transparent; box-shadow: none; clip-path: none; text-shadow: 0 1rpx rgba(255, 250, 235, .82); }
.publish-type-visual--idle::before, .publish-type-visual--idle::after { display: none; }
.publish-type-visual--idle .uni-icons { color: #806848 !important; }
.publish-type-label { display: block; text-align: center; }
.publish-type-visual--idle .publish-type-label { width: 1em; color: #49351f; font-size: 26rpx; font-weight: 650; word-break: break-all; }
.publish-type-visual--selected { border-color: #873528; color: #fffaf0; background: #a94432; box-shadow: 0 4rpx 8rpx rgba(96, 40, 29, .24); }
.publish-type-visual--selected .publish-type-label { width: auto; color: #fffaf0; white-space: nowrap; word-break: keep-all; }
.form-card { margin-top: 18rpx; padding: 0 20rpx 18rpx; }
.form-title { display: flex; align-items: center; gap: 10rpx; min-height: 78rpx; border-bottom: 1rpx solid var(--line); color: var(--ink); font-family: "Songti SC", serif; font-size: 27rpx; font-weight: 700; }
.form-title .seal-badge { margin-left: auto; }
.form-mark { display: flex; align-items: center; justify-content: center; width: 38rpx; height: 38rpx; border: 2rpx solid var(--red); color: var(--red); font-size: 21rpx; transform: rotate(-4deg); }
.field-block { position: relative; padding: 20rpx 0 16rpx; border-bottom: 1rpx solid rgba(216, 203, 181, .72); }
.field-label { display: block; flex-shrink: 0; color: var(--ink); font-family: "Songti SC", serif; font-size: 23rpx; font-weight: 650; }
.field-block input { display: block; width: 100%; margin-top: 13rpx; color: var(--ink); font-size: 23rpx; }
.field-block textarea { display: block; width: 100%; min-height: 176rpx; margin-top: 13rpx; color: var(--ink); font-size: 23rpx; line-height: 1.6; }
.counter { position: absolute; right: 0; bottom: 16rpx; color: var(--muted); font-size: 17rpx; }
.field-row { display: flex; align-items: center; min-height: 82rpx; border-bottom: 1rpx solid rgba(216, 203, 181, .72); }
.field-row .field-label { width: 155rpx; }
.field-row input { flex: 1; min-width: 0; color: var(--ink); font-size: 22rpx; }
.suffix { color: var(--muted); font-size: 20rpx; }
.required { color: var(--red); }
.privacy-note { display: flex; align-items: center; gap: 8rpx; padding: 14rpx 0 7rpx 155rpx; color: var(--muted); font-size: 18rpx; }
.upload-block { padding-top: 20rpx; }
.upload-title { display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 13rpx; }
.error-note, .submitted-state { display: flex; align-items: flex-start; gap: 9rpx; margin-top: 16rpx; padding: 15rpx; border: 1rpx solid rgba(169, 68, 50, .28); background: rgba(242, 223, 213, .62); color: var(--red); font-size: 20rpx; line-height: 1.45; }
.submitted-state { align-items: center; border-color: rgba(36, 80, 90, .28); background: rgba(225, 234, 225, .72); color: var(--ink); }
.submitted-state .seal-badge { flex: none; }
.submitted-title { display: block; font-family: "Songti SC", serif; font-size: 23rpx; font-weight: 700; }
.action-row { display: flex; align-items: stretch; gap: 12rpx; margin: 18rpx 0 0; }
.action-row button { flex: 1; min-width: 0; margin: 0; }
.primary-button.disabled { background: #a8b6ac; }
.publish-footer { display: block; margin: 24rpx -30rpx 0; }
</style>
