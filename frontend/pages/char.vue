<script setup lang="ts">
import type { SectionVariant } from '~/types/common'
import WidthContainer from '~/components/common/width-container.vue'
import EditorItem from '~/components/editor-item.vue'
import CharItem from '~/components/common/char-item.vue'
import { computed, onMounted, ref } from 'vue'
import { getCharacterLayers, groupSprites, restoreEquippedItems, getSpriteCanvas, spriteGender } from '~/utils/characterAppearance'
import type { CharacterGender, EquippedItems, SpriteCategory, SpriteItem } from '~/utils/characterAppearance'

definePageMeta({ layout: false })
const { $api } = useNuxtApp()
const route = useRoute()
const router = useRouter()
const activeCategory = ref<SectionVariant>('outerwear')
const currentGender = ref<CharacterGender>('male')
const error = ref('')
const savedMessage = ref('')
const ready = ref(false)
const saving = ref(false)
const downloading = ref(false)
const characterName = ref('')
const genderDialog = ref<HTMLDialogElement | null>(null)
const pendingGender = ref<CharacterGender>('male')
const categories = ref<SpriteCategory[]>([])
const allItems = ref<SpriteItem[]>([])
const characterId = ref<number | null>(route.query.id ? Number(route.query.id) : null)
const faceSlots = ['face', 'eyes', 'eyebrows', 'nose', 'mouth', 'ears'] as const
const editorSlots = ['hair', ...faceSlots, 'outerwear', 'bottom']
const sections = [
  { variant: 'hair', label: 'Волосы' },
  { variant: 'face', label: 'Лицо' },
  { variant: 'outerwear', label: 'Верхняя одежда' },
  { variant: 'bottom', label: 'Нижняя одежда' }
] as const
const equippedItems = ref<EquippedItems>({})
const categoryById = computed(() => new Map(categories.value.map(category => [category.id, category])))
const itemsById = computed(() => new Map(allItems.value.map(item => [item.id, item])))
const availableItems = computed(() => groupSprites(categories.value, allItems.value, currentGender.value))
const availableFaceSlots = computed(() => faceSlots.filter(slot => itemsFor(slot).length))
const hasGenderVariants = computed(() => allItems.value.some(item => spriteGender(item)))
const currentSection = computed(() => sections.find(section =>
  activeCategory.value === section.variant ||
  (section.variant === 'face' && faceSlots.some(slot => slot === activeCategory.value))
))

function openSection(variant: SectionVariant) {
  activeCategory.value = variant === 'face' ? availableFaceSlots.value[0] ?? 'face' : variant
}

