<script setup lang="ts">
import { ref, onMounted } from 'vue'
import AppLayout from '@/layouts/AppLayout.vue'
import { categoriesApi } from '@/api/categories'
import type { Category } from '@/types'

const categories = ref<Category[]>([])
const loading = ref(true)
const showForm = ref(false)
const editingId = ref<number | null>(null)

const formName = ref('')
const formDescription = ref('')

async function loadCategories() {
  try {
    const { data } = await categoriesApi.getCategories()
    categories.value = data
  } catch (e) {
    console.error('Failed to load categories:', e)
  } finally {
    loading.value = false
  }
}

function startCreate() {
  editingId.value = null
  formName.value = ''
  formDescription.value = ''
  showForm.value = true
}

function startEdit(category: Category) {
  editingId.value = category.id
  formName.value = category.name
  formDescription.value = category.description || ''
  showForm.value = true
}

async function handleSubmit() {
  try {
    if (editingId.value) {
      await categoriesApi.updateCategory(editingId.value, {
        name: formName.value,
        description: formDescription.value,
      })
    } else {
      await categoriesApi.createCategory({
        name: formName.value,
        description: formDescription.value,
      })
    }
    showForm.value = false
    loadCategories()
  } catch (e) {
    console.error('Failed to save category:', e)
  }
}

async function deleteCategory(id: number) {
  if (!confirm('Are you sure?')) return
  try {
    await categoriesApi.deleteCategory(id)
    loadCategories()
  } catch (e) {
    console.error('Failed to delete category:', e)
  }
}

onMounted(loadCategories)
</script>

<template>
  <AppLayout>
    <div class="max-w-3xl mx-auto px-4 py-6">
      <div class="flex items-center justify-between mb-6">
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Categories</h1>
        <button
          @click="startCreate"
          class="px-4 py-2 bg-blue-500 text-white rounded-xl font-medium hover:bg-blue-600"
        >
          + New Category
        </button>
      </div>
      
      <div v-if="showForm" class="mb-6 p-4 bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700">
        <input
          v-model="formName"
          placeholder="Category name"
          class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500 mb-3"
        />
        <input
          v-model="formDescription"
          placeholder="Description (optional)"
          class="w-full px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500 mb-3"
        />
        <div class="flex gap-2">
          <button
            @click="handleSubmit"
            class="px-4 py-2 bg-blue-500 text-white rounded-xl font-medium hover:bg-blue-600"
          >
            {{ editingId ? 'Update' : 'Create' }}
          </button>
          <button
            @click="showForm = false"
            class="px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-xl font-medium hover:bg-gray-50 dark:hover:bg-gray-800"
          >
            Cancel
          </button>
        </div>
      </div>
      
      <div v-if="loading" class="text-center py-12 text-gray-500">Loading...</div>
      
      <div v-else-if="categories.length === 0" class="text-center py-12">
        <p class="text-gray-500">No categories yet.</p>
      </div>
      
      <div v-else class="space-y-3">
        <div
          v-for="category in categories"
          :key="category.id"
          class="flex items-center justify-between p-4 bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700"
        >
          <div>
            <h3 class="font-medium text-gray-900 dark:text-white">{{ category.name }}</h3>
            <p v-if="category.description" class="text-sm text-gray-500">{{ category.description }}</p>
          </div>
          <div class="flex items-center gap-2">
            <button
              @click="startEdit(category)"
              class="p-2 text-gray-500 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
            </button>
            <button
              @click="deleteCategory(category.id)"
              class="p-2 text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20 rounded-lg"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </AppLayout>
</template>
