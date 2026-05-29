<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { cardsApi } from '@/api/cards'
import { uploadsApi } from '@/api/uploads'
import type { Category, Tag } from '@/types'

const emit = defineEmits<{
  created: []
}>()

const props = defineProps<{
  categories: Category[]
  tags: Tag[]
}>()

const inputRef = ref<HTMLTextAreaElement>()
const content = ref('')
const selectedCategoryId = ref<number | null>(null)
const selectedTagIds = ref<number[]>([])
const loading = ref(false)
const showOptions = ref(false)

onMounted(() => {
  inputRef.value?.focus()
})

function isUrl(text: string): boolean {
  try {
    new URL(text)
    return true
  } catch {
    return false
  }
}

async function handleSave() {
  if (!content.value.trim()) return
  
  loading.value = true
  try {
    const type = isUrl(content.value) ? 'link' : 'idea'
    const { data: card } = await cardsApi.createCard({
      type,
      content: content.value,
      source_url: type === 'link' ? content.value : undefined,
      category_id: selectedCategoryId.value || undefined,
      tag_ids: selectedTagIds.value.length > 0 ? selectedTagIds.value : undefined,
    })
    
    content.value = ''
    selectedCategoryId.value = null
    selectedTagIds.value = []
    showOptions.value = false
    emit('created')
  } catch (e) {
    console.error('Failed to create card:', e)
  } finally {
    loading.value = false
  }
}

async function handleFileUpload(event: Event) {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]
  if (!file) return
  
  loading.value = true
  try {
    const { data: card } = await cardsApi.createCard({
      type: 'image',
      title: file.name,
    })
    
    await uploadsApi.uploadFile(card.id, file)
    content.value = ''
    emit('created')
  } catch (e) {
    console.error('Failed to upload file:', e)
  } finally {
    loading.value = false
    input.value = ''
  }
}
</script>

<template>
  <div class="bg-white dark:bg-gray-800 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 p-4">
    <textarea
      ref="inputRef"
      v-model="content"
      placeholder="Write your idea, paste a link, or drop an image..."
      rows="3"
      class="w-full resize-none bg-transparent text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none text-lg"
      @keydown.meta.enter="handleSave"
      @keydown.ctrl.enter="handleSave"
    />
    
    <div class="flex items-center justify-between mt-3 pt-3 border-t border-gray-100 dark:border-gray-700">
      <div class="flex items-center gap-2">
        <button
          @click="showOptions = !showOptions"
          class="p-2 text-gray-500 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
          </svg>
        </button>
        
        <label class="p-2 text-gray-500 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg cursor-pointer">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
          </svg>
          <input type="file" accept="image/*" class="hidden" @change="handleFileUpload" />
        </label>
      </div>
      
      <div class="flex items-center gap-3">
        <span v-if="content" class="text-sm text-gray-400">
          {{ isUrl(content) ? 'Link' : 'Idea' }}
        </span>
        <button
          @click="handleSave"
          :disabled="!content.trim() || loading"
          class="px-4 py-2 bg-blue-500 text-white rounded-xl font-medium hover:bg-blue-600 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {{ loading ? 'Saving...' : 'Save' }}
        </button>
      </div>
    </div>
    
    <div v-if="showOptions" class="mt-3 pt-3 border-t border-gray-100 dark:border-gray-700 space-y-3">
      <div>
        <label class="text-sm text-gray-500 mb-1 block">Category</label>
        <select
          v-model="selectedCategoryId"
          class="w-full px-3 py-2 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-white"
        >
          <option :value="null">None</option>
          <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
        </select>
      </div>
      
      <div>
        <label class="text-sm text-gray-500 mb-1 block">Tags</label>
        <div class="flex flex-wrap gap-2">
          <button
            v-for="tag in tags"
            :key="tag.id"
            @click="
              selectedTagIds.includes(tag.id)
                ? (selectedTagIds = selectedTagIds.filter(id => id !== tag.id))
                : selectedTagIds.push(tag.id)
            "
            :class="[
              'px-3 py-1 rounded-full text-sm border',
              selectedTagIds.includes(tag.id)
                ? 'bg-blue-500 text-white border-blue-500'
                : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 border-gray-200 dark:border-gray-600'
            ]"
          >
            {{ tag.name }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