function itemsFor(slot: string) {
  return availableItems.value[slot] ?? []
}
function clearCharacterAssets() {
  equippedItems.value = { body: equippedItems.value.body }
  savedMessage.value = ''
}
function selectItem(slot: string, item?: SpriteItem) {
  equippedItems.value[slot] = item
  savedMessage.value = ''
}
async function loadData() {
  try {
    const [loadedCategories, loadedItems] = await Promise.all([
      $api<SpriteCategory[]>('/items/categories'),
      $api<SpriteItem[]>('/items')
    ])
    categories.value = loadedCategories
    allItems.value = loadedItems
  } catch {
    error.value = 'Не удалось загрузить каталог предметов.'
    return
  }

  if (characterId.value !== null) {
    try {
      const character = await $api<{ gender: CharacterGender; name: string | null; equipped: Record<string, number> }>(
        '/characters/' + characterId.value
      )
      currentGender.value = character.gender
      characterName.value = character.name ?? ''
      equippedItems.value = restoreEquippedItems(
        character.equipped, categoryById.value, itemsById.value, itemsFor('body')[0]
      )
    } catch (e: any) {
      error.value = e?.data?.detail || 'Не удалось загрузить персонажа.'
      return
    }
  }

  equippedItems.value.body ??= itemsFor('body')[0]
  ready.value = true
}
async function saveCharacter() {
  if (!ready.value || saving.value) return
  error.value = ''
  savedMessage.value = ''
  saving.value = true
  try {
    const equipped: Record<number, number> = {}
    for (const item of Object.values(equippedItems.value)) {
      if (item) equipped[item.category_id] = item.id
    }
    const result = await $api<{ id: number }>('/characters/save', {
      method: 'POST',
      body: { id: characterId.value, name: characterName.value.trim() || null, gender: currentGender.value, equipped }
    })
    characterId.value = result.id
    if (route.query.id !== String(result.id)) {
      await router.replace({ query: { ...route.query, id: String(result.id) } })
    }
    savedMessage.value = 'Персонаж сохранён!'
  } catch (e: any) {
    error.value = e?.status === 401
      ? 'Войди в аккаунт, чтобы сохранить персонажа.'
      : (e?.data?.detail || 'Не удалось сохранить персонажа.')
  } finally {
    saving.value = false
  }
}
function requestGenderChange(gender: CharacterGender) {
  pendingGender.value = gender
  genderDialog.value?.showModal()
}
function confirmGenderChange() {
  currentGender.value = pendingGender.value
  if (currentSection.value?.variant === 'face') openSection('face')
  equippedItems.value = { body: itemsFor('body')[0] }
  savedMessage.value = ''
  genderDialog.value?.close()
}
function randomize() {
  const next: EquippedItems = { body: equippedItems.value.body }
  for (const slot of editorSlots) {
    const choices = itemsFor(slot)
    if (choices.length) next[slot] = choices[Math.floor(Math.random() * choices.length)]
  }
  equippedItems.value = next
  savedMessage.value = ''
}
async function downloadCharacter() {
  const layers = getCharacterLayers(equippedItems.value, currentGender.value)
  if (!layers.length || downloading.value) return
  downloading.value = true
  error.value = ''
  try {
    const canvas = document.createElement('canvas')
    const dimensions = getSpriteCanvas(equippedItems.value)
    canvas.width = dimensions.width
    canvas.height = dimensions.height
    const context = canvas.getContext('2d')
    if (!context) throw new Error('Canvas unavailable')
    const images = await Promise.all(layers.map(async layer => {
      const image = new Image()
      if (new URL(layer.src, location.href).origin !== location.origin) image.crossOrigin = 'anonymous'
      image.src = layer.src
      await image.decode()
      return image
    }))
    for (const [index, layer] of layers.entries()) {
      const image = images[index]
      const scale = Math.min(canvas.width / image.width, canvas.height / image.height)
      const width = image.width * scale
      const height = image.height * scale
      context.drawImage(image, (canvas.width - width) / 2, (canvas.height - height) / 2 + layer.offsetY, width, height)
    }
    const blob = await new Promise<Blob | null>(resolve => canvas.toBlob(resolve, 'image/png'))
    if (!blob) throw new Error('PNG encoding failed')
    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')
    const fileName = characterName.value.trim().replace(/[\\/:*?"<>|]+/g, '-').replace(/[. ]+$/, '')
    link.href = url
    link.download = (fileName || 'CharCraft') + '.png'
    link.click()
    window.setTimeout(() => URL.revokeObjectURL(url), 1000)
  } catch {
    error.value = 'Не удалось скачать PNG. Проверь, что все выбранные спрайты загрузились.'
  } finally { downloading.value = false }
}
onMounted(loadData)
</script>

<template>
    <NuxtLayout name="default-without-footer">
    <div class="background">
        <WidthContainer align-items="center" justify-content="center">
            <div class="char-panel-wrapper" align-items="center" justify-content="center">
                <input v-model="characterName" class="character-name" aria-label="Имя персонажа" placeholder="Имя персонажа" maxlength="80" @input="savedMessage = ''">
                <CharItem class="character-preview" :gender="currentGender" :equipped="equippedItems"/>
                <Down :disabled="!ready || downloading || !equippedItems.body" @activate="downloadCharacter"/>
                <Trash @clearAssets="clearCharacterAssets"/>
                <Random :disabled="!ready" @activate="randomize"/>
                <Sex v-if="hasGenderVariants" :current-gender="currentGender" @updateGender="requestGenderChange"/>
                <div class="character-actions">
                    <button type="button" class="text-button save-character" :disabled="!ready || saving" @click="saveCharacter">{{ saving ? 'Сохраняем…' : 'Сохранить персонажа' }}</button>
                    <p class="save-status" :class="error ? 'api-error' : 'save-message'" role="status">{{ error || savedMessage }}</p>
                </div>
            </div>
            <nav class="editor-sections" aria-label="Категории редактора">
                <EditorSection v-for="section in sections" :key="section.variant"
                               :class="'section-' + section.variant" :variant="section.variant"
                               :label="section.label" :is-active="currentSection?.variant === section.variant"
                               @update="openSection(section.variant)"/>
            </nav>
            <div class="editor-panel-wrapper">
                <h2 class="section-title">{{ currentSection?.label }}</h2>
                <div v-if="currentSection?.variant === 'face' && availableFaceSlots.length > 1" class="sub-sections">
                    <EditorSubsection v-for="slot in availableFaceSlots" :key="slot" :variant="slot"
                                      :is-active="activeCategory === slot" @update="activeCategory = $event"/>
                </div>
                <p v-if="ready && !itemsFor(activeCategory).length" class="catalog-empty">Для этой категории пока нет предметов.</p>
                <div v-if="itemsFor(activeCategory).length" class="editor-items">
                    <EditorItem clear image-url="" label="Снять выбранную деталь"
                                :selected="!equippedItems[activeCategory]" @select="selectItem(activeCategory)"/>
                    <EditorItem v-for="(item, index) in itemsFor(activeCategory)" :key="item.id"
                                :image-url="item.sprite_url" :label="'Вариант ' + (index + 1)"
                                :selected="equippedItems[activeCategory]?.id === item.id"
                                @select="selectItem(activeCategory, item)"/>
                </div>
            </div>
        </WidthContainer>
        <dialog ref="genderDialog" class="gender-dialog" aria-labelledby="gender-title">
            <h2 id="gender-title">Сменить пол персонажа?</h2>
            <p>Выбранные детали внешности, одежда и аксессуары сбросятся.</p>
            <div class="gender-actions">
                <button type="button" class="text-button text-button--secondary" autofocus @click="genderDialog?.close()">Отмена</button>
                <button type="button" class="text-button" @click="confirmGenderChange">Сменить пол</button>
            </div>
        </dialog>
    </div>
</NuxtLayout>
</template>

<style scoped>
.background {
    display: flex;
    place-content: center;
    background: var(--color-eggshell);
    background-image: linear-gradient(135deg, rgba(234,208,181,.55), rgba(242,221,198,.88)), url("~/assets/char-back.svg");
    background-size: cover;
}

.editor-sections 
{
    padding-left: 0.3vw;
    flex-direction: column;
    position: absolute;
    top: 14vh;
    left: 41.2vw;
}

.editor-panel-wrapper {
    display: block;
    position: absolute;
    top: 12vh;
    left: 48vw;
    width: 44vw;
    height: 84vh;
    gap: 16px;
    background: var(--color-bone);
    border: 1px solid var(--color-pale-taupe);
    border-radius: 22px;
    box-shadow: 0 12px 32px rgba(73, 56, 43, .14);
    padding: 2.4vh 3.2vw;
    overflow: auto;
    scrollbar-width: none;
}

.sub-sections {
    display: flex;
    justify-content: center;
}

.char-panel-wrapper {
    display: grid;
    grid-template-rows: auto minmax(0, 1fr) auto;
    justify-items: center;
    row-gap: 1vh;
    position: absolute;
    top: 12vh;
    left: 12vw;
    width: 34vw;
    height: 84vh;
    padding: 1.2vh 0 1.5vh;
    background: var(--color-eggshell);
}
.character-preview { width: 22vw; height: 100%; }
.character-name {
    z-index: 3;
    width: 22vw;
    box-sizing: border-box;
    padding: 6px 12px;
    border: 1px solid var(--color-asparagus);
    border-radius: 18px;
    background: var(--color-eggshell);
    color: var(--color-jungle-green);
    box-shadow: inset 0 0 0 3px var(--color-bone);
    font: clamp(16px, 1.35vw, 22px)/1.2 Zhizn, Kreadon, sans-serif;
    text-align: center;
    transition: border-color .15s, box-shadow .15s;
}
.character-name::placeholder { color: var(--color-mughal-green); opacity: .8; }
.character-name:hover { border-color: var(--color-mughal-green); }
.character-name:focus {
    border-color: var(--color-mughal-green);
    outline: 2px solid var(--color-mughal-green);
    outline-offset: 2px;
}
.gender-dialog { width: min(420px, 100% - 32px); padding: 24px; border: 0; border-radius: 16px; background: var(--color-eggshell); color: var(--color-jungle-green); }
.gender-dialog::backdrop { background: #49382baa; }
.gender-dialog h2 { margin-top: 0; }
.gender-actions { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 12px; }
.character-actions { display: grid; gap: 4px; width: 22vw; }
.save-character { width: 100%; padding-inline: clamp(6px, 1vw, 17px); }
.editor-items { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 112px), 1fr)); gap: 12px; }
.section-title { margin: 0 8px 8px; color: var(--color-jungle-green); }
.catalog-empty { margin-inline: 8px; color: var(--color-mughal-green); }
.save-status { min-height: 1.25em; margin: 0; font-size: 13px; line-height: 1.25; text-align: center; overflow-wrap: anywhere; }
.api-error { color: #a33; }
</style>