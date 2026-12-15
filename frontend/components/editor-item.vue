<script setup lang="ts">
const props = defineProps<{
  clear?: boolean
  imageUrl: string
  label: string
  selected: boolean
}>()
const emit = defineEmits<{ select: [] }>()

const thumbnailUrl = computed(() => props.imageUrl.replace(/^\/sprites\//, '/sprite-thumbnails/'))
function loadOriginal(event: Event) {
  const image = event.target as HTMLImageElement
  if (image.getAttribute('src') !== props.imageUrl) image.src = props.imageUrl
}
</script>

<template>
  <button type="button" class="editor-item" :aria-pressed="selected" :aria-label="label" :title="label"
          @click="emit('select')">
    <img v-if="clear" class="clear-layer" src="~/assets/icons/cleaning_layer.svg" alt="">
    <img v-else :src="thumbnailUrl" class="asset-image" alt="" loading="lazy" decoding="async" @error="loadOriginal">
  </button>
</template>

<style scoped>
.editor-item {
  display: grid;
  place-items: center;
  aspect-ratio: 1;
  width: 100%;
  min-width: 0;
  padding: clamp(8px, 1.3vw, 20px);
  border: 2px solid transparent;
  border-radius: 22px;
  background: var(--color-eggshell);
  cursor: pointer;
}
.editor-item:hover,
.editor-item[aria-pressed="true"] { border-color: var(--color-mughal-green); }
.editor-item[aria-pressed="true"] { box-shadow: inset 0 0 0 2px var(--color-asparagus); }
.editor-item:focus-visible { outline: 2px solid var(--color-jungle-green); outline-offset: 3px; }
.asset-image, .clear-layer { width: 100%; height: 100%; min-height: 0; object-fit: contain; }
.clear-layer { max-width: 90px; max-height: 90px; }
</style>
