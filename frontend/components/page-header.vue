<script setup lang="ts">
import SiteLogo from './common/site-logo.vue'
import WidthContainer from './common/width-container.vue'
</script>

<template>
    <header>
        <WidthContainer align-items="center">
            <NuxtLink class="home-link" to="/"><SiteLogo variant="line" /></NuxtLink>
            <nav aria-label="Навигация по сайту">
                <NavigateLink class="library" to="/library" icon="book" text="мои персонажи" />
                <NavigateLink class="account" to="/account" icon="account" text="" aria-label="Личный кабинет" />
            </nav>
        </WidthContainer>
    </header>
</template>

<style scoped>
header {
    height: var(--site-header-height, 64px);
    max-width: 100%;
    background: var(--color-gradient-green);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1;
}

nav {
    display: flex;
    align-items: center;
    margin-left: auto;
}

.account {
    margin: 0 32px;
}

@media (max-width: 540px) {
    nav {
        gap: 12px;
        padding-left: 12px;
    }

    .home-link :deep(.brand-logo) {
        font-size: clamp(20px, 6vw, 27px);
    }

    .library :deep(img) {
        width: 23px;
    }

    .library :deep(span) {
        font-size: 13px;
    }

    .account {
        margin: 0;
    }

    .account :deep(img) {
        width: 42px;
    }
}
</style>

