<template>
  <view class="chat-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <view class="chat-topbar">
      <view class="back-button" aria-label="返回消息" @tap="goBack">
        <uni-icons type="arrow-left" size="21" color="#182b2d" />
      </view>
      <view class="chat-contact">
        <text class="contact-name">{{ conversation?.title || "私信" }}</text>
        <text class="contact-status">人在商湖 · 私信</text>
      </view>
      <view class="topbar-space" />
    </view>

    <view v-if="conversation" class="chat-context">
      <uni-icons type="chatbubble" size="14" color="#8b7757" />
      <text>来自榜文</text>
      <view class="context-divider" />
      <text class="context-title">{{ conversation.related }}</text>
    </view>

    <scroll-view v-if="conversation" scroll-y class="chat-messages" :scroll-into-view="scrollTarget">
      <view class="conversation-hint">请友善沟通，线下见面前注意核实身份</view>
      <view v-for="message in conversation.messages" :key="message.id" :id="message.id" class="message-row" :class="message.sender">
        <AssetImage v-if="message.sender === 'other'" :src="conversation.image" class="chat-avatar" width="68rpx" height="68rpx" rounded fallback-text="林" />
        <view class="message-body-wrap">
          <text class="message-time">{{ message.day }} {{ message.time }}</text>
          <view class="message-bubble">{{ message.text }}</view>
        </view>
        <view v-if="message.sender === 'self'" class="chat-avatar self-avatar">我</view>
      </view>
      <view id="chat-bottom" class="chat-bottom-space" />
    </scroll-view>

    <view v-else class="chat-empty">暂时没有找到这条私信</view>

    <view class="chat-composer">
      <input
        v-model="draft"
        class="composer-input"
        confirm-type="send"
        placeholder="写下要发送的内容..."
        placeholder-class="composer-placeholder"
        @confirm="send"
      />
      <view class="send-button" :class="{ disabled: !draft.trim() }" @tap="send">发送</view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, nextTick, ref } from "vue";
import { onLoad } from "@dcloudio/uni-app";
import AssetImage from "@/components/AssetImage.vue";
import { getPrivateConversation, sendPrivateMessage } from "@/data/private-messages";
import { useAppStore } from "@/stores/app";

const activeConversationId = ref("");
const draft = ref("");
const scrollTarget = ref("chat-bottom");
const conversation = computed(() => getPrivateConversation(activeConversationId.value));
const { markMessageRead } = useAppStore();

onLoad((query) => {
  activeConversationId.value = String(query?.id || "");
  if (activeConversationId.value) markMessageRead(activeConversationId.value);
});

function goBack() {
  uni.navigateBack({ delta: 1 });
}

function send() {
  const text = draft.value.trim();
  if (!text || !conversation.value) return;
  sendPrivateMessage(conversation.value, text);
  draft.value = "";
  nextTick(() => {
    const messages = conversation.value?.messages || [];
    scrollTarget.value = messages[messages.length - 1]?.id || "chat-bottom";
  });
}
</script>

