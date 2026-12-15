<script setup lang="ts">
    import type { IconVariant } from '~/types/common.ts'
    defineProps<{
        variant: IconVariant, 
    }>()
</script>

<template>

<img v-if="variant === 'info'" class="icon-size"  src="~/assets/icons/info.svg" alt="info">

<img v-if="variant === 'book'" class="icon-size" src="~/assets/icons/book.svg" alt="book">

<img v-if="variant === 'account'" class="icon-size" src="~/assets/account.svg" alt="account">

<img v-if="variant === 'circlePlus'" class="icon-size" src="~/assets/icons/circlePlus.svg" alt="circlePlus">

</template>

<style scoped>
/*img{
    min-height: 20px;
    max-height: 5.5vh;
}*/
</style>
