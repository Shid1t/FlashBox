<script setup lang="ts">
import { useRouter } from 'vue-router'
import type { Card } from '@/types'
import { cardsApi } from '@/api/cards'

const props = defineProps<{
  card: Card
}>()

const emit = defineEmits<{
  refresh: []
}>()

const router = useRouter()

function formatDate(dateStr: string): string {
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
  })
}

async function toggleFavorite() {
  await cardsApi.toggleFavorite(props.card.id)
  emit('refresh')
}
</script>

<template>
  <div
    class="bg-white dark:bg-gray-800 rounded-2xl shadow-sm border border-gray-200 dark:border-gray-700 overflow-hidden hover:shadow-md transition-shadow cursor-pointer"
    @click="router.push(`/cards/${card.id}`)"
  >
    <div v-if="card.attachments?.length" class="aspect-video bg-gray-100 dark:bg-gray-700">
      <img
        :src="card.attachments[0].file_url"
        :alt="card.attachments[0].original_filename || ''"
        class="w-full h-full object-cover"
      />
    </div>
    
    <div v-else-if="card.link_preview?.image_url" class="aspect-video bg-gray-100 dark:bg-gray-700">
      <img
        :src="card.link_preview.image_url"
        :alt="card.link_preview.title || ''"
        class="w-full h-full object-cover"
      />
    </div>
    
    <div class="p-4">
      <div class="flex items-start justify-between gap-2">
        <div class="flex-1 min-w-0">
          <h3 v-if="card.title" class="font-medium text-gray-900 dark:text-white truncate">
            {{ card.title }}
          </h3>
          <p class="text-gray-600 dark:text-gray-400 text-sm mt-1 line-clamp-3">
            {{ card.content }}
          </p>
        </div>
        
        <button
          @click.stop="toggleFavorite"
          class="shrink-0 p-1 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700"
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
      </div>
      
      <div v-if="card.link_preview" class="mt-3 p-2 bg-gray-50 dark:bg-gray-900 rounded-lg">
        <div class="flex items-center gap-2 text-xs text-gray-500">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1" />
          </svg>
          <span>{{ card.link_preview.site_name || card.link_preview.url }}</span>
        </div>
      </div>
      
      <div class="flex items-center gap-2 mt-3">
        <span v-if="card.category" class="px-2 py-1 text-xs bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-400 rounded-full">
          {{ card.category.name }}
        </span>
        <span v-for="tag in card.tags?.slice(0, 2)" :key="tag.id" class="px-2 py-1 text-xs bg-blue-50 dark:bg-blue-900/30 text-blue-600 dark:text-blue-400 rounded-full">
          {{ tag.name }}
        </span>
      </div>
      
      <div class="flex items-center justify-between mt-3 text-xs text-gray-400">
        <span>{{ formatDate(card.created_at) }}</span>
        <span v-if="card.is_archived" class="text-orange-500">Archived</span>
      </div>
    </div>
  </div>
</template>
