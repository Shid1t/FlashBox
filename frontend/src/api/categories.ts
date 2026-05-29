import api from './index'
import type { Category } from '@/types'

export const categoriesApi = {
  getCategories() {
    return api.get<Category[]>('/categories')
  },
  createCategory(data: { name: string; description?: string; sort_order?: number }) {
    return api.post<Category>('/categories', data)
  },
  updateCategory(id: number, data: { name?: string; description?: string; sort_order?: number }) {
    return api.put<Category>(`/categories/${id}`, data)
  },
  deleteCategory(id: number) {
    return api.delete(`/categories/${id}`)
  },
}
