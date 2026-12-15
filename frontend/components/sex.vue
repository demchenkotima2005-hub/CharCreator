<script setup lang="ts">
const props = defineProps<{ currentGender: 'male' | 'female' }>()
const emit = defineEmits<{ updateGender: [gender: 'male' | 'female'] }>()
const toggleGender = () => emit('updateGender', props.currentGender === 'male' ? 'female' : 'male')
</script>

<template>
    <button class="sex-item" @click="toggleGender">
        <img class="sex-icon" v-if="currentGender === 'male'" src="~/assets/human.svg" width="60" alt="Сменить пол">
        <img class="sex-icon" v-else src="~/assets/woman.svg" width="60" alt="Сменить пол">
    </button>
</template>

<style scoped>
.sex-item {
    display: grid;
    justify-content: center;
    position: absolute;
    left: 0.4vw;
    top: 58vh;
    width: 5vw;
    background-color: rgba(255, 255, 255, 0);
    border: none;
    cursor: pointer;
}
</style>
