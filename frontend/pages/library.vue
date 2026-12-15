<script setup lang="ts">
import CharItem from '~/components/common/char-item.vue'
import { groupSprites, restoreEquippedItems } from '~/utils/characterAppearance'
import type { CharacterGender, SpriteCategory, SpriteItem } from '~/utils/characterAppearance'

definePageMeta({ middleware: 'account-required' })
useHead({ title: 'Мои персонажи · CharCraft' })

type Character = { id: number; name: string | null; gender: CharacterGender; equipped: Record<string, number> }
const { $api } = useNuxtApp()
const { loadMe } = useAuth()
const characters = ref<Character[]>([])
const categories = ref<SpriteCategory[]>([])
const items = ref<SpriteItem[]>([])
const loading = ref(true)
const error = ref('')
const libraryTitle = ref<HTMLHeadingElement | null>(null)
const deleteDialog = ref<HTMLDialogElement | null>(null)
const selectedCharacter = ref<Pick<Character, 'id' | 'name'> | null>(null)
const deleting = ref(false)
const deleteError = ref('')
const deleteMessage = ref('')
const cards = computed(() => {
  const categoryById = new Map(categories.value.map(category => [category.id, category]))
  const itemById = new Map(items.value.map(item => [item.id, item]))
  const bodyByGender = {
    male: groupSprites(categories.value, items.value, 'male').body?.[0],
    female: groupSprites(categories.value, items.value, 'female').body?.[0]
  }
  return characters.value.map(character => ({
    ...character,
    look: restoreEquippedItems(character.equipped, categoryById, itemById, bodyByGender[character.gender])
  }))
})

async function loadLibrary() {
  loading.value = true
  error.value = ''
  try {
    if (!await loadMe()) { await navigateTo('/login?next=library'); return }
    const [saved, spriteCategories, spriteItems] = await Promise.all([
      $api<Character[]>('/characters'),
      $api<SpriteCategory[]>('/items/categories'),
      $api<SpriteItem[]>('/items')
    ])
    characters.value = saved
    categories.value = spriteCategories
    items.value = spriteItems
  } catch {
    error.value = 'Не удалось загрузить библиотеку.'
  } finally { loading.value = false }
}
function characterTitle(character: Pick<Character, 'id' | 'name'>) {
  return character.name || 'Персонаж #' + character.id
}

function askToDelete(character: Pick<Character, 'id' | 'name'>) {
  selectedCharacter.value = character
  deleteError.value = ''
  deleteMessage.value = ''
  deleteDialog.value?.showModal()
}

async function confirmDeletion() {
  const character = selectedCharacter.value
  if (!character || deleting.value) return
  deleting.value = true
  deleteError.value = ''
  try {
    try {
      await $api('/characters/' + character.id, { method: 'DELETE' })
    } catch (cause: any) {
      if (cause?.status !== 404) throw cause
    }
    characters.value = characters.value.filter(saved => saved.id !== character.id)
    deleteMessage.value = 'Персонаж удалён: ' + characterTitle(character)
    deleteDialog.value?.close()
    await nextTick()
    libraryTitle.value?.focus()
  } catch {
    deleteError.value = 'Не удалось удалить персонажа. Попробуй ещё раз.'
  } finally { deleting.value = false }
}

onMounted(loadLibrary)
</script>

<template>
  <main class="library-container">
    <div class="header">
      <h1 ref="libraryTitle" tabindex="-1">Мои персонажи</h1>
      <NuxtLink class="text-button" to="/char">＋ Создать персонажа</NuxtLink>
    </div>
    <p v-if="deleteMessage" class="notice" role="status">{{ deleteMessage }}</p>
    <p v-if="loading">Загружаем персонажей…</p>
    <div v-else-if="error" class="error" role="alert">
      <p>{{ error }}</p>
      <button type="button" class="text-button text-button--secondary" @click="loadLibrary">Повторить</button>
    </div>
    <p v-else-if="!cards.length" class="empty">Сохранённые персонажи появятся здесь.</p>
    <div v-else class="cards">
      <article v-for="character in cards" :key="character.id" class="character-card">
        <NuxtLink class="character-link" :to="'/char?id=' + character.id">
          <CharItem class="card-preview" :gender="character.gender" :equipped="character.look" loading="lazy"/>
          <div class="card-copy">
            <strong>{{ characterTitle(character) }}</strong>
            <span>Открыть редактор →</span>
          </div>
        </NuxtLink>
        <button type="button" class="text-button text-button--secondary text-button--danger delete-link" :aria-label="'Удалить персонажа ' + characterTitle(character)"
                @click="askToDelete(character)">Удалить</button>
      </article>
    </div>

    <dialog ref="deleteDialog" class="delete-dialog" aria-labelledby="delete-title"
            @cancel="deleting && $event.preventDefault()">
      <form @submit.prevent="confirmDeletion">
        <h2 id="delete-title">Удалить персонажа?</h2>
        <p v-if="selectedCharacter">Персонаж «{{ characterTitle(selectedCharacter) }}» будет удалён без возможности восстановления.</p>
        <p v-if="deleteError" class="error" role="alert">{{ deleteError }}</p>
        <div class="dialog-actions">
          <button type="button" class="text-button text-button--secondary" autofocus :disabled="deleting" @click="deleteDialog?.close()">Отмена</button>
          <button type="submit" class="text-button text-button--danger" :disabled="deleting">{{ deleting ? 'Удаляем…' : 'Удалить' }}</button>
        </div>
      </form>
    </dialog>
  </main>
</template>

<style scoped>
.library-container { width: min(1120px, 100% - 40px); margin: 0 auto; padding: 48px 0 64px; color: var(--color-jungle-green); }
.header { display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap; margin-bottom: 32px; }
h1 { margin: 0; font-size: clamp(30px, 5vw, 46px); }
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 220px), 1fr)); gap: 24px; }
.character-card { display: grid; border: 1px solid #d6b38a; border-radius: 20px; background: var(--color-eggshell); color: inherit; overflow: hidden; text-decoration: none; }
.character-card:hover, .character-card:focus-within { border-color: var(--color-jungle-green); }
.character-link { display: block; color: inherit; text-decoration: none; }
.delete-link { justify-self: start; margin: 0 16px 16px; }
.delete-dialog { width: min(440px, 100% - 32px); padding: 24px; border: 0; border-radius: 16px; color: inherit; background: var(--color-eggshell); }
.delete-dialog::backdrop { background: #49382baa; }
.delete-dialog h2 { margin-top: 0; }
.dialog-actions { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 12px; }
.notice { padding: 10px 12px; border-radius: 8px; background: #ead0b5; }
.card-preview { height: 280px; width: 100%; }
.card-copy { display: grid; gap: 8px; padding: 16px; }
.card-copy strong { font-size: 19px; overflow-wrap: anywhere; }
.card-copy span { font-size: 14px; }
.empty { padding: 24px; border-radius: 12px; background: var(--color-eggshell); }
.error { color: #8c3730; }
</style>
