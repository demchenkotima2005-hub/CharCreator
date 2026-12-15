<script setup lang="ts">
import { computed, ref } from 'vue'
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
const username = ref('')
const password = ref('')
const passwordVerification = ref('')
const error = ref('')
const loading = ref(false)
const passwordVerified = computed(() => password.value === passwordVerification.value)
const { register } = useAuth()
async function handleSubmit() {
  error.value = ''
  if (password.value.length < 6 || !passwordVerified.value) {
    error.value = 'Пароль должен содержать минимум 6 символов, а подтверждение должно совпадать.'
    return
  }
  loading.value = true
  try { await register(email.value, username.value, password.value); await navigateTo(destination.value) }
  catch (e: any) { error.value = e?.data?.detail || 'Не удалось создать аккаунт.' }
  finally { loading.value = false }
}
</script>

<template>
    <NuxtLayout name="default-small-header">
    <div class="background">
        <WidthContainer align-items="center" justify-content="center">
            <form class="login-wrapper" @submit.prevent="handleSubmit">
                <h1>Личный кабинет</h1>
                <input type="email" placeholder="адрес электронной почты" v-model="email" required>
                <input type="text" placeholder="имя пользователя" v-model="username" minlength="2" maxlength="50" required>
                <input type="password" placeholder="пароль" v-model="password" minlength="6" required>
                <input :class="{ invalid: !passwordVerified }" type="password" placeholder="подтвердите пароль" v-model="passwordVerification">
                <p v-if="error" class="form-error">{{ error }}</p>
                <div class="actions">
                    <CustomButton type="submit" :disabled="loading">{{ loading ? 'Создаём...' : 'Создать аккаунт' }}</CustomButton>
                    <RouterLink :to="{ path: '/login', query: route.query }" class="link">У меня уже есть аккаунт</RouterLink>
                </div>
            </form>
        </WidthContainer>
    </div>
    </NuxtLayout>
</template>

<style scoped>

input.invalid {
    border: 1px solid rgba(255, 61, 61, 0.544);
}
.background {
    display: flex;
    place-content: center;
    align-items: center;
    position: relative;
    isolation: isolate;
    min-height: calc(100vh - 76px);
    padding: 36px 20px;
    background-position: center center;
    background-size: cover;
    background-color: #f2ddc6;
    background-image: linear-gradient(rgba(242, 221, 198, .18), rgba(242, 221, 198, .28)), url("~/assets/auth-library-background.png");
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

h1 {
    margin: 0 0 6px;
    padding-top: 0;
    font-size: 3rem;
    place-content: center;
    background: linear-gradient(135deg, #795b43, #49382b);
    background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align:center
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
