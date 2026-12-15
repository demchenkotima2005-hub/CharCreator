<script setup lang="ts">
import PageHeaderLogo from '~/components/page-header-logo.vue';

</script>

<template>
    <div class="wrapper">
    <PageHeaderLogo />
    <slot />
    </div>

</template>

<style scoped>
.wrapper {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
}
.wrapper>*:nth-child(2) {
    flex-grow: 1;
}

</style>
