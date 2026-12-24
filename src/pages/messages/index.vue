<template>
  <view class="screen screen-with-tabs">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <view class="page-content messages-content">
      <JianghuHeader title="信使" subtitle="你的申请、接单与审核回执" :image="assetPath('messagesHeader')" badge="消息驿站" />
      <view class="message-toolbar"><text class="unread-count">{{ unreadCount }} 条未读</text><text class="read-all" @tap="markAllRead">全部已读 ›</text></view>
      <MessageSection title="业务进度" :image="assetPath('messagesProgress')">
        <MessageItem v-for="message in serviceMessages" :key="message.id" v-bind="message" :unread="isUnread(message.id)" @select="openMessage(message)" />
      </MessageSection>
      <MessageSection title="系统通知" :image="assetPath('messagesSystem')">
        <MessageItem v-for="message in systemMessages" :key="message.id" v-bind="message" :unread="isUnread(message.id)" @select="openMessage(message)" />
      </MessageSection>
      <MessageSection title="私信" :image="assetPath('messagesPrivate')">
        <MessageItem v-for="message in privateMessages" :key="message.id" v-bind="message" :unread="isUnread(message.id)" @select="openPrivateMessage(message)" />
      </MessageSection>
    </view>
    <BottomTabs active="messages" />
  </view>
</template>

<script setup lang="ts">
import { computed } from "vue";
import BottomTabs from "@/components/BottomTabs.vue";
import JianghuHeader from "@/components/JianghuHeader.vue";
import MessageItem from "@/components/MessageItem.vue";
import MessageSection from "@/components/MessageSection.vue";
import { assetPath } from "@/config/asset-manifest";
import { privateConversations } from "@/data/private-messages";
import { useAppStore } from "@/stores/app";

interface MessageRecord { id: string; image: string; title: string; body: string; related: string; time: string; }
const { state, markMessageRead } = useAppStore();
const serviceMessages: MessageRecord[] = [
  { id: "message-apply", image: assetPath("recruitmentBoard"), title: "报名已提交｜校园活动协助", body: "你已成功提交报名，等待组织者审核…", related: "校园活动协助", time: "今天 10:24" },
  { id: "message-used", image: assetPath("categoryUsed"), title: "审核通过｜二手闲置", body: "恭喜！你的发布已通过审核，现在已上架。", related: "二手闲置", time: "今天 08:17" },
  { id: "message-task", image: assetPath("gateTask"), title: "镖局任务待确认", body: "有同学向你发起接单申请，请尽快确认。", related: "跑腿代办", time: "昨天 20:36" },
];
const systemMessages: MessageRecord[] = [
  { id: "message-update", image: assetPath("categoryInfo"), title: "平台功能更新", body: "新版本已上线，新增“自习搭子”专区…", related: "系统通知", time: "今天 11:03" },
  { id: "message-verify", image: assetPath("profileVerification"), title: "身份认证审核中", body: "我们正在审核你的学生身份，预计 1 个工作日…", related: "身份认证", time: "昨天 16:22" },
  { id: "message-security", image: assetPath("gateDirectory"), title: "安全提示", body: "请勿向他人发送证件照片、验证码或转账要求。", related: "账号安全", time: "昨天 10:11" },
];
const privateMessages = computed<MessageRecord[]>(() => privateConversations.map((conversation) => ({
  id: conversation.id,
  image: conversation.image,
  title: conversation.title,
  body: conversation.lastMessage,
  related: conversation.related,
  time: conversation.time,
})));
const unreadCount = computed(() => [...serviceMessages, ...systemMessages, ...privateMessages.value].filter((message) => !state.readMessages.includes(message.id)).length);

function isUnread(id: string) { return !state.readMessages.includes(id); }
function openMessage(message: MessageRecord) { markMessageRead(message.id); uni.showToast({ title: `${message.title}已读`, icon: "none" }); }
function openPrivateMessage(message: MessageRecord) {
  markMessageRead(message.id);
  uni.navigateTo({ url: `/pages/messages/conversation?id=${encodeURIComponent(message.id)}` });
}
function markAllRead() { [...serviceMessages, ...systemMessages, ...privateMessages.value].forEach((message) => markMessageRead(message.id)); uni.showToast({ title: "已全部读过", icon: "none" }); }
</script>

<style lang="scss" scoped>
.messages-content { padding-top: 22rpx; }
.message-toolbar { display: flex; align-items: center; justify-content: space-between; margin: -2rpx 0 18rpx; padding: 0 2rpx; }
.unread-count { color: var(--red); font-family: "Songti SC", serif; font-size: 22rpx; }
.read-all { color: var(--gold); font-size: 19rpx; }
</style>
