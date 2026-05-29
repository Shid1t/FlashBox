import api from './index'
import type { Tag } from '@/types'

export const tagsApi = {
  getTags() {
    return api.get<Tag[]>('/tags')
  },
  createTag(data: { name: string }) {
    return api.post<Tag>('/tags', data)
  },
  deleteTag(id: number) {
    return api.delete(`/tags/${id}`)
  },
}
