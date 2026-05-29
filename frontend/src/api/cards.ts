import api from './index'
import type { Card, CardListResponse } from '@/types'

export interface CardQueryParams {
  keyword?: string
  category_id?: number
  tag_id?: number
  type?: string
  is_favorite?: boolean
  is_archived?: boolean
  page?: number
  page_size?: number
}

export const cardsApi = {
  getCards(params: CardQueryParams = {}) {
    return api.get<CardListResponse>('/cards', { params })
  },
  getCard(id: number) {
    return api.get<Card>(`/cards/${id}`)
  },
  createCard(data: { type?: string; title?: string; content?: string; category_id?: number; tag_ids?: number[]; source_url?: string }) {
    return api.post<Card>('/cards', data)
  },
  updateCard(id: number, data: { title?: string; content?: string; category_id?: number; tag_ids?: number[]; is_favorite?: boolean; is_archived?: boolean }) {
    return api.put<Card>(`/cards/${id}`, data)
  },
  deleteCard(id: number) {
    return api.delete(`/cards/${id}`)
  },
  toggleFavorite(id: number) {
    return api.post<Card>(`/cards/${id}/favorite`)
  },
  toggleArchive(id: number) {
    return api.post<Card>(`/cards/${id}/archive`)
  },
}
