<script setup lang="ts">
import { ref } from 'vue'
import Sidebar from '@/components/Sidebar.vue'
import MobileNav from '@/components/MobileNav.vue'

const sidebarOpen = ref(false)
</script>

<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-900">
    <Sidebar :open="sidebarOpen" @close="sidebarOpen = false" />
    
    <div class="lg:ml-64 min-h-screen">
      <div class="lg:hidden fixed top-0 left-0 right-0 z-30 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 px-4 py-3 flex items-center justify-between">
        <button @click="sidebarOpen = true" class="p-2 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
          </svg>
        </button>
        <h1 class="text-lg font-bold">FlashBox</h1>
        <div class="w-10"></div>
      </div>
      
      <main class="pt-16 lg:pt-0 pb-20 lg:pb-0">
        <slot />
      </main>
    </div>
    
    <MobileNav />
  </div>
</template>
