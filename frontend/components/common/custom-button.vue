<script setup lang="ts">
    defineProps <{
        type?: 'button' | 'submit'

    }>()
</script>

<template>
    <button class="text-button" :type="type"><slot></slot></button>
</template>