<style lang="scss" scoped>
.chat-screen { position: relative; display: flex; flex-direction: column; width: 100%; height: 100vh; min-height: 100vh; overflow: hidden; padding-bottom: env(safe-area-inset-bottom); background: var(--page); color: var(--ink); }
.chat-screen .screen-background-art { opacity: .7; }
.chat-topbar { position: relative; display: flex; flex: none; align-items: center; height: 94rpx; padding: 0 22rpx; border-bottom: 1rpx solid rgba(118, 92, 53, .22); background: rgba(250, 244, 232, .78); box-shadow: 0 5rpx 15rpx rgba(62, 49, 32, .06); }
.back-button, .topbar-space { display: flex; align-items: center; justify-content: center; width: 60rpx; height: 60rpx; }
.chat-contact { display: flex; flex: 1; flex-direction: column; align-items: center; min-width: 0; }
.contact-name { max-width: 72%; overflow: hidden; color: var(--ink); font-family: "Songti SC", "STSong", serif; font-size: 29rpx; font-weight: 700; text-overflow: ellipsis; white-space: nowrap; }
.contact-status { margin-top: 3rpx; color: var(--muted); font-size: 17rpx; }
.chat-context { display: flex; flex: none; align-items: center; gap: 9rpx; min-height: 68rpx; padding: 0 30rpx; border-bottom: 1rpx solid rgba(187, 165, 127, .25); background: rgba(255, 250, 240, .46); color: var(--muted); font-size: 19rpx; }
.context-divider { width: 1rpx; height: 24rpx; background: rgba(143, 112, 69, .34); }
.context-title { overflow: hidden; color: var(--ink-soft); text-overflow: ellipsis; white-space: nowrap; }
.chat-messages { flex: 1; min-height: 0; height: 0; padding: 22rpx 26rpx 8rpx; }
.conversation-hint { width: fit-content; max-width: 92%; margin: 0 auto 28rpx; padding: 9rpx 14rpx; border: 1rpx solid rgba(187, 165, 127, .25); background: rgba(255, 250, 240, .44); color: var(--muted); font-size: 17rpx; line-height: 1.45; text-align: center; }
.message-row { display: flex; align-items: flex-start; gap: 13rpx; margin: 0 0 24rpx; }
.message-row.self { justify-content: flex-end; }
.chat-avatar { flex: none; width: 68rpx; height: 68rpx; border: 1rpx solid rgba(143, 112, 69, .3); border-radius: 50%; }
.message-body-wrap { display: flex; flex-direction: column; align-items: flex-start; max-width: calc(100% - 82rpx); min-width: 0; }
.message-row.self .message-body-wrap { align-items: flex-end; }
.message-time { margin: 0 3rpx 8rpx; color: var(--muted); font-size: 17rpx; }
.message-bubble { max-width: 100%; padding: 17rpx 20rpx; border: 1rpx solid rgba(187, 165, 127, .35); border-radius: 4rpx 14rpx 14rpx 14rpx; background: rgba(255, 250, 240, .78); color: var(--ink); font-size: 24rpx; line-height: 1.6; overflow-wrap: anywhere; box-shadow: 0 4rpx 12rpx rgba(62, 49, 32, .04); }
.message-row.self .message-bubble { border-color: rgba(73, 117, 104, .32); border-radius: 14rpx 4rpx 14rpx 14rpx; background: rgba(222, 234, 221, .82); }
.self-avatar { display: flex; align-items: center; justify-content: center; background: rgba(222, 234, 221, .86); color: #42665c; font-size: 19rpx; }
.chat-bottom-space { height: 4rpx; }
.chat-empty { display: flex; flex: 1; align-items: center; justify-content: center; color: var(--muted); font-size: 23rpx; }
.chat-composer { display: flex; flex: none; align-items: center; gap: 12rpx; min-height: 104rpx; padding: 14rpx 22rpx; border-top: 1rpx solid rgba(118, 92, 53, .24); background: rgba(250, 244, 232, .88); box-shadow: 0 -5rpx 15rpx rgba(62, 49, 32, .05); }
.composer-input { flex: 1; min-width: 0; height: 72rpx; padding: 0 19rpx; border: 1rpx solid rgba(187, 165, 127, .55); border-radius: 4rpx; background: rgba(255, 250, 240, .68); color: var(--ink); font-size: 22rpx; }
.composer-placeholder { color: #a19787; font-size: 22rpx; }
.send-button { display: flex; flex: none; align-items: center; justify-content: center; width: 92rpx; height: 68rpx; border: 1rpx solid rgba(36, 80, 90, .3); background: rgba(36, 80, 90, .92); color: #fffaf0; font-family: "Songti SC", serif; font-size: 22rpx; }
.send-button.disabled { border-color: rgba(118, 92, 53, .25); background: rgba(185, 173, 149, .62); color: rgba(255, 250, 240, .9); }
</style>
