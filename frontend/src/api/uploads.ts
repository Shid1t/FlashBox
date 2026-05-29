import api from './index'
import type { Attachment } from '@/types'

export const uploadsApi = {
  uploadFile(cardId: number, file: File) {
    const formData = new FormData()
    formData.append('file', file)
    return api.post<Attachment>('/uploads', formData, {
      params: { card_id: cardId },
      headers: { 'Content-Type': 'multipart/form-data' },
    })
  },
  deleteFile(id: number) {
    return api.delete(`/uploads/${id}`)
  },
}
