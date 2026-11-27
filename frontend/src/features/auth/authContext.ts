import { createContext } from 'react'
import type { SessionUser } from './api'

export type AuthContextValue = {
  user: SessionUser | null
  isLoading: boolean
  // La sesión venció mientras se usaba el sistema (el login muestra un aviso).
  sessionExpired: boolean
  login: (email: string, password: string) => Promise<void>
  logout: () => Promise<void>
  // Solo administrador (RN-24).
  setTechnicianMode: (enabled: boolean) => Promise<void>
}

export const AuthContext = createContext<AuthContextValue | null>(null)
