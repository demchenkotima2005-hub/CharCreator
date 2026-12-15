<script setup lang="ts">
definePageMeta({ middleware: 'account-required' })
useHead({ title: 'Личный кабинет · CharCraft' })

const { user, loadMe, updateProfile, changePassword, deleteAccount, logout } = useAuth()
const email = ref('')
const username = ref('')
const profilePassword = ref('')
const currentPassword = ref('')
const newPassword = ref('')
const repeatedPassword = ref('')
const deletionPassword = ref('')
const deleteDialog = ref<HTMLDialogElement | null>(null)
const loading = ref(true)
const busy = ref(false)
const message = ref('')
const error = ref('')
const deletionError = ref('')

function errorText(cause: any, fallback: string) {
  const detail = cause?.data?.detail
  return typeof detail === 'string' ? detail : fallback
}

async function loadProfile() {
  loading.value = true
  error.value = ''
  try {
    const profile = await loadMe()
    if (!profile) { await navigateTo('/login'); return }
    email.value = profile.email
    username.value = profile.username
  } catch {
    error.value = 'Не удалось загрузить данные аккаунта.'
  } finally { loading.value = false }
}
onMounted(loadProfile)

async function saveProfile() {
  busy.value = true
  message.value = ''
  error.value = ''
  try {
    await updateProfile(email.value, username.value, profilePassword.value)
    email.value = user.value!.email
    username.value = user.value!.username
    profilePassword.value = ''
    message.value = 'Данные обновлены.'
  } catch (cause) {
    error.value = errorText(cause, 'Не удалось обновить данные. Проверь почту и имя пользователя.')
  } finally { busy.value = false }
}

async function savePassword() {
  message.value = ''
  error.value = ''
  if (newPassword.value !== repeatedPassword.value) {
    error.value = 'Новые пароли не совпадают.'
    return
  }
  busy.value = true
  try {
    await changePassword(currentPassword.value, newPassword.value)
    currentPassword.value = newPassword.value = repeatedPassword.value = ''
    message.value = 'Пароль изменён.'
  } catch (cause) {
    error.value = errorText(cause, 'Не удалось изменить пароль.')
  } finally { busy.value = false }
}

function openDeletion() {
  deletionPassword.value = ''
  deletionError.value = ''
  deleteDialog.value?.showModal()
}

async function confirmDeletion() {
  busy.value = true
  deletionError.value = ''
  try {
    await deleteAccount(deletionPassword.value)
  } catch (cause) {
    deletionError.value = errorText(cause, 'Не удалось удалить аккаунт.')
  } finally { busy.value = false }
}
</script>

<template>
  <main class="account-page">
    <div class="account-heading">
      <h1>Личный кабинет</h1>
      <button v-if="user" type="button" class="text-button text-button--secondary" :disabled="busy" @click="logout">Выйти</button>
    </div>
    <p v-if="loading">Загружаем данные…</p>
    <p v-if="error" class="notice error" role="alert">{{ error }}</p>
    <p v-if="message" class="notice" role="status">{{ message }}</p>
    <button v-if="!loading && !user" type="button" class="text-button text-button--secondary" @click="loadProfile">Повторить</button>
    <template v-if="!loading && user">
      <div class="account-forms">
        <form class="account-card" @submit.prevent="saveProfile">
          <h2>Профиль</h2>
          <label>Имя пользователя<input v-model="username" autocomplete="username" minlength="2" maxlength="50" required></label>
          <label>Электронная почта<input v-model="email" type="email" autocomplete="email" required></label>
          <label>Текущий пароль<input v-model="profilePassword" type="password" autocomplete="current-password" required></label>
          <button type="submit" class="text-button" :disabled="busy">Сохранить данные</button>
        </form>
        <form class="account-card" @submit.prevent="savePassword">
          <h2>Изменить пароль</h2>
          <label>Текущий пароль<input v-model="currentPassword" type="password" autocomplete="current-password" required></label>
          <label>Новый пароль<input v-model="newPassword" type="password" autocomplete="new-password" minlength="6" maxlength="72" required></label>
          <label>Повтори новый пароль<input v-model="repeatedPassword" type="password" autocomplete="new-password" required></label>
          <button type="submit" class="text-button" :disabled="busy">Изменить пароль</button>
        </form>
      </div>
      <div class="account-footer">
        <NuxtLink to="/library">Мои персонажи →</NuxtLink>
        <button type="button" class="text-button text-button--secondary text-button--danger" :disabled="busy" @click="openDeletion">Удалить аккаунт</button>
      </div>
    </template>

    <dialog ref="deleteDialog" class="account-dialog" aria-labelledby="delete-title" @cancel="busy && $event.preventDefault()">
      <form class="account-card" @submit.prevent="confirmDeletion">
        <h2 id="delete-title">Удалить аккаунт?</h2>
        <p>Профиль и все сохранённые персонажи будут удалены без возможности восстановления.</p>
        <label>Текущий пароль<input v-model="deletionPassword" type="password" autocomplete="current-password" required></label>
        <p v-if="deletionError" class="error" role="alert">{{ deletionError }}</p>
        <div class="dialog-actions">
          <button type="button" class="text-button text-button--secondary" :disabled="busy" @click="deleteDialog?.close()">Отмена</button>
          <button type="submit" class="text-button text-button--danger" :disabled="busy">Удалить аккаунт</button>
        </div>
      </form>
    </dialog>
  </main>
</template>

<style scoped>
.account-page { width: 100%; min-height: calc(100vh - 76px); margin: 0 auto; padding: 48px max(20px, calc((100% - 940px) / 2)) 64px; color: var(--color-jungle-green); background-color: #f2ddc6; background-image: linear-gradient(rgba(242, 221, 198, .42), rgba(242, 221, 198, .58)), url("~/assets/auth-background.png"); background-position: center; background-size: cover; background-attachment: fixed; }
.account-heading, .account-footer, .dialog-actions { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; }
.account-heading { margin-bottom: 24px; }
.account-heading h1 { margin: 0; font-size: clamp(30px, 5vw, 46px); }
.account-forms { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 22px; }
.account-card { display: grid; gap: 16px; padding: 24px; background: rgba(242, 221, 198, .94); border: 1px solid rgba(121, 91, 67, .25); border-radius: 20px; box-shadow: 0 14px 36px rgba(73, 56, 43, .16); backdrop-filter: blur(5px); }
.account-card h2, .account-card p { margin: 0; }
.account-card label { display: grid; gap: 6px; }
input { width: 100%; padding: 10px 12px; border: 1px solid #b88e68; border-radius: 8px; color: inherit; background: #fff4e8; font: inherit; }
.account-footer { margin-top: 24px; }
.account-footer a { color: inherit; font-weight: 600; }
.account-dialog { padding: 0; border: 1px solid rgba(121, 91, 67, .25); border-radius: 20px; color: inherit; width: min(460px, 100% - 32px); background: #f2ddc6; box-shadow: 0 18px 50px rgba(73, 56, 43, .22); }
.account-dialog::backdrop { background: #49382baa; }
.notice { padding: 10px 12px; border-radius: 8px; background: rgba(234, 208, 181, .95); }
.error { color: #8c3730; }
</style>

<style scoped>
@media (max-width: 700px) { .account-page { padding: 32px 18px 48px; background-attachment: scroll; } }
</style>
