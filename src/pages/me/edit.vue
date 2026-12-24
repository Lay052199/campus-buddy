<template>
  <view class="screen profile-sub-screen">
    <image class="screen-background-art" src="/static/jiangnan-bg.png" mode="widthFix" />
    <ProfilePageTopbar title="编辑资料" subtitle="完善你的名帖信息" />
    <scroll-view scroll-y class="subpage-scroll">
      <view class="page-content edit-content">
        <view class="avatar-row surface">
          <AssetImage :src="assetPath('profileAvatarFrame')" class="edit-avatar" width="102rpx" height="102rpx" rounded fallback-text="林" />
          <view class="avatar-copy"><text class="avatar-name">个人头像</text><text class="avatar-note">当前头像</text></view>
        </view>

        <view class="form-section surface">
          <view class="section-heading"><text class="section-title">基础信息</text><text class="section-note">对外展示</text></view>
          <label class="form-row"><text class="field-label">昵称</text><input v-model="form.name" maxlength="16" placeholder="请输入昵称" /></label>
          <label class="form-row"><text class="field-label">院系</text><input v-model="form.college" maxlength="20" placeholder="请输入院系" /></label>
          <label class="form-row"><text class="field-label">专业</text><input v-model="form.major" maxlength="24" placeholder="请输入专业" /></label>
          <label class="form-row"><text class="field-label">年级</text><input v-model="form.grade" maxlength="12" placeholder="如：2024级" /></label>
          <view class="form-row readonly-row"><text class="field-label">所在校区</text><text class="readonly-value">{{ state.campus }}</text></view>
          <view class="bio-field"><view class="bio-title"><text class="field-label">个人简介</text><text class="counter">{{ form.bio.length }}/80</text></view><textarea v-model="form.bio" maxlength="80" auto-height placeholder="介绍一下自己吧" /></view>
        </view>

        <view class="privacy-hint"><uni-icons type="locked" size="14" color="#8f7956" /><text>个人资料仅用于校园内的交流与匹配。</text></view>
        <button class="primary-button save-button" @tap="save">保存资料</button>
      </view>
    </scroll-view>
  </view>
</template>

<script setup lang="ts">
import { reactive } from "vue";
import AssetImage from "@/components/AssetImage.vue";
import ProfilePageTopbar from "@/components/ProfilePageTopbar.vue";
import { assetPath } from "@/config/asset-manifest";
import { useAppStore } from "@/stores/app";

const { state, saveProfile } = useAppStore();
const form = reactive({ ...state.profile });

function save() {
  if (!form.name.trim()) {
    uni.showToast({ title: "昵称不能为空", icon: "none" });
    return;
  }
  saveProfile({ ...form, name: form.name.trim() });
  uni.showToast({ title: "资料已保存", icon: "success" });
}
</script>

<style lang="scss" scoped>
.edit-content { padding-top: 24rpx; }
.avatar-row { display: flex; align-items: center; gap: 17rpx; padding: 20rpx; background: rgba(255, 250, 240, .68); }
.edit-avatar { flex: none; width: 102rpx; height: 102rpx; border: 1rpx solid rgba(143, 112, 69, .28); border-radius: 50%; }
.avatar-copy { display: flex; flex: 1; flex-direction: column; min-width: 0; }
.avatar-name { color: var(--ink); font-family: "Songti SC", serif; font-size: 24rpx; font-weight: 700; }
.avatar-note { margin-top: 7rpx; color: var(--muted); font-size: 18rpx; }
.form-section { margin-top: 22rpx; padding: 0 20rpx; background: rgba(255, 250, 240, .7); }
.section-heading { display: flex; align-items: center; justify-content: space-between; min-height: 74rpx; border-bottom: 1rpx solid var(--line); }
.section-title { color: var(--ink); font-family: "Songti SC", serif; font-size: 26rpx; font-weight: 700; }
.section-note, .counter { color: var(--muted); font-size: 18rpx; }
.form-row { display: flex; align-items: center; min-height: 82rpx; border-bottom: 1rpx solid rgba(187, 165, 127, .28); }
.field-label { flex: none; width: 135rpx; color: var(--ink-soft); font-size: 22rpx; }
.form-row input { flex: 1; min-width: 0; color: var(--ink); font-size: 22rpx; }
.readonly-value { color: var(--muted); font-size: 22rpx; }
.bio-field { padding: 18rpx 0 20rpx; }
.bio-title { display: flex; align-items: center; justify-content: space-between; }
.bio-field textarea { width: 100%; min-height: 116rpx; margin-top: 12rpx; padding: 14rpx; border: 1rpx solid rgba(187, 165, 127, .38); background: rgba(255, 250, 240, .42); color: var(--ink); font-size: 22rpx; line-height: 1.55; }
.privacy-hint { display: flex; align-items: center; gap: 8rpx; margin: 18rpx 4rpx 24rpx; color: var(--muted); font-size: 19rpx; }
.save-button { width: 100%; }
</style>
