<script setup lang="ts">

</script>

<template>
  <div class="container-wrapper">
      <div class="container">
          <slot></slot>
      </div>
  </div>
</template>
  
<style scoped>
.container-wrapper {
  max-width: 270px;
  max-height: 270px;
}

.container {
  align-items: center;
  justify-content: center;
  width: 270px;
  height: 270px;
  display: flex;
  background-color: #BA9875;
  border-radius: 30px;
}

</style>