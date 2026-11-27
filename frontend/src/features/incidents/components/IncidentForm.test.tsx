import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import IncidentForm from './IncidentForm'

const CONTROL = { is_active: true, created_at: '2026-11-01T10:00:00-05:00', updated_at: '2026-11-01T10:00:00-05:00' }

// Laboratorios, componentes y equipos vienen de la API; aquí se simulan para no depender del backend.
vi.mock('../../catalog/useCatalog', () => ({
  useCatalogs: () => ({
    data: {
      components: [
        { ...CONTROL, id: 1, code: 'PC', name: 'PC' },
        { ...CONTROL, id: 2, code: 'MONITOR', name: 'Monitor' },
        { ...CONTROL, id: 8, code: 'OTHER', name: 'Otro' },
      ],
    },
  }),
}))
vi.mock('../../devices/useDeviceOptions', () => ({
  useDeviceOptions: () => ({ isPending: false, options: { laboratories: [{ id: 1, code: 'H101' }] } }),
}))
const device = { id: 5, code: 'H101-PC-05', laboratory_id: 1, label: 'H101-PC-05' }
vi.mock('../useDeviceInfo', () => ({ useEligibleDevices: () => ({ data: [device] }) }))

// El equipo llega ya elegido, como al venir desde su historial.
function renderForm(onSubmit = vi.fn()) {
  render(
    <IncidentForm
      initialDevice={device}
      reportedByName="Carlos Mendoza"
      isSubmitting={false}
      onDeviceChange={vi.fn()}
      onSubmit={onSubmit}
      onCancel={vi.fn()}
    />,
  )
  return userEvent.setup()
}

describe('Registrar incidencia: componente "Otro" (D-62)', () => {
  it('pide escribir qué componente es solo cuando se elige "Otro"', async () => {
    const user = renderForm()
    expect(screen.queryByLabelText('¿Qué componente?')).not.toBeInTheDocument()

    await user.click(screen.getByRole('radio', { name: 'Otro' }))
    expect(screen.getByLabelText('¿Qué componente?')).toBeInTheDocument()

    await user.click(screen.getByRole('radio', { name: 'Alta' }))
    await user.type(screen.getByLabelText('Descripción'), 'No enciende, la luz parpadea en rojo.')
    await user.click(screen.getByRole('button', { name: 'Registrar incidencia' }))
    expect(await screen.findByText('Escribe qué componente está afectado')).toBeInTheDocument()

    // Al elegir un componente del catálogo, el campo desaparece.
    await user.click(screen.getByRole('radio', { name: 'Monitor' }))
    expect(screen.queryByLabelText('¿Qué componente?')).not.toBeInTheDocument()
  })

  it('envía lo escrito junto con el componente "Otro"', async () => {
    const onSubmit = vi.fn()
    const user = renderForm(onSubmit)
    await user.click(screen.getByRole('radio', { name: 'Otro' }))
    await user.type(screen.getByLabelText('¿Qué componente?'), ' Proyector ')
    await user.click(screen.getByRole('radio', { name: 'Alta' }))
    await user.type(screen.getByLabelText('Descripción'), 'No enciende, la luz parpadea en rojo.')
    await user.click(screen.getByRole('button', { name: 'Registrar incidencia' }))

    expect(onSubmit).toHaveBeenCalledWith(
      expect.objectContaining({ device_id: 5, component_id: 8, component_other: 'Proyector' }),
    )
  })
})
