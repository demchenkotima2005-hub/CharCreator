<script setup lang="ts">
import { ref } from 'vue'
import CustomButton from '../components/common/custom-button.vue'
import WidthContainer from '../components/common/width-container.vue'
definePageMeta({ layout: false })
const route = useRoute()
const { token, loadMe } = useAuth()
const destination = computed(() => route.query.next === 'library' ? '/library' : '/account')
onMounted(async () => {
  if (!token.value) return
  try { if (await loadMe()) await navigateTo(destination.value, { replace: true }) }
  catch { /* The form remains available if the API is temporarily unavailable. */ }
})
const email = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)
const { login } = useAuth()
async function handleSubmit() {
  error.value = ''
  loading.value = true
  try { await login(email.value, password.value); await navigateTo(destination.value) }
  catch (e: any) { error.value = e?.data?.detail || 'Не удалось войти. Проверьте email и пароль.' }
  finally { loading.value = false }
}
</script>

<template>
    <NuxtLayout name="default-small-header">
    <div class="background">
        <WidthContainer align-items="center" justify-content="center">
            <form class="login-wrapper" @submit.prevent="handleSubmit">
                <h1 class="head1">Личный кабинет</h1>
                <input type="email" placeholder="адрес электронной почты" v-model="email">
                <input type="password" placeholder="пароль" v-model="password">
                <p v-if="error" class="form-error">{{ error }}</p>
                <div class="actions">
                    <CustomButton type="submit" :disabled="loading">{{ loading ? 'Входим...' : 'Вход' }}</CustomButton>
                    <RouterLink :to="{ path: '/register', query: route.query }" class="link">Создать аккаунт</RouterLink>
                </div>
            </form>
        </WidthContainer>
    </div>
</NuxtLayout>
</template>

<style scoped>
.background {
    display: flex;
    place-content: center;
    align-items: center;
    position: relative;
    isolation: isolate;
    min-height: calc(100vh - 76px);
    padding: 36px 20px;
    background-position: center center;
    background-color: #f2ddc6;
    background-size: cover;
    background-image: linear-gradient(rgba(242, 221, 198, .18), rgba(242, 221, 198, .28)), url("~/assets/auth-library-background.png");
}

h1 {
    padding-top: 0;
    margin: 0 0 6px;
    font-size: 3rem;
    place-content: center;
    background: linear-gradient(135deg, #795b43, #49382b);
    background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center
}

.link {
    font-family: Zhizn;
    color: #795b43;
}

.actions {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    font-size: 1.2rem;
    z-index: 3;
}

.actions .text-button {
    flex: 0 1 auto;
    max-width: 55%;
}

.actions .link {
    flex: 0 1 auto;
    margin-left: auto;
    text-align: right;
}


input {
    width: 100%;
    padding: 10px 20px;
    border: none;
    font-size: 18px;
    background: var(--color-bone);
    box-shadow: 0px 4px 4px 0px color(from var(--color-pale-taupe) srgb r g b / 0.2) inset, 0px 4px 4px 0px color(from black srgb r g b / 0.2);
    z-index: 1;
}

input::placeholder {
    padding-left: 2vh;
    font-family: Kreadon;
    color: var(--color-pale-taupe);
}

.login-wrapper {
    position: relative;
    z-index: 1;
    width: min(660px, 92vw);
    min-height: 0;
    height: auto;
    display: flex;
    flex-direction: column;
    gap: 16px;
    border-radius: 24px;
    background: var(--color-eggshell);
    padding: 30px 38px;
    box-shadow: 0 18px 50px rgba(73, 56, 43, .22);
    border: 1px solid rgba(121, 91, 67, .28);
}

.form-error { color: #a33; font-size: 14px; z-index: 2; }
</style>
<style scoped>
@media (max-width: 700px) {
  .login-wrapper { width: min(94vw, 560px); padding: 26px 22px; min-height: 0; gap: 16px; }
  h1 { font-size: clamp(2rem, 8vw, 3rem); }
  .actions { flex-wrap: wrap; gap: 14px; justify-content: space-between; }
  .actions .text-button { max-width: 100%; }
  .actions .link { margin-left: auto; }
}
</style>
