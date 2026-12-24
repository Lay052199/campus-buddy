<script setup lang="ts">
import { onLaunch } from "@dcloudio/uni-app";
onLaunch(() => {});
</script>
<style lang="scss">
@use "./styles/tokens.scss";

page {
  min-height: 100%;
  background: var(--page);
  color: var(--ink);
  font-family: "Songti SC", "STSong", "SimSun", serif;
  font-size: 28rpx;
}

view,
text,
button,
input {
  box-sizing: border-box;
}

button::after {
  border: 0;
}

button,
input,
textarea {
  font-family: inherit;
}
</style>
