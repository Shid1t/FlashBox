<script setup lang="ts">
import { ref, onMounted } from 'vue'
import AppLayout from '@/layouts/AppLayout.vue'
import QuickCapture from '@/components/QuickCapture.vue'
import SearchBar from '@/components/SearchBar.vue'
import CardGrid from '@/components/CardGrid.vue'
import { cardsApi } from '@/api/cards'
import { categoriesApi } from '@/api/categories'
import { tagsApi } from '@/api/tags'
import type { Card, Category, Tag } from '@/types'

const cards = ref<Card[]>([])
const categories = ref<Category[]>([])
const tags = ref<Tag[]>([])
const loading = ref(false)
const page = ref(1)
const totalPages = ref(1)

const searchKeyword = ref('')
const filterCategoryId = ref<number | null>(null)
const filterTagId = ref<number | null>(null)
const filterFavorite = ref<boolean | null>(null)
const filterArchived = ref<boolean | null>(null)

async function loadCards() {
  loading.value = true
  try {
    const params: Record<string, unknown> = { page: page.value, page_size: 20 }
    if (searchKeyword.value) params.keyword = searchKeyword.value
    if (filterCategoryId.value) params.category_id = filterCategoryId.value
    if (filterTagId.value) params.tag_id = filterTagId.value
    if (filterFavorite.value !== null) params.is_favorite = filterFavorite.value
    if (filterArchived.value !== null) params.is_archived = filterArchived.value
    
    const { data } = await cardsApi.getCards(params)
    cards.value = data.items
    totalPages.value = data.pages
  } catch (e) {
    console.error('Failed to load cards:', e)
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

function handleSearch(value: string) {
  searchKeyword.value = value
  page.value = 1
  loadCards()
}

function handleCardCreated() {
  page.value = 1
  loadCards()
}

onMounted(() => {
  loadCards()
  loadFilters()
})
</script>

<template>
  <AppLayout>
    <div class="max-w-6xl mx-auto px-4 py-6">
      <QuickCapture :categories="categories" :tags="tags" @created="handleCardCreated" />
      
      <div class="mt-6 flex flex-col sm:flex-row gap-4">
        <div class="flex-1">
          <SearchBar :model-value="searchKeyword" @update:model-value="handleSearch" />
        </div>
        
        <div class="flex gap-2">
          <select
            v-model="filterCategoryId"
            @change="page = 1; loadCards()"
            class="px-3 py-2 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white text-sm"
          >
            <option :value="null">All Categories</option>
            <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
          </select>
          
          <select
            v-model="filterTagId"
            @change="page = 1; loadCards()"
            class="px-3 py-2 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white text-sm"
          >
            <option :value="null">All Tags</option>
            <option v-for="tag in tags" :key="tag.id" :value="tag.id">{{ tag.name }}</option>
          </select>
          
          <button
            @click="filterFavorite = filterFavorite === true ? null : true; page = 1; loadCards()"
            :class="[
              'px-3 py-2 rounded-xl border text-sm',
              filterFavorite === true
                ? 'bg-yellow-500 text-white border-yellow-500'
                : 'border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300'
            ]"
          >
            Favorites
          </button>
          
          <button
            @click="filterArchived = filterArchived === true ? null : true; page = 1; loadCards()"
            :class="[
              'px-3 py-2 rounded-xl border text-sm',
              filterArchived === true
                ? 'bg-orange-500 text-white border-orange-500'
                : 'border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300'
            ]"
          >
            Archived
          </button>
        </div>
      </div>
      
      <div class="mt-6">
        <CardGrid :cards="cards" @refresh="loadCards" />
      </div>
      
      <div v-if="totalPages > 1" class="mt-6 flex justify-center gap-2">
        <button
          @click="page > 1 && (page--, loadCards())"
          :disabled="page === 1"
          class="px-4 py-2 rounded-xl border border-gray-200 dark:border-gray-700 disabled:opacity-50"
        >
          Previous
        </button>
        <span class="px-4 py-2 text-gray-600 dark:text-gray-400">
          {{ page }} / {{ totalPages }}
        </span>
        <button
          @click="page < totalPages && (page++, loadCards())"
          :disabled="page === totalPages"
          class="px-4 py-2 rounded-xl border border-gray-200 dark:border-gray-700 disabled:opacity-50"
        >
          Next
        </button>
      </div>
    </div>
  </AppLayout>
</template>
