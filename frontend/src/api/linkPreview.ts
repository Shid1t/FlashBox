import api from './index'
import type { LinkPreview } from '@/types'

export const linkPreviewApi = {
  preview(url: string) {
    return api.post<LinkPreview>('/link-preview', { url })
  },
}
