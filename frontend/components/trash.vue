<script setup lang="ts">

const emit = defineEmits(['clearAssets']);
</script>

<template>
<button class="trash-item"  @click="emit('clearAssets')">
    <img src="~/assets/trash.svg">
</button>
</template>

<style scoped>
.trash-item {
    display: grid;
    position: absolute;
    justify-content: center;
    align-items: center;
    left: 29vw; top: 72vh;
    width: 4vw;
    aspect-ratio: 1;
    padding: .55vw;
    border: 2px solid var(--color-pale-taupe);
    border-radius: 18px;
    background: var(--color-bone);
    box-shadow: 0 4px 0 rgba(73, 56, 43, .15), 0 7px 14px rgba(73, 56, 43, .12);
    cursor: pointer;
    transition: transform .16s ease, background-color .16s ease, box-shadow .16s ease;
}
.trash-item:hover:not(:disabled) {
    transform: translateY(-3px);
    background: var(--color-eggshell);
    box-shadow: 0 7px 0 rgba(73, 56, 43, .12), 0 10px 18px rgba(73, 56, 43, .18);
}
.trash-item:active:not(:disabled) {
    transform: translateY(2px);
    box-shadow: 0 2px 0 rgba(73, 56, 43, .18);
}
.trash-item:focus-visible { outline: 3px solid var(--color-pale-taupe); outline-offset: 3px; }
.trash-item:disabled { opacity: .45; cursor: default; filter: grayscale(.2); }
.trash-item img { width: 100%; height: 100%; object-fit: contain; }
</style>