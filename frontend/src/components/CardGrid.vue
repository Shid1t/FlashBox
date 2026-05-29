<script setup lang="ts">
import type { Card } from '@/types'
import IdeaCard from './IdeaCard.vue'

defineProps<{
  cards: Card[]
}>()

const emit = defineEmits<{
  refresh: []
}>()
</script>

<template>
  <div class="columns-1 sm:columns-2 lg:columns-3 gap-4 space-y-4">
    <div v-for="card in cards" :key="card.id" class="break-inside-avoid">
      <IdeaCard :card="card" @refresh="emit('refresh')" />
    </div>
  </div>
  
  <div v-if="cards.length === 0" class="text-center py-12">
    <svg class="w-16 h-16 mx-auto text-gray-300 dark:text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
    </svg>
    <p class="mt-4 text-gray-500 dark:text-gray-400">No cards yet. Start capturing your ideas!</p>
  </div>
</template>
