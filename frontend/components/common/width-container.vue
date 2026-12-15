<script setup lang="ts">
    const props = defineProps <{
        alignItems?: 'center'
        gap?: string
        justifyContent?: 'center'
    }>()

</script>

<template>
<div class="container-wrapper">
    <div class="container" :style="props">
        <slot></slot>
    </div>
</div>
</template>

<style scoped>
.container-wrapper {
    width: 100%;
    display: flex;
    justify-content: center;
}

.container {
    width: 880px;
    padding: 0 1rem;
    display: flex;
}
</style>
