<script setup lang="ts">
import SiteLogo from './common/site-logo.vue';
import WidthContainer from './common/width-container.vue';
</script> 

<template>
<header>
    <a href="/"><SiteLogo variant="line"/></a>
</header>
</template>

<style scoped>
header {
    height: 64px;
    max-width: 100%;
    background: var(--color-gradient-green);
    display: flex;
    align-items: center;
    justify-content: center;
}

nav {
    display: flex;
    align-items: center;
    margin-left: 64px;
    margin-right: auto;
    gap: 32px;
}
</style>