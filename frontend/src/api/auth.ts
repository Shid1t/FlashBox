import api from './index'
import type { Token, User } from '@/types'

export const authApi = {
  register(data: { email: string; password: string; nickname?: string }) {
    return api.post<Token>('/auth/register', data)
  },
  login(data: { email: string; password: string }) {
    return api.post<Token>('/auth/login', data)
  },
  getMe() {
    return api.get<User>('/auth/me')
  },
}
