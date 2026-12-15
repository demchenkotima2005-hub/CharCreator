<script setup lang="ts">
</script>

<template>
    <div class="wrapper">
    <PageHeader />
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
