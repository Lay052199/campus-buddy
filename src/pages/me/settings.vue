<template>
  <view class="screen profile-sub-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <ProfilePageTopbar :title="currentTab.label" subtitle="名帖与账号设置" />
    <scroll-view scroll-y class="subpage-scroll">
      <view class="page-content settings-content">
        <view class="setting-tabs">
          <view v-for="tab in tabs" :key="tab.key" class="setting-tab" :class="{ chosen: activeView === tab.key }" @tap="activeView = tab.key">{{ tab.label }}</view>
        </view>

        <template v-if="activeView === 'help'">
          <view class="section-heading"><text class="section-title">常见问题</text><text class="section-note">帮助中心</text></view>
          <view class="faq-list surface">
            <view v-for="(faq, index) in faqs" :key="faq.question" class="faq-row" @tap="activeFaq = activeFaq === index ? -1 : index">
              <view class="faq-question"><text>{{ faq.question }}</text><uni-icons :type="activeFaq === index ? 'top' : 'bottom'" size="13" color="#a38a65" /></view>
              <text v-if="activeFaq === index" class="faq-answer">{{ faq.answer }}</text>
            </view>
          </view>
          <view class="section-heading feedback-heading"><text class="section-title">意见反馈</text><text class="section-note">最多 300 字</text></view>
          <view class="feedback-panel surface">
            <textarea v-model="feedback" maxlength="300" placeholder="告诉我们遇到的问题或改进建议" />
            <view class="feedback-footer"><text class="feedback-count">{{ feedback.length }}/300</text><view class="feedback-submit" :class="{ disabled: !feedback.trim() }" @tap="submitFeedback">提交反馈</view></view>
          </view>
          <view v-if="feedbackSubmitted" class="feedback-success"><uni-icons type="checkbox-filled" size="15" color="#356a56" /><text>反馈已记录，感谢你的建议。</text></view>
        </template>

        <template v-else-if="activeView === 'reports'">
          <view v-if="reportRecords.length" class="report-list surface">
            <view v-for="record in reportRecords" :key="record.id" class="report-row">
              <view class="report-main"><text class="report-title">{{ record.title }}</text><text class="report-reason">{{ record.reason }}</text><text class="report-time">{{ record.time }}</text></view>
              <text class="report-status">{{ record.status }}</text>
            </view>
          </view>
          <view v-else class="empty-state surface">
            <uni-icons type="info" size="30" color="#a38a65" />
            <text class="empty-title">暂无举报记录</text>
            <text class="empty-copy">你提交的举报及处理进度会显示在这里。</text>
          </view>
        </template>

        <template v-else>
          <view class="section-heading"><text class="section-title">隐私与可见范围</text><text class="section-note">自动保存</text></view>
          <view class="privacy-list surface">
            <view v-for="option in privacyOptions" :key="option.key" class="privacy-row">
              <view class="privacy-copy"><text class="privacy-title">{{ option.title }}</text><text class="privacy-description">{{ option.description }}</text></view>
              <switch :checked="state.privacy[option.key]" color="#24505a" @change="updatePrivacy(option.key, $event)" />
            </view>
          </view>
          <view class="privacy-note"><uni-icons type="locked" size="14" color="#8f7956" /><text>设置只影响个人资料展示与站内联系权限。</text></view>
        </template>
      </view>
    </scroll-view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import { onLoad } from "@dcloudio/uni-app";
import ProfilePageTopbar from "@/components/ProfilePageTopbar.vue";
import type { PrivacySettings } from "@/stores/app";
import { useAppStore } from "@/stores/app";

type SettingView = "help" | "reports" | "privacy";
const tabs: { key: SettingView; label: string }[] = [
  { key: "help", label: "帮助与反馈" },
  { key: "reports", label: "举报记录" },
  { key: "privacy", label: "隐私设置" },
];
const faqs = [
  { question: "如何修改名帖资料？", answer: "返回名帖，点击个人名帖右上角的“编辑资料”，保存后会保留在本机。" },
  { question: "遇到不合适的内容怎么办？", answer: "在榜文详情中打开右上角菜单，可以提交举报；记录和处理进度会显示在举报记录中。" },
  { question: "如何减少陌生私信？", answer: "在隐私设置中关闭站内私信接收，设置会立即保存。" },
];
const reportRecords: { id: string; title: string; reason: string; time: string; status: string }[] = [];
const privacyOptions: { key: keyof PrivacySettings; title: string; description: string }[] = [
  { key: "campusVisible", title: "校园内可见", description: "允许同校同学查看我的名帖" },
  { key: "messagesAllowed", title: "接收站内私信", description: "允许同学向我发送私信" },
  { key: "activityVisible", title: "展示活跃状态", description: "在名帖中显示近期活跃状态" },
  { key: "favoritesVisible", title: "公开我的收藏", description: "允许其他同学查看收藏列表" },
];
const activeView = ref<SettingView>("help");
const activeFaq = ref(0);
const feedback = ref("");
const feedbackSubmitted = ref(false);
const { state, updatePrivacy: updatePrivacyState } = useAppStore();
const currentTab = computed(() => tabs.find((tab) => tab.key === activeView.value) || tabs[0]);

