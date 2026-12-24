<template>
  <view class="upload-slots">
    <view v-for="(image, index) in images" :key="image" class="upload-slot filled">
      <image :src="image" mode="aspectFill" />
      <view class="remove" @tap="remove(index)">×</view>
    </view>
    <view v-if="images.length < max" class="upload-slot add" @tap="choose">
      <uni-icons type="plusempty" size="22" color="#8b775a" />
      <text>上传图片</text>
    </view>
  </view>
</template>

<script setup lang="ts">
const props = withDefaults(defineProps<{ images: string[]; max?: number }>(), { max: 9 });
const emit = defineEmits<{ update: [images: string[]] }>();

function choose() {
  uni.chooseImage({ count: props.max - props.images.length, sizeType: ["compressed"], sourceType: ["album", "camera"], success: (result) => {
    emit("update", [...props.images, ...result.tempFilePaths].slice(0, props.max));
  } });
}

function remove(index: number) {
  emit("update", props.images.filter((_, current) => current !== index));
}
</script>

<style lang="scss" scoped>
.upload-slots { display: flex; flex-wrap: wrap; gap: 12rpx; }
.upload-slot { position: relative; display: flex; align-items: center; justify-content: center; flex-direction: column; width: 144rpx; height: 144rpx; border: 1rpx dashed #c9bda8; background: rgba(250, 246, 235, .78); color: #8b775a; font-size: 18rpx; }
.upload-slot image { width: 100%; height: 100%; }
.remove { position: absolute; top: -10rpx; right: -10rpx; display: flex; align-items: center; justify-content: center; width: 34rpx; height: 34rpx; border-radius: 50%; background: var(--red); color: #fff; font-size: 28rpx; line-height: 1; }
.add uni-icons { margin-bottom: 7rpx; }
</style>
