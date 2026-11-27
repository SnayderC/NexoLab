import { ApiError, apiRequest } from '../../lib/apiClient'
import type {
  AffectedComponent,
  DeviceStatus,
  IncidentStatus,
  ResolutionAction,
  RiskLevel,
  Role,
} from '../../types/catalog'



export type Catalogs = {
  roles: Role[]
  device_statuses: DeviceStatus[]
  components: AffectedComponent[]
  incident_statuses: IncidentStatus[]
  resolution_actions: ResolutionAction[]
  risk_levels: RiskLevel[]
}

export function getCatalogs(): Promise<Catalogs> {
  return apiRequest<Catalogs>('/catalogs')
}


export type CatalogType = {
  id: number
  code: string
  name: string
  is_selected: boolean
  active_device_count: number
}

export class DuplicateTypeCodeError extends Error {}

export class NoSelectedTypeError extends Error {}

export async function listCatalogTypes(): Promise<CatalogType[]> {
  const types = await apiRequest<(CatalogType & { is_active: boolean })[]>('/device-types')
  return types
    .filter((type) => type.is_active)
    .map(({ id, code, name, is_selected, active_device_count }) => ({
      id,
      code,
      name,
      is_selected,
      active_device_count,
    }))
    .sort((a, b) => a.name.localeCompare(b.name, 'es'))
}

// RN-07 y RN-08. Devuelve el error del cálculo del riesgo, si lo hubo.
export async function saveCatalogSelection(selectedIds: number[]): Promise<{ risk_error: string | null }> {
  try {
    return await apiRequest('/device-types/selection', { method: 'PUT', body: { selected_ids: selectedIds } })
  } catch (error) {
    if (error instanceof ApiError && error.status === 400) throw new NoSelectedTypeError()
    throw error
  }
}

// RN-09
export async function addCatalogType(input: { code: string; name: string }): Promise<void> {
  try {
    await apiRequest('/device-types', { method: 'POST', body: input })
  } catch (error) {
    if (error instanceof ApiError && error.status === 400 && Array.isArray(error.data.code)) {
      throw new DuplicateTypeCodeError(String(error.data.code[0]))
    }
    throw error
  }
}
