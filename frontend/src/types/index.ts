export interface User {
  id: number
  email: string
  nickname: string | null
  avatar_url: string | null
  created_at: string
}

export interface Token {
  access_token: string
  token_type: string
  user: User
}

export interface Card {
  id: number
  user_id: number
  type: 'idea' | 'link' | 'image' | 'video' | 'mixed'
  title: string | null
  content: string | null
  summary: string | null
  category_id: number | null
  is_favorite: boolean
  is_archived: boolean
  source_url: string | null
  source_platform: string | null
  cover_image_url: string | null
  extra_data: Record<string, unknown> | null
  created_at: string
  updated_at: string
  category: Category | null
  tags: Tag[]
  attachments: Attachment[]
  link_preview: LinkPreview | null
}

export interface CardListResponse {
  items: Card[]
  total: number
  page: number
  page_size: number
  pages: number
}

export interface Category {
  id: number
  user_id: number
  name: string
  description: string | null
  sort_order: number
  created_at: string
  updated_at: string
}

export interface Tag {
  id: number
  user_id: number
  name: string
  created_at: string
}

export interface Attachment {
  id: number
  card_id: number
  file_type: string
  file_url: string
  thumbnail_url: string | null
  original_filename: string | null
  file_size: number | null
  width: number | null
  height: number | null
  created_at: string
}

export interface LinkPreview {
  id: number
  card_id: number
  url: string
  title: string | null
  description: string | null
  image_url: string | null
  site_name: string | null
  favicon_url: string | null
  platform: string | null
  created_at: string
}
