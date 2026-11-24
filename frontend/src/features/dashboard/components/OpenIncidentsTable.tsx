import { ChevronDown, ChevronUp, ClipboardCheck } from 'lucide-react'
import { useState } from 'react'
import { useNavigate } from 'react-router'
import Button from '../../../components/ui/Button'
import EmptyState from '../../../components/ui/EmptyState'
import PriorityBadge from '../../../components/ui/PriorityBadge'
import Table, { type TableColumn } from '../../../components/ui/Table'
import { formatElapsed } from '../../../lib/formatRelative'
import type { OpenIncidentItem } from '../api'

type OpenIncidentsTableProps = {
  incidents: OpenIncidentItem[]
  // Referencia para "hace 1 h".
  now: string
  // RN-24 y RN-27: "Cerrar" solo en las que el usuario puede cerrar; en las demás, "Ver".
  canClose: (incident: OpenIncidentItem) => boolean
}

// Pedido de la MSc (D-60): la sección se puede minimizar. El navegador recuerda la elección.
const COLLAPSED_STORAGE_KEY = 'nexolab.dashboard.openIncidentsCollapsed'
const CONTENT_ID = 'open-incidents-content'

function readCollapsed(): boolean {
  try {
    return localStorage.getItem(COLLAPSED_STORAGE_KEY) === 'true'
  } catch {
    return false
  }
}

function saveCollapsed(collapsed: boolean) {
  try {
    localStorage.setItem(COLLAPSED_STORAGE_KEY, String(collapsed))
  } catch {
    // Sin almacenamiento (ventana privada): la elección dura hasta recargar.
  }
}

function OpenIncidentsTable({ incidents, now, canClose }: OpenIncidentsTableProps) {
  const navigate = useNavigate()
  const [collapsed, setCollapsed] = useState(readCollapsed)

  function toggleCollapsed() {
    const next = !collapsed
    setCollapsed(next)
    saveCollapsed(next)
  }

  const columns: TableColumn<OpenIncidentItem>[] = [
    { key: 'number', header: 'N.º', className: 'w-45 whitespace-nowrap', render: (incident) => incident.incident_number },
    { key: 'device', header: 'Equipo', className: 'w-45 whitespace-nowrap', render: (incident) => incident.device_code },
    { key: 'component', header: 'Componente', className: 'w-42.5', render: (incident) => incident.component_name },
    {
      key: 'priority',
      header: 'Prioridad',
      className: 'w-35',
      render: (incident) => <PriorityBadge priority={incident.priority} />,
    },
    { key: 'elapsed', header: 'Tiempo transcurrido', render: (incident) => formatElapsed(incident.opened_at, now) },
    {
      key: 'action',
      header: '',
      className: 'w-20',
      // Los modales "Cerrar incidencia" y "Detalle" viven sobre /incidencias (sección 12).
      render: (incident) => (
        <Button
          size="sm"
          className="w-17.5"
          onClick={() => navigate(`/incidencias?${canClose(incident) ? 'cerrar' : 'ver'}=${incident.incident_number}`)}
        >
          {canClose(incident) ? 'Cerrar' : 'Ver'}
        </Button>
      ),
    },
  ]

  return (
    <Table
      // Minimizada, el título dice cuántas hay.
      title={collapsed ? `Incidencias abiertas (${incidents.length})` : 'Incidencias abiertas'}
      caption="Incidencias abiertas"
      collapsed={collapsed}
      contentId={CONTENT_ID}
      titleAction={
        <Button
          size="sm"
          icon={collapsed ? ChevronDown : ChevronUp}
          aria-expanded={!collapsed}
          aria-controls={CONTENT_ID}
          onClick={toggleCollapsed}
        >
          {collapsed ? 'Mostrar' : 'Minimizar'}
        </Button>
      }
      variant="compact"
      columns={columns}
      rows={incidents}
      getRowKey={(incident) => incident.id}
      emptyState={<EmptyState icon={ClipboardCheck} title="No hay incidencias abiertas" />}
    />
  )
}

export default OpenIncidentsTable
