<script setup lang="ts">
defineProps<{ disabled?: boolean }>()
defineEmits<{ activate: [] }>()
</script>

<template>
    <button type="button" class="random-item" aria-label="Случайный образ" title="Случайный образ"
            :disabled="disabled" @click="$emit('activate')">
        <img src="~/assets/random.svg" alt="">
    </button>
</template>

<style scoped>
.random-item {
    display: grid;
    position: absolute;
    justify-content: center;
    align-items: center;
    left: 1vw; top: 72vh;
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
.random-item:hover:not(:disabled) {
    transform: translateY(-3px);
    background: var(--color-eggshell);
    box-shadow: 0 7px 0 rgba(73, 56, 43, .12), 0 10px 18px rgba(73, 56, 43, .18);
}
.random-item:active:not(:disabled) {
    transform: translateY(2px);
    box-shadow: 0 2px 0 rgba(73, 56, 43, .18);
}
.random-item:focus-visible { outline: 3px solid var(--color-pale-taupe); outline-offset: 3px; }
.random-item:disabled { opacity: .45; cursor: default; filter: grayscale(.2); }
.random-item img { width: 100%; height: 100%; object-fit: contain; }
</style>