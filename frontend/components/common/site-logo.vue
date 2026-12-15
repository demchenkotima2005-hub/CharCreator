<script setup lang="ts">
const { variant = 'full' } = defineProps<{
  variant?: 'line' | 'main' | 'full'
}>()
</script>

<template>
  <span class="brand-logo" :class="`brand-logo--${variant}`">CharCraft</span>
</template>

<style scoped>
.brand-logo {
  display: inline-block;
  color: #49382b;
  font-family: "Zhizn", "Kreadon", sans-serif;
  font-weight: 700;
  letter-spacing: .025em;
  line-height: 1;
  white-space: nowrap;
  text-shadow: 0 1px 0 rgba(255,255,255,.35);
}
.brand-logo--line { font-size: 27px; color: #fff4e8; }
.brand-logo--full { font-size: clamp(42px, 7vw, 82px); }
.brand-logo--main { font-size: clamp(48px, 8vw, 96px); }
</style>
