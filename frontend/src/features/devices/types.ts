import type { RiskLevelCode } from '../../types/catalog'
import type { ClassificationMethod } from '../../types/risk'

export type DeviceRiskItem = {
  device_code: string
  laboratory_code: string
  device_type_name: string
  risk_level: RiskLevelCode
  classification_method: ClassificationMethod
  incident_count: number
  days_since_last_failure: number | null
  avg_failure_interval_days: number | null
}
