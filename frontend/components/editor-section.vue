<script setup lang="ts">
import type { SectionVariant } from '~/types/common'
import sectionImg from '~/assets/section.svg'
import activeSectionImg from '~/assets/activeSection.svg'
var props = defineProps<{
        variant: SectionVariant,
        isActive: Boolean,
        label?: string,
    }>()

const emit = defineEmits(['update'])

const handleClick = () => {
    if (props.variant == 'body_parts') { 
        emit('update', 'body')
    } 
    else if (props.variant == 'face') {
        emit('update', 'eyes')
    } 
    else if (props.variant == 'accessories') {
        emit('update', 'hats')
    } 
    else {
        emit('update', props.variant)
    }
}

</script>

<template>
    <div class="editor-section" @click="handleClick">
        <img alt="section" :src="isActive ? activeSectionImg : sectionImg">
        <button type="button" class="editor-section-icon" :aria-label="label || variant" :aria-pressed="isActive === true" :title="label">
            <img v-if="variant === 'background'" class="icon-section"  src="~/assets/icons/background.svg" alt="background">
            <img v-if="variant === 'body_parts'" class="icon-section"  src="~/assets/icons/body_parts.svg" alt="body_parts">
            <img v-if="variant === 'bottom'" class="icon-section"  src="~/assets/icons/bottom.svg" alt="bottom">
            <img v-if="variant === 'face'" class="icon-section"  src="~/assets/icons/face.svg" alt="face">
            <img v-if="variant === 'hair'" class="icon-section"  src="~/assets/icons/hair.svg" alt="hair">
            <img v-if="variant === 'accessories'" class="icon-section"  src="~/assets/icons/jewelry.svg" alt="jewelry">
            <img v-if="variant === 'outerwear'" class="icon-section"  src="~/assets/icons/outerwear.svg" alt="outerwear">
            <img v-if="variant === 'shoes'" class="icon-section"  src="~/assets/icons/shoes.svg" alt="shoes">
        </button>
    </div> 
</template>

<style scoped>
.editor-section {
    display: flex;
    max-height: 7vh;
    margin-bottom: 1.4vh;
    cursor: pointer;
    transition: transform .16s ease, filter .16s ease;
}
.editor-section:hover {
    transform: translateX(4px);
    filter: brightness(1.06);
}
.editor-section:active {
    transform: translateX(1px) scale(.98);
}
.editor-section-icon {
    position: relative;
    top: 0px;
    left: -78px;
    border: none;
    background-color: rgba(255, 255, 255, 0);
    cursor: pointer;
    max-width: 100;
    cursor: pointer;
}

.icon-section {
    height: 78%;
}
</style>