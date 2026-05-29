<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import AppLayout from '@/layouts/AppLayout.vue'
import { cardsApi } from '@/api/cards'
import { categoriesApi } from '@/api/categories'
import { tagsApi } from '@/api/tags'
import type { Card, Category, Tag } from '@/types'

const route = useRoute()
const router = useRouter()

const card = ref<Card | null>(null)
const categories = ref<Category[]>([])
const tags = ref<Tag[]>([])
const loading = ref(true)
const editing = ref(false)

const editTitle = ref('')
const editContent = ref('')
const editCategoryId = ref<number | null>(null)
const editTagIds = ref<number[]>([])

async function loadCard() {
  const id = Number(route.params.id)
  try {
    const { data } = await cardsApi.getCard(id)
    card.value = data
    editTitle.value = data.title || ''
    editContent.value = data.content || ''
    editCategoryId.value = data.category_id
    editTagIds.value = data.tags?.map(t => t.id) || []
  } catch (e) {
    console.error('Failed to load card:', e)
    router.push('/')
  } finally {
    loading.value = false
  }
}

async function loadFilters() {
  const [catRes, tagRes] = await Promise.all([
    categoriesApi.getCategories(),
    tagsApi.getTags(),
  ])
  categories.value = catRes.data
  tags.value = tagRes.data
}

async function saveEdit() {
  if (!card.value) return
  try {
    const { data } = await cardsApi.updateCard(card.value.id, {
      title: editTitle.value,
      content: editContent.value,
      category_id: editCategoryId.value ?? undefined,
      tag_ids: editTagIds.value,
    })
    card.value = data
    editing.value = false
  } catch (e) {
    console.error('Failed to update card:', e)
  }
}

async function toggleFavorite() {
  if (!card.value) return
  const { data } = await cardsApi.toggleFavorite(card.value.id)
  card.value = data
}

async function toggleArchive() {
  if (!card.value) return
  const { data } = await cardsApi.toggleArchive(card.value.id)
  card.value = data
}

async function deleteCard() {
  if (!card.value) return
  if (!confirm('Are you sure you want to delete this card?')) return
  await cardsApi.deleteCard(card.value.id)
  router.push('/')
}

onMounted(() => {
  loadCard()
  loadFilters()
})
</script>

<template>
  <AppLayout>
    <div v-if="loading" class="flex items-center justify-center min-h-screen">
      <div class="text-gray-500">Loading...</div>
    </div>
    
    <div v-else-if="card" class="max-w-3xl mx-auto px-4 py-6">
      <div class="flex items-center justify-between mb-6">
        <button @click="router.push('/')" class="text-gray-500 hover:text-gray-700">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
          </svg>
        </button>
        
        <div class="flex items-center gap-2">
          <button
            @click="toggleFavorite"
            class="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700"
          >
            <svg
              :class="['w-5 h-5', card.is_favorite ? 'text-yellow-500 fill-current' : 'text-gray-400']"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z" />
            </svg>
          </button>
          
          <button
            @click="toggleArchive"
            class="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700"
          >
            <svg
              :class="['w-5 h-5', card.is_archived ? 'text-orange-500' : 'text-gray-400']"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 8h14M5 8a2 2 0 110-4h14a2 2 0 110 4M5 8v10a2 2 0 002 2h10a2 2 0 002-2V8m-9 4h4" />
            </svg>
          </button>
          
          <button
            @click="editing = !editing"
            class="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700"
          >
            <svg class="w-5 h-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
            </svg>
          </button>
          
          <button
            @click="deleteCard"
            class="p-2 rounded-lg hover:bg-red-50 dark:hover:bg-red-900/20"
          >
            <svg class="w-5 h-5 text-red-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
            </svg>
          </button>
        </div>
      </div>
      
      <div v-if="editing" class="space-y-4">
        <input
          v-model="editTitle"
          placeholder="Title"
          class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white text-xl font-medium focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        
        <textarea
          v-model="editContent"
          placeholder="Content"
          rows="10"
          class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
        />
        
        <div>
          <label class="text-sm text-gray-500 mb-2 block">Category</label>
          <select
            v-model="editCategoryId"
            class="w-full px-3 py-2 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white"
          >
            <option :value="null">None</option>
            <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
          </select>
        </div>
        
        <div>
          <label class="text-sm text-gray-500 mb-2 block">Tags</label>
          <div class="flex flex-wrap gap-2">
            <button
              v-for="tag in tags"
              :key="tag.id"
              @click="
                editTagIds.includes(tag.id)
                  ? (editTagIds = editTagIds.filter(id => id !== tag.id))
                  : editTagIds.push(tag.id)
              "
              :class="[
                'px-3 py-1 rounded-full text-sm border',
                editTagIds.includes(tag.id)
                  ? 'bg-blue-500 text-white border-blue-500'
                  : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 border-gray-200 dark:border-gray-600'
              ]"
            >
              {{ tag.name }}
            </button>
          </div>
        </div>
        
        <div class="flex gap-2">
          <button
            @click="saveEdit"
            class="px-4 py-2 bg-blue-500 text-white rounded-xl font-medium hover:bg-blue-600"
          >
            Save
          </button>
          <button
            @click="editing = false"
            class="px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-xl font-medium hover:bg-gray-50 dark:hover:bg-gray-800"
          >
            Cancel
          </button>
        </div>
      </div>
      
      <div v-else>
        <h1 v-if="card.title" class="text-2xl font-bold text-gray-900 dark:text-white mb-4">
          {{ card.title }}
        </h1>
        
        <div v-if="card.attachments?.length" class="mb-6">
          <img
            v-for="att in card.attachments"
            :key="att.id"
            :src="att.file_url"
            :alt="att.original_filename || ''"
            class="w-full rounded-xl mb-2"
          />
        </div>
        
        <div v-if="card.link_preview" class="mb-6 p-4 bg-gray-50 dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700">
          <div class="flex items-center gap-2 text-sm text-gray-500 mb-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1" />
            </svg>
            <a :href="card.link_preview.url" target="_blank" class="hover:underline">{{ card.link_preview.url }}</a>
          </div>
          <h3 v-if="card.link_preview.title" class="font-medium text-gray-900 dark:text-white">
            {{ card.link_preview.title }}
          </h3>
          <p v-if="card.link_preview.description" class="text-sm text-gray-600 dark:text-gray-400 mt-1">
            {{ card.link_preview.description }}
          </p>
        </div>
        
        <div class="prose dark:prose-invert max-w-none">
          <p class="text-gray-700 dark:text-gray-300 whitespace-pre-wrap">{{ card.content }}</p>
        </div>
        
        <div class="flex items-center gap-2 mt-6">
          <span v-if="card.category" class="px-3 py-1 text-sm bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-400 rounded-full">
            {{ card.category.name }}
          </span>
          <span v-for="tag in card.tags" :key="tag.id" class="px-3 py-1 text-sm bg-blue-50 dark:bg-blue-900/30 text-blue-600 dark:text-blue-400 rounded-full">
            {{ tag.name }}
          </span>
        </div>
      </div>
    </div>
  </AppLayout>
</template>
