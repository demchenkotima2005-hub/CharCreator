export type CharacterGender = 'male' | 'female'
export type SpriteCategory = { id: number; code: string }
export type SpriteItem = { id: number; category_id: number; sprite_url: string }
export type EquippedItems = Partial<Record<string, SpriteItem>>

const layerOrder = [
  'background', 'tails', 'wings', 'body', 'shoes', 'bottom', 'outerwear',
  'belts', 'gloves', 'neck', 'face', 'ears', 'eyes', 'nose', 'eyebrows', 'mouth',
  'hair', 'horns', 'hats'
]
const aliases: Record<string, string> = {
  bodies: 'body', pants: 'bottom', shirt: 'outerwear', shirts: 'outerwear'
}
const femaleWreaths = new Set([
  '001-1100peTuo-OOkIIwA83JVYfh9mkeZuh_z.png',
  '002-1YOZq3QgfcjeXP4n7EvbHAJu3s_vial2G.png',
  '003-1eT51vu0eiXBYRixo8WAj2mnqqRFwWP_o.png'
])

export function spriteSlot(code: string) {
  const normalized = code.toLowerCase().replaceAll('-', '_')
  return aliases[normalized] ?? normalized
}

export function spriteGender(item: SpriteItem) {
  return item.sprite_url.match(/^\/sprites\/(?:marina\/)?(male|female)\//)?.[1]
}

export function groupSprites(categories: SpriteCategory[], items: SpriteItem[], gender: CharacterGender) {
  const categoryById = new Map(categories.map(category => [category.id, category]))
  const grouped: Record<string, SpriteItem[]> = {}
  for (const item of items) {
    const category = categoryById.get(item.category_id)
    if (!category) continue
    const itemGender = spriteGender(item)
    if (itemGender && itemGender !== gender) continue
    const slot = spriteSlot(category.code)
    grouped[slot] ??= []
    grouped[slot].push(item)
  }
  return grouped
}

export function restoreEquippedItems(
  saved: Record<string, number>,
  categories: Map<number, SpriteCategory>,
  items: Map<number, SpriteItem>,
  defaultBody?: SpriteItem
): EquippedItems {
  const equipped: EquippedItems = {}
  for (const [categoryId, itemId] of Object.entries(saved)) {
    const category = categories.get(Number(categoryId))
    const item = items.get(itemId)
    if (category && item?.category_id === category.id) equipped[spriteSlot(category.code)] = item
  }
  equipped.body ??= defaultBody
  return equipped
}

export function getCharacterLayers(equipped: EquippedItems, gender: CharacterGender) {
  return layerOrder.flatMap(slot => {
    const src = equipped[slot]?.sprite_url
    if (!src) return []
    // Only the three female wreath exports sit above the head on the 3000px source canvas.
    const isFemaleWreath = slot === 'hats' && gender === 'female'
      && femaleWreaths.has(src.split('/').pop() ?? '')
    return [{ slot, src, offsetY: isFemaleWreath ? 200 : 0 }]
  })
}

export function getSpriteCanvas(equipped: EquippedItems) {
  return equipped.body?.sprite_url.startsWith('/sprites/marina/')
    ? { width: 700, height: 1024 }
    : { width: 1630, height: 3000 }
}
