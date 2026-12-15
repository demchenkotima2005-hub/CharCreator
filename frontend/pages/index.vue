<script setup lang="ts">
import cubeBG from '@/assets/cubeBackground.svg'
import mainBG from '@/assets/mainPageBackground.png'
</script>

<template>
    <div class="home">
        <section class="hero" aria-labelledby="home-title">
            <img class="hero-image" :src="mainBG" alt="" width="1672" height="941" fetchpriority="high">
            <h1 id="home-title" class="hero-title">CharCraft</h1>
            <NuxtLink class="text-button hero-action" to="/char">
                Попробовать сейчас
            </NuxtLink>
        </section>

        <section class="team-info" :style="{ backgroundImage: `url(${cubeBG})` }">
            <div class="team-copy">
                <h2>Проект CharCraft</h2>
                <p>
                    Мы команда <span class="team-brand">CharCraft</span> и нам есть, что рассказать.
                    Мы творцы цифровых миров, архитекторы виртуальных вселенных, мы — создатели
                    приложения-редактора для внешности по мотивам “Dungeons and Dragons”.
                </p>
            </div>
        </section>
    </div>
</template>

<style scoped>
.hero {
    position: relative;
    isolation: isolate;
    overflow: clip;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: clamp(24px, 8vh, 100px);
    min-height: calc(100vh - var(--site-header-height));
    min-height: calc(100svh - var(--site-header-height));
    padding: 24px 16px 8vh;
    background: radial-gradient(ellipse at center, #ffdfb1, #d6b38a 85%);
    text-align: center;
}

.hero-image {
    position: absolute;
    /* Anchor the artwork to the viewport so the header can resize independently. */
    inset: calc(-1 * var(--site-header-height)) 0 auto;
    z-index: -1;
    width: 100%;
    height: 100vh;
    height: 100svh;
    object-fit: cover;
}

.hero-title {
    font-size: clamp(44px, 5vw, 72px);
}

.hero-action {
    min-height: 56px;
    border-radius: 999px;
    --button-block-padding: 12px;
    padding-inline: clamp(20px, 4vw, 56px);
    font-size: clamp(21px, 2.4vw, 32px);
}

.team-info {
    display: grid;
    place-items: center;
    padding: clamp(24px, 4vw, 48px) 16px;
    background-color: var(--color-eggshell);
    text-align: center;
}

.team-copy {
    width: min(100%, 1040px);
    padding: clamp(20px, 4vw, 48px);
    border-radius: 32px;
    background: rgb(214 179 138 / 70%);
    font-size: clamp(18px, 2vw, 28px);
}

.team-copy h2,
.team-brand {
    font-family: Zhizn, sans-serif;
}

.team-copy p {
    margin: 0.6em 0 0;
}
</style>

