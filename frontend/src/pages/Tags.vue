<script setup lang="ts">
import { ref, onMounted } from 'vue'
import AppLayout from '@/layouts/AppLayout.vue'
import { tagsApi } from '@/api/tags'
import type { Tag } from '@/types'

const tags = ref<Tag[]>([])
const loading = ref(true)
const newTagName = ref('')

async function loadTags() {
  try {
    const { data } = await tagsApi.getTags()
    tags.value = data
  } catch (e) {
    console.error('Failed to load tags:', e)
  } finally {
    loading.value = false
  }
}

async function createTag() {
  if (!newTagName.value.trim()) return
  try {
    await tagsApi.createTag({ name: newTagName.value.trim() })
    newTagName.value = ''
    loadTags()
  } catch (e) {
    console.error('Failed to create tag:', e)
  }
}

async function deleteTag(id: number) {
  if (!confirm('Are you sure?')) return
  try {
    await tagsApi.deleteTag(id)
    loadTags()
  } catch (e) {
    console.error('Failed to delete tag:', e)
  }
}

onMounted(loadTags)
</script>

<template>
  <AppLayout>
    <div class="max-w-3xl mx-auto px-4 py-6">
      <h1 class="text-2xl font-bold text-gray-900 dark:text-white mb-6">Tags</h1>
      
      <div class="mb-6 flex gap-2">
        <input
          v-model="newTagName"
          @keyup.enter="createTag"
          placeholder="New tag name"
          class="flex-1 px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <button
          @click="createTag"
          :disabled="!newTagName.trim()"
          class="px-4 py-2 bg-blue-500 text-white rounded-xl font-medium hover:bg-blue-600 disabled:opacity-50"
        >
          Add
        </button>
      </div>
      
      <div v-if="loading" class="text-center py-12 text-gray-500">Loading...</div>
      
      <div v-else-if="tags.length === 0" class="text-center py-12">
        <p class="text-gray-500">No tags yet.</p>
      </div>
      
      <div v-else class="flex flex-wrap gap-2">
        <div
          v-for="tag in tags"
          :key="tag.id"
          class="flex items-center gap-2 px-4 py-2 bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700"
        >
          <span class="text-gray-900 dark:text-white">{{ tag.name }}</span>
          <button
            @click="deleteTag(tag.id)"
            class="p-1 text-gray-400 hover:text-red-500 rounded"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  </AppLayout>
</template>
