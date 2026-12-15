<script setup lang="ts">
import type { SectionVariant } from '~/types/common'
var props = defineProps<{
        variant: SectionVariant,
        isActive: Boolean,
    }>()

const emit = defineEmits(['update'])

const handleClick = () => {
        emit('update', props.variant)
}

</script>

<template>
    <div class="editor-subsection" @click="handleClick">
        <button type="button" class="editor-subsection-icon" :aria-pressed="isActive === true">
            <img v-if="variant === 'body'" class="icon-subsection" src="~/assets/human.svg" alt="Тело">
            <img v-if="variant === 'wings'" class="icon-subsection"  src="~/assets/icons/wings.svg" :alt="variant">
            <img v-if="variant === 'horns'" class="icon-subsection"  src="~/assets/icons/horns.svg" :alt="variant">
            <img v-if="variant === 'tails'" class="icon-subsection"  src="~/assets/icons/tails.svg" :alt="variant">
            <img v-if="variant === 'face'" class="icon-subsection" src="~/assets/icons/face.svg" alt="Лицо целиком">
            <img v-if="variant === 'eyes'" class="icon-subsection"  src="~/assets/icons/eyes.svg" :alt="variant">
            <img v-if="variant === 'eyebrows'" class="icon-subsection"  src="~/assets/icons/eyebrows.svg" :alt="variant">
            <img v-if="variant === 'nose'" class="icon-subsection"  src="~/assets/icons/nose.svg" :alt="variant">
            <img v-if="variant === 'mouth'" class="icon-subsection"  src="~/assets/icons/mouth.svg" :alt="variant">
            <img v-if="variant === 'ears'" class="icon-subsection"  src="~/assets/icons/ears.svg" :alt="variant">
            <img v-if="variant === 'hats'" class="icon-subsection"  src="~/assets/icons/hats.svg" :alt="variant">
            <img v-if="variant === 'belts'" class="icon-subsection"  src="~/assets/icons/belts.svg" :alt="variant">
            <img v-if="variant === 'gloves'" class="icon-subsection"  src="~/assets/icons/gloves.svg" :alt="variant">
            <img v-if="variant === 'neck'" class="icon-subsection"  src="~/assets/icons/neck.svg" :alt="variant">
        </button>
    </div> 
</template>

<style scoped>
.editor-subsection {
    display: inline-block;
    margin: 0vh 0.5vw;
    border-radius: 14px;
    transition: transform .16s ease, filter .16s ease;
}
.editor-subsection:hover {
    transform: translateY(-3px);
    filter: brightness(1.06);
}
.editor-subsection-icon {
    border: none;
    background-color: rgba(255, 255, 255, 0);
    cursor: pointer;
    max-width: 50vw;
    border: 1px solid var(--color-pale-taupe);
    border-radius: 14px;
    padding: 5px;
    background: var(--color-bone);
    box-shadow: 0 3px 8px rgba(73, 56, 43, .12);
    transition: background-color .16s ease, box-shadow .16s ease;
}
.editor-subsection-icon:hover, .editor-subsection-icon[aria-pressed="true"] {
    background: var(--color-asparagus);
    box-shadow: 0 4px 12px rgba(73, 56, 43, .2);
}

.icon-subsection {
    width: 3vw;
}
</style>