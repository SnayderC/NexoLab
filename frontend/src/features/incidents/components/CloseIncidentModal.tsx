import Button from '../../../components/ui/Button'
import Modal from '../../../components/ui/Modal'
import Skeleton from '../../../components/ui/Skeleton'
import { useToast } from '../../../components/ui/toast/useToast'
import { useCurrentUser } from '../../auth/useCurrentUser'
import { IncidentRequestError, type CloseIncidentInput } from '../api'
import { useCloseIncident, useIncident } from '../useIncidents'
import CloseIncidentForm, { CLOSE_INCIDENT_FORM_ID } from './CloseIncidentForm'
import IncidentSummary from './IncidentSummary'
import VoidIncidentButton from './VoidIncidentButton'

type CloseIncidentModalProps = {
  incidentNumber: string | null
  onClose: () => void
}

function CloseIncidentModal({ incidentNumber, onClose }: CloseIncidentModalProps) {
  const { user, canCloseIncident } = useCurrentUser()
  const { showToast } = useToast()
  const { data: incident } = useIncident(incidentNumber)
  const closeIncident = useCloseIncident()
  // Solo se cierran incidencias abiertas (RN-21: una cerrada ya no se modifica).
  const isOpen = incident?.status === 'OPEN'
  // RN-27: y solo quien la registró (o el administrador en modo técnico).
  const isOwn = incident ? canCloseIncident(incident.reported_by_id) : false
  const canClose = isOpen && isOwn

  function handleSubmit(input: CloseIncidentInput) {
    if (!incidentNumber) return
    closeIncident.mutate(
      { incidentNumber, input },
      {
        // El backend recalcula el riesgo al cerrar (INCIDENT_CLOSED) y, con RN-19, retira el equipo.
        onSuccess: ({ retired_device_code }) => {
          onClose()
          showToast({
            message: retired_device_code
              ? `Incidencia cerrada. El equipo ${retired_device_code} pasó a Retirado`
              : 'Incidencia cerrada y riesgo de los equipos actualizado',
          })
        },
        onError: (error) =>
          showToast({
            message: error instanceof IncidentRequestError ? error.message : 'No se pudo cerrar la incidencia',
            tone: 'error',
          }),
      },
    )
  }

  return (
    <Modal
      open={incidentNumber !== null}
      onClose={onClose}
      title="Cerrar incidencia"
      footer={
        <>
          {incidentNumber && <VoidIncidentButton incidentNumber={incidentNumber} onVoided={onClose} />}
          <Button onClick={onClose}>Cancelar</Button>
          <Button
            type="submit"
            form={CLOSE_INCIDENT_FORM_ID}
            variant="primary"
            disabled={!canClose}
            isLoading={closeIncident.isPending}
          >
            Cerrar incidencia
          </Button>
        </>
      }
    >
      {!incident ? (
        <div className="flex flex-col gap-4" aria-hidden>
          <Skeleton className="h-36 w-full rounded-lg" />
          <Skeleton className="h-24 w-full" />
          <Skeleton className="h-10 w-full" />
        </div>
      ) : (
        <>
          <IncidentSummary incident={incident} />
          {canClose ? (
            // `key` reinicia el formulario al abrir otra incidencia.
            <CloseIncidentForm
              key={incident.incident_number}
              incident={incident}
              closedByName={`${user.first_name} ${user.last_name}`}
              onSubmit={handleSubmit}
            />
          ) : (
            <p className="text-text-muted">
              {isOpen
                ? `Solo ${incident.reported_by_name}, que registró esta incidencia, puede cerrarla.`
                : 'Esta incidencia ya está cerrada.'}
            </p>
          )}
        </>
      )}
    </Modal>
  )
}

export default CloseIncidentModal
