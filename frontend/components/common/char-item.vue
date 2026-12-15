<script setup lang="ts">
import { getCharacterLayers, getSpriteCanvas } from '~/utils/characterAppearance'
import type { CharacterGender, EquippedItems } from '~/utils/characterAppearance'

const props = defineProps<{
    gender: CharacterGender
    equipped: EquippedItems
    loading?: 'lazy' | 'eager'
}>()
const spriteCanvas = computed(() => getSpriteCanvas(props.equipped))
const layers = computed(() => getCharacterLayers(props.equipped, props.gender))
</script>

<template>
    <div class="char-item">
        <div class="layer-frame" :style="{
            aspectRatio: spriteCanvas.width + ' / ' + spriteCanvas.height,
            width: 'min(100cqw, ' + (100 * spriteCanvas.width / spriteCanvas.height) + 'cqh)'
        }">
            <img v-for="layer in layers" :key="layer.slot" class="char-asset" :data-slot="layer.slot"
                 :src="layer.src" alt="" :loading="loading ?? 'eager'" decoding="async"
                 :style="{ top: (100 * layer.offsetY / spriteCanvas.height) + '%' }">
        </div>
    </div>
</template>

<style scoped>
.char-item {
    container-type: size;
    display: grid;
    place-items: center;
    position: relative;
    isolation: isolate;
    overflow: hidden;
    background: var(--color-bone);
}
.layer-frame {
    position: relative;
}
.char-asset {
    position: absolute;
    inset-inline: 0;
    width: 100%;
    height: 100%;
    object-fit: contain;
    pointer-events: none;
}
</style>
