<script setup lang="ts">
import type { IconVariant } from '../types/common'
import CustomIcon from './common/custom-icon.vue';

defineProps<{
    icon?: IconVariant
    text: string
    to: string

}>()
</script>

<template>
    <NuxtLink :to="to" class="routerlink">
        <span>
            {{ text }}
        </span>
        <CustomIcon v-if="icon !== undefined" :variant="icon" />
    </NuxtLink>
</template>

<style scoped>
span {
    /*font-size: 16px;*/
    font-family: Zhizn;
    margin-left: 4px;
    color: var(--color-eggshell);
}

.routerlink {
    display: inline-flex;
    align-items: center;
}
</style>
