<script setup lang="ts">
import PageHeader from '~/components/page-header.vue';

</script>

<template>
    <div class="wrapper">
    <PageHeader />
    <slot />
    </div>

</template>

<style scoped>
.wrapper {
    --site-header-height: 64px;
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    top: -1px;
}
.wrapper>*:nth-child(2) {
    flex-grow: 1;
}

</style>