onLoad((query) => {
  const view = String(query?.view || "help") as SettingView;
  if (tabs.some((tab) => tab.key === view)) activeView.value = view;
});

function submitFeedback() {
  if (!feedback.value.trim()) return;
  feedback.value = "";
  feedbackSubmitted.value = true;
  uni.showToast({ title: "反馈已记录", icon: "success" });
}
function updatePrivacy(key: keyof PrivacySettings, event: { detail: { value: boolean } }) {
  updatePrivacyState(key, event.detail.value);
}
</script>

<style lang="scss" scoped>
.settings-content { padding-top: 22rpx; }
.setting-tabs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1rpx solid rgba(181, 138, 74, .42); background: rgba(255, 250, 240, .44); }
.setting-tab { display: flex; align-items: center; justify-content: center; min-height: 74rpx; padding: 6rpx; color: var(--ink-soft); font-size: 19rpx; text-align: center; }
.setting-tab + .setting-tab { border-left: 1rpx solid rgba(181, 138, 74, .28); }
.setting-tab.chosen { background: rgba(169, 68, 50, .9); color: #fffaf0; font-family: "Songti SC", serif; font-weight: 650; }
.section-heading { display: flex; align-items: center; justify-content: space-between; margin: 25rpx 2rpx 12rpx; }
.section-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 25rpx; font-weight: 700; }
.section-note { color: var(--muted); font-size: 18rpx; }
.faq-list, .feedback-panel, .report-list, .privacy-list { background: rgba(255, 250, 240, .68); }
.faq-list { padding: 0 20rpx; }
.faq-row { padding: 20rpx 0; border-bottom: 1rpx solid rgba(187, 165, 127, .3); }
.faq-row:last-child { border-bottom: 0; }
.faq-question { display: flex; align-items: center; justify-content: space-between; gap: 12rpx; color: var(--ink); font-family: "Songti SC", serif; font-size: 22rpx; font-weight: 650; }
.faq-answer { display: block; margin-top: 13rpx; padding-right: 12rpx; color: var(--ink-soft); font-size: 20rpx; line-height: 1.6; }
.feedback-heading { margin-top: 28rpx; }
.feedback-panel { padding: 16rpx; }
.feedback-panel textarea { display: block; width: 100%; min-height: 180rpx; padding: 10rpx 4rpx; color: var(--ink); font-size: 21rpx; line-height: 1.55; }
.feedback-footer { display: flex; align-items: center; justify-content: space-between; padding-top: 12rpx; border-top: 1rpx solid rgba(187, 165, 127, .3); }
.feedback-count { color: var(--muted); font-size: 17rpx; }
.feedback-submit { display: flex; align-items: center; justify-content: center; min-width: 118rpx; height: 56rpx; padding: 0 16rpx; border: 1rpx solid rgba(36, 80, 90, .38); background: var(--green); color: #fffaf0; font-size: 20rpx; }
.feedback-submit.disabled { border-color: var(--line); background: rgba(185, 173, 149, .55); color: rgba(255, 250, 240, .9); }
.feedback-success { display: flex; align-items: center; gap: 7rpx; margin-top: 14rpx; color: #356a56; font-size: 19rpx; }
.report-list { padding: 0 20rpx; }
.report-row { display: flex; align-items: center; justify-content: space-between; gap: 16rpx; min-height: 120rpx; padding: 18rpx 0; border-bottom: 1rpx solid rgba(187, 165, 127, .3); }
.report-row:last-child { border-bottom: 0; }
.report-main { display: flex; flex: 1; flex-direction: column; min-width: 0; }
.report-title { color: var(--ink); font-size: 22rpx; font-weight: 650; }
.report-reason, .report-time { margin-top: 6rpx; color: var(--muted); font-size: 18rpx; }
.report-status { flex: none; padding: 7rpx 10rpx; border: 1rpx solid rgba(36, 80, 90, .3); background: rgba(225, 234, 225, .62); color: var(--green); font-size: 18rpx; }
.empty-state { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 400rpx; margin-top: 18rpx; padding: 30rpx; background: rgba(255, 250, 240, .6); text-align: center; }
.empty-title { margin-top: 17rpx; color: var(--ink); font-family: "Songti SC", serif; font-size: 25rpx; font-weight: 700; }
.empty-copy { margin-top: 8rpx; color: var(--muted); font-size: 19rpx; line-height: 1.55; }
.privacy-list { padding: 0 20rpx; }
.privacy-row { display: flex; align-items: center; justify-content: space-between; gap: 18rpx; min-height: 105rpx; border-bottom: 1rpx solid rgba(187, 165, 127, .3); }
.privacy-row:last-child { border-bottom: 0; }
.privacy-copy { display: flex; flex: 1; flex-direction: column; min-width: 0; }
.privacy-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 22rpx; font-weight: 650; }
.privacy-description { margin-top: 6rpx; color: var(--muted); font-size: 18rpx; line-height: 1.4; }
.privacy-row switch { flex: none; transform: scale(.84); transform-origin: right center; }
.privacy-note { display: flex; align-items: center; gap: 8rpx; margin: 16rpx 4rpx; color: var(--muted); font-size: 18rpx; }
</style>
