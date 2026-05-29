<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import AppLayout from '@/layouts/AppLayout.vue'
import { useAuthStore } from '@/stores/auth'
import { cardsApi } from '@/api/cards'
import { categoriesApi } from '@/api/categories'
import { tagsApi } from '@/api/tags'

const router = useRouter()
const authStore = useAuthStore()

const stats = ref({
  total_cards: 0,
  total_categories: 0,
  total_tags: 0,
})

async function loadStats() {
  try {
    const [cardsRes, catsRes, tagsRes] = await Promise.all([
      cardsApi.getCards({ page_size: 1 }),
      categoriesApi.getCategories(),
      tagsApi.getTags(),
    ])
    stats.value = {
      total_cards: cardsRes.data.total,
      total_categories: catsRes.data.length,
      total_tags: tagsRes.data.length,
    }
  } catch (e) {
    console.error('Failed to load stats:', e)
  }
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}

onMounted(loadStats)
</script>

<template>
  <AppLayout>
    <div class="max-w-3xl mx-auto px-4 py-6">
      <h1 class="text-2xl font-bold text-gray-900 dark:text-white mb-6">Settings</h1>
      
      <div class="space-y-6">
        <div class="p-6 bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700">
          <h2 class="text-lg font-medium text-gray-900 dark:text-white mb-4">Profile</h2>
          <div class="space-y-3">
            <div>
              <label class="text-sm text-gray-500">Email</label>
              <p class="text-gray-900 dark:text-white">{{ authStore.user?.email }}</p>
            </div>
            <div>
              <label class="text-sm text-gray-500">Nickname</label>
              <p class="text-gray-900 dark:text-white">{{ authStore.user?.nickname || 'Not set' }}</p>
            </div>
          </div>
        </div>
        
        <div class="p-6 bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700">
          <h2 class="text-lg font-medium text-gray-900 dark:text-white mb-4">Statistics</h2>
          <div class="grid grid-cols-3 gap-4">
            <div class="text-center">
              <div class="text-3xl font-bold text-blue-500">{{ stats.total_cards }}</div>
              <div class="text-sm text-gray-500">Cards</div>
            </div>
            <div class="text-center">
              <div class="text-3xl font-bold text-green-500">{{ stats.total_categories }}</div>
              <div class="text-sm text-gray-500">Categories</div>
            </div>
            <div class="text-center">
              <div class="text-3xl font-bold text-purple-500">{{ stats.total_tags }}</div>
              <div class="text-sm text-gray-500">Tags</div>
            </div>
          </div>
        </div>
        
        <button
          @click="handleLogout"
          class="w-full py-3 bg-red-500 text-white rounded-xl font-medium hover:bg-red-600"
        >
          Logout
        </button>
      </div>
    </div>
  </AppLayout>
</template>
