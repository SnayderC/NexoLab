import Badge from '../../../components/ui/Badge'
import type { IncidentStatusCode } from '../../../types/catalog'

function IncidentStatusBadge({ status }: { status: IncidentStatusCode }) {
  return status === 'OPEN' ? <Badge tone="info">Abierta</Badge> : <Badge tone="success">Cerrada</Badge>
}

export default IncidentStatusBadge
