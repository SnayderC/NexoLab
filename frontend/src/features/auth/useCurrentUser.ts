import { useAuth } from './useAuth'

// RN-24: en modo administrador gestiona y consulta; en modo técnico registra y cierra incidencias.
export function useCurrentUser() {
  const { user } = useAuth()
  if (!user) throw new Error('useCurrentUser debe usarse dentro de una ruta protegida')

  const isAdmin = user.role.code === 'ADMIN'
  const isTechnicianMode = isAdmin && user.technician_mode
  const canOperateIncidents = !isAdmin || isTechnicianMode

  return {
    user,
    isAdmin,
    isTechnicianMode,
    // Funciones de administración: laboratorios, equipos, catálogo, usuarios, anular y recalcular.
    canAdminister: isAdmin && !isTechnicianMode,
    // Registrar y cerrar incidencias: el técnico o el administrador en modo técnico.
    canOperateIncidents,
    // RN-27: el técnico cierra solo lo que él registró; el administrador en modo técnico, cualquiera.
    canCloseIncident: (reportedById: number) => canOperateIncidents && (isAdmin || reportedById === user.id),
  }
}
