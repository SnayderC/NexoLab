"""Pruebas de incidencias y del catálogo de tipos."""

from datetime import timedelta

from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from apps.core.testing import APITestCase

from apps.infrastructure.models import Device, DeviceStatus, DeviceType, Laboratory
from apps.risk.models import KmeansRun, RiskLevel
from apps.users.models import Role, User

from .models import Component, Incident, IncidentStatus, ResolutionAction


class IncidentTestCase(APITestCase):
    @classmethod
    def setUpTestData(cls):
        technician_role = Role.objects.create(code=Role.TECHNICIAN, name='Técnico')
        admin_role = Role.objects.create(code=Role.ADMIN, name='Administrador')
        cls.admin = User.objects.create_user('andrea@test.ec', 'x', first_name='Andrea', last_name='V',
                                             role=admin_role)
        cls.technician = User.objects.create_user('carlos@test.ec', 'x', first_name='Carlos', last_name='Mendoza',
                                                  role=technician_role)
        for code, name in (('HIGH', 'Alto'), ('MEDIUM', 'Medio'), ('LOW', 'Bajo')):
            RiskLevel.objects.create(code=code, name=name)
        cls.open = IncidentStatus.objects.create(code='OPEN', name='Abierta', is_final=False)
        IncidentStatus.objects.create(code='CLOSED', name='Cerrada', is_final=True)
        cls.resolved = ResolutionAction.objects.create(code='RESOLVED', name='Resuelto')
        cls.replace = ResolutionAction.objects.create(code='REPLACEMENT_REQUIRED', name='Requiere reemplazo',
                                                      is_retirement_action=True)
        cls.pc_component = Component.objects.create(code='PC', name='PC')
        cls.other = Component.objects.create(code='OTHER', name='Otro')

        active = DeviceStatus.objects.create(code='ACTIVE', name='Activo', is_included_in_kmeans=True)
        retired = DeviceStatus.objects.create(code='RETIRED', name='Retirado', is_included_in_kmeans=False)
        cls.pc = DeviceType.objects.create(code='PC', name='PC de escritorio', is_selected=True)
        cls.printer = DeviceType.objects.create(code='IMP', name='Impresora', is_selected=False)
        cls.lab = Laboratory.objects.create(code='H101', name='Lab 1', station_count=10)
        cls.closed_lab = Laboratory.objects.create(code='H102', name='Lab 2', station_count=10, is_active=False)
        cls.device = Device.objects.create(code='H101-PC-01', laboratory=cls.lab, device_type=cls.pc,
                                           device_status=active)
        cls.retired = Device.objects.create(code='H101-PC-02', laboratory=cls.lab, device_type=cls.pc,
                                            device_status=retired)
        cls.unselected = Device.objects.create(code='H101-IMP-01', laboratory=cls.lab, device_type=cls.printer,
                                               device_status=active)
        cls.in_closed_lab = Device.objects.create(code='H102-PC-01', laboratory=cls.closed_lab, device_type=cls.pc,
                                                  device_status=active)

    def setUp(self):
        self.client.force_authenticate(self.technician)

    def payload(self, **changes):
        data = {'device_id': self.device.id, 'component_id': self.pc_component.id, 'priority': 'HIGH',
                'opened_at': (timezone.now() - timedelta(hours=2)).isoformat(),
                'description': 'El equipo no enciende.'}
        return {**data, **changes}

    def register(self, **changes):
        return self.client.post(reverse('incident-list'), self.payload(**changes), format='json')

    def close(self, number, **changes):
        data = {'resolution_action_id': self.resolved.id, 'diagnosis': 'Cable de poder suelto; se reconectó.',
                'notes': '', 'closed_at': timezone.now().isoformat()}
        return self.client.post(reverse('incident-close', args=[number]), {**data, **changes}, format='json')


class RegisterTests(IncidentTestCase):
    def test_registra_con_numero_correlativo_y_usuario_de_la_sesion(self):
        year = timezone.localdate().year
        first = self.register(reported_by_id=self.admin.id)  # RN-15: se ignora
        second = self.register()
        self.assertEqual(first.status_code, status.HTTP_201_CREATED)
        self.assertEqual(first.data['incident_number'], f'INC-{year}-0001')  # RN-14
        self.assertEqual(second.data['incident_number'], f'INC-{year}-0002')
        self.assertEqual(first.data['status'], 'OPEN')
        self.assertEqual(first.data['reported_by_name'], 'Carlos Mendoza')

    def test_rn13_solo_equipos_que_admiten_incidencias(self):
        for device in (self.retired, self.unselected, self.in_closed_lab):
            response = self.register(device_id=device.id)
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST, device.code)
            self.assertIn('device_id', response.data)

    def test_rn16_descripcion_y_fecha(self):
        self.assertIn('description', self.register(description='Corta').data)
        self.assertIn('description', self.register(description='x' * 501).data)
        future = (timezone.now() + timedelta(hours=1)).isoformat()
        self.assertIn('opened_at', self.register(opened_at=future).data)

    def test_d24_otro_pide_20_caracteres(self):
        response = self.register(component_id=self.other.id, component_other='Proyector',
                                 description='Falla del sistema.')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        response = self.register(component_id=self.other.id, component_other='Proyector',
                                 description='El proyector no enciende y parpadea.')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_d62_otro_pide_escribir_el_componente(self):
        description = 'No enciende, la luz parpadea en rojo.'
        # Sin escribirlo, o con menos de 3 caracteres, se rechaza.
        for value in (None, '', '  ', 'ab', 'x' * 61):
            response = self.register(component_id=self.other.id, component_other=value, description=description)
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST, value)
            self.assertIn('component_other', response.data)

        response = self.register(component_id=self.other.id, component_other='  Proyector ', description=description)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['component_other'], 'Proyector')
        self.assertEqual(response.data['component_name'], 'Otro: Proyector')
        # La lista y el historial del equipo muestran el mismo nombre.
        listed = self.client.get(reverse('incident-list'), {'status': 'ALL'}).data['items'][0]
        self.assertEqual(listed['component_name'], 'Otro: Proyector')

        # Con un componente del catálogo, lo escrito no se guarda.
        response = self.register(component_other='Proyector')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIsNone(response.data['component_other'])
        self.assertEqual(response.data['component_name'], 'PC')

    def test_equipos_elegibles_para_el_formulario(self):
        response = self.client.get(reverse('device-eligible'), {'laboratory_id': self.lab.id})
        self.assertEqual([d['code'] for d in response.data], ['H101-PC-01'])
        response = self.client.get(reverse('device-eligible'), {'code': 'h101-pc-02'})  # retirado
        self.assertEqual(response.data, [])


class TechnicianModeTests(IncidentTestCase):
    """RN-24: el administrador registra y cierra incidencias solo en modo técnico."""

    def set_mode(self, enabled):
        return self.client.post(reverse('auth-technician-mode'), {'enabled': enabled}, format='json')

    def setUp(self):
        # Sesión real: el modo técnico se guarda en la sesión del servidor.
        self.client.force_login(self.admin)

    def test_rn24_sin_modo_tecnico_el_administrador_no_registra_ni_cierra(self):
        self.assertFalse(self.client.get(reverse('auth-me')).data['technician_mode'])
        response = self.register()
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertIn('modo técnico', str(response.data['detail']))

        self.client.force_login(self.technician)
        number = self.register().data['incident_number']
        self.client.force_login(self.admin)
        self.assertEqual(self.close(number).status_code, status.HTTP_403_FORBIDDEN)
        # Consultar y anular siguen disponibles en modo administrador.
        self.assertEqual(self.client.get(reverse('incident-list')).status_code, status.HTTP_200_OK)
        self.assertEqual(self.client.post(reverse('incident-void', args=[number])).status_code,
                         status.HTTP_204_NO_CONTENT)

    def test_rn24_con_modo_tecnico_registra_y_cierra_a_su_nombre(self):
        self.assertTrue(self.set_mode(True).data['technician_mode'])
        self.assertTrue(self.client.get(reverse('auth-me')).data['technician_mode'])
        created = self.register()
        self.assertEqual(created.status_code, status.HTTP_201_CREATED)
        self.assertEqual(created.data['reported_by_name'], 'Andrea V')  # RN-15
        self.assertEqual(self.close(created.data['incident_number']).status_code, status.HTTP_200_OK)

        self.assertFalse(self.set_mode(False).data['technician_mode'])
        self.assertEqual(self.register().status_code, status.HTTP_403_FORBIDDEN)

    def test_rn24_el_modo_se_apaga_al_iniciar_sesion_de_nuevo(self):
        self.set_mode(True)
        self.client.logout()
        response = self.client.post(reverse('auth-login'), {'email': 'andrea@test.ec', 'password': 'x'},
                                    format='json')
        self.assertFalse(response.data['technician_mode'])
        self.assertEqual(self.register().status_code, status.HTTP_403_FORBIDDEN)

    def test_rn27_el_administrador_en_modo_tecnico_cierra_las_de_otro_tecnico(self):
        self.client.force_login(self.technician)
        number = self.register().data['incident_number']
        self.client.force_login(self.admin)
        self.set_mode(True)
        response = self.close(number)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['closed_by_name'], 'Andrea V')

    def test_rn24_solo_el_administrador_cambia_de_modo(self):
        self.assertEqual(self.set_mode('si').status_code, status.HTTP_400_BAD_REQUEST)
        self.client.force_login(self.technician)
        self.assertEqual(self.set_mode(True).status_code, status.HTTP_403_FORBIDDEN)
        self.assertFalse(self.client.get(reverse('auth-me')).data['technician_mode'])
        self.assertEqual(self.register().status_code, status.HTTP_201_CREATED)


class ListTests(IncidentTestCase):
    def test_lista_con_filtros_contadores_y_anuladas_fuera(self):
        open_number = self.register().data['incident_number']
        closed_number = self.register(priority='LOW').data['incident_number']
        self.close(closed_number)
        voided = self.register().data['incident_number']
        self.client.force_authenticate(self.admin)
        self.client.post(reverse('incident-void', args=[voided]))  # RN-22

        data = self.client.get(reverse('incident-list')).data
        self.assertEqual(data['counts'], {'OPEN': 1, 'CLOSED': 1, 'ALL': 2})
        self.assertEqual(data['total'], 2)
        data = self.client.get(reverse('incident-list'), {'status': 'OPEN'}).data
        self.assertEqual([i['incident_number'] for i in data['items']], [open_number])
        data = self.client.get(reverse('incident-list'), {'priority': 'LOW'}).data
        self.assertEqual([i['incident_number'] for i in data['items']], [closed_number])
        today = timezone.localdate().isoformat()
        self.assertEqual(self.client.get(reverse('incident-list'), {'from': today, 'to': today}).data['total'], 2)
        self.assertEqual(self.client.get(reverse('incident-detail', args=[voided])).status_code,
                         status.HTTP_404_NOT_FOUND)

    def test_rn22_anular_recalcula_el_riesgo(self):
        number = self.register().data['incident_number']
        self.client.force_authenticate(self.admin)
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(reverse('incident-void', args=[number]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Incident.objects.get(incident_number=number).is_active)
        run = KmeansRun.objects.get()
        self.assertEqual((run.trigger_type, run.triggered_by), ('MANUAL', self.admin))

    def test_rn06_solo_el_administrador_anula(self):
        number = self.register().data['incident_number']
        self.assertEqual(self.client.post(reverse('incident-void', args=[number])).status_code,
                         status.HTTP_403_FORBIDDEN)


class CloseTests(IncidentTestCase):
    def test_cierra_calcula_el_tiempo_y_usa_el_usuario_de_la_sesion(self):
        opened = timezone.now() - timedelta(minutes=95)
        number = self.register(opened_at=opened.isoformat()).data['incident_number']
        response = self.close(number, closed_at=(opened + timedelta(minutes=90)).isoformat())
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'CLOSED')
        self.assertEqual(response.data['resolution_time_minutes'], 90)  # RN-18
        self.assertEqual(response.data['closed_by_name'], 'Carlos Mendoza')
        self.assertIsNone(response.data['retired_device_code'])

    def test_rn17_validaciones_del_cierre(self):
        opened = timezone.now() - timedelta(hours=1)
        number = self.register(opened_at=opened.isoformat()).data['incident_number']
        self.assertIn('diagnosis', self.close(number, diagnosis='Corto').data)
        before = (opened - timedelta(minutes=5)).isoformat()
        self.assertIn('closed_at', self.close(number, closed_at=before).data)
        future = (timezone.now() + timedelta(hours=1)).isoformat()
        self.assertIn('closed_at', self.close(number, closed_at=future).data)

    def test_rn27_solo_quien_la_registro_la_cierra(self):
        number = self.register().data['incident_number']
        other = User.objects.create_user('maria@test.ec', 'x', first_name='María', last_name='Ríos',
                                         role=self.technician.role)
        self.client.force_authenticate(other)
        response = self.close(number)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['code'], 'not_reporter')
        self.assertEqual(Incident.objects.get(incident_number=number).incident_status.code, 'OPEN')
        # La lista y el dashboard dicen quién la registró, para mostrar "Cerrar" solo a esa persona.
        item = self.client.get(reverse('incident-list')).data['items'][0]
        self.assertEqual(item['reported_by_id'], self.technician.id)
        self.client.force_authenticate(self.technician)
        self.assertEqual(self.close(number).status_code, status.HTTP_200_OK)

    def test_rn21_una_cerrada_no_se_vuelve_a_cerrar(self):
        number = self.register().data['incident_number']
        self.close(number)
        response = self.close(number)
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(response.data['code'], 'incident_closed')

    def test_rn19_requiere_reemplazo_retira_el_equipo(self):
        number = self.register().data['incident_number']
        closed_at = timezone.now() - timedelta(minutes=1)
        response = self.close(number, resolution_action_id=self.replace.id, closed_at=closed_at.isoformat())
        self.assertEqual(response.data['retired_device_code'], 'H101-PC-01')
        self.device.refresh_from_db()
        self.assertEqual(self.device.device_status.code, 'RETIRED')
        self.assertEqual(self.device.retired_at, closed_at)

    def test_registrar_recalcula_el_riesgo(self):
        # Una incidencia abierta ya cuenta para el riesgo: el equipo no debe seguir mostrando el cálculo anterior.
        with self.captureOnCommitCallbacks(execute=True):
            number = self.register().data['incident_number']
        run = KmeansRun.objects.get()
        self.assertEqual((run.trigger_type, run.triggered_by, run.incident.incident_number),
                         ('INCIDENT_CREATED', self.technician, number))

    def test_cerrar_recalcula_el_riesgo_y_un_fallo_no_deshace_el_cierre(self):
        number = self.register().data['incident_number']
        with self.captureOnCommitCallbacks(execute=True):
            self.close(number)
        run = KmeansRun.objects.get()
        self.assertEqual(run.trigger_type, 'INCIDENT_CLOSED')
        # Sin modelo inicial ni historial suficiente, el cálculo falla, pero la incidencia queda cerrada.
        self.assertEqual(run.run_status, 'FAILED')
        self.assertEqual(Incident.objects.get(incident_number=number).incident_status.code, 'CLOSED')

    @override_settings(RISK_MIN_OWN_HISTORY_DEVICES=3)
    def test_cerrar_con_historial_suficiente_actualiza_el_riesgo(self):
        for index in range(2, 5):
            device = Device.objects.create(code=f'H101-PC-1{index}', laboratory=self.lab, device_type=self.pc,
                                           device_status=self.device.device_status)
            for days in (2 * index, 10 * index):
                Incident.objects.create(
                    incident_number=f'INC-2000-{index}{days:03d}', device=device, component=self.pc_component,
                    incident_status=self.open, reported_by=self.technician, priority='LOW',
                    description='Falla de prueba.', opened_at=timezone.now() - timedelta(days=days),
                )
        number = self.register().data['incident_number']
        with self.captureOnCommitCallbacks(execute=True):
            self.close(number)
        run = KmeansRun.objects.get()
        self.assertEqual((run.run_status, run.incident.incident_number), ('COMPLETED', number))


class CatalogTests(IncidentTestCase):
    def setUp(self):
        self.client.force_authenticate(self.admin)

    def test_catalogos_para_los_formularios(self):
        data = self.client.get(reverse('catalogs')).data
        self.assertEqual([c['code'] for c in data['components']], ['PC', 'OTHER'])
        self.assertEqual(len(data['resolution_actions']), 2)
        self.assertEqual([r['code'] for r in data['roles']], ['TECHNICIAN', 'ADMIN'])

    def test_lista_de_tipos_con_equipos_activos(self):
        types = {t['code']: t for t in self.client.get(reverse('device-type-list')).data}
        self.assertEqual(types['PC']['active_device_count'], 2)  # el retirado no cuenta

    def test_rn09_tipo_nuevo_sin_seleccionar_y_d37_codigo(self):
        response = self.client.post(reverse('device-type-list'), {'code': ' prj ', 'name': 'Proyector'},
                                    format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual((response.data['code'], response.data['is_selected']), ('PRJ', False))
        for code in ('pc', 'P1', 'PROYECTOR'):
            response = self.client.post(reverse('device-type-list'), {'code': code, 'name': 'X'}, format='json')
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST, code)

    def test_rn07_al_menos_un_tipo_y_rn08_recalcula(self):
        url = reverse('device-type-selection')
        response = self.client.put(url, {'selected_ids': []}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        response = self.client.put(url, {'selected_ids': [self.printer.id]}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.pc.refresh_from_db()
        self.printer.refresh_from_db()
        self.assertEqual((self.pc.is_selected, self.printer.is_selected), (False, True))
        self.assertEqual(KmeansRun.objects.get().trigger_type, 'CATALOG_CHANGE')
        self.assertIsNotNone(response.data['risk_error'])  # sin modelo inicial, la selección igual se guarda

    def test_rn06_tecnico_no_cambia_el_catalogo(self):
        self.client.force_authenticate(self.technician)
        self.assertEqual(self.client.put(reverse('device-type-selection'), {'selected_ids': [self.pc.id]},
                                         format='json').status_code, status.HTTP_403_FORBIDDEN)


class ReportTests(IncidentTestCase):
    """Reportes: conteos del periodo, sin las anuladas."""

    def create(self, days_ago, **fields):
        opened = timezone.now() - timedelta(days=days_ago)
        data = dict(device=self.device, component=self.pc_component, incident_status=self.open,
                    reported_by=self.technician, priority='HIGH', description='Falla de prueba.', opened_at=opened)
        number = f'INC-T-{Incident.objects.count() + 1:04d}'
        return Incident.objects.create(incident_number=number, **{**data, **fields})

    def test_resumen_del_periodo(self):
        self.create(2, closed_at=timezone.now() - timedelta(days=1), closed_by=self.admin, resolution_time_minutes=40)
        self.create(5, component=self.other, priority='LOW')
        self.create(3, is_active=False)  # anulada
        self.create(60)  # fuera del periodo por defecto (30 días)

        data = self.client.get(reverse('report-summary')).data
        self.assertEqual(data['indicators']['registered_count'], 2)
        self.assertEqual(data['indicators']['closed_count'], 1)
        self.assertEqual(data['indicators']['avg_resolution_minutes'], 40)
        self.assertEqual(data['by_laboratory'][0], {'id': self.lab.id, 'label': 'H101', 'count': 2})
        self.assertEqual({row['label']: row['count'] for row in data['by_component']}, {'PC': 1, 'Otro': 1})
        self.assertEqual([row['count'] for row in data['by_priority']], [1, 0, 1])
        people = {row['name']: (row['registered_count'], row['closed_count']) for row in data['by_technician']}
        self.assertEqual(people, {'Carlos Mendoza': (2, 0), 'Andrea V': (0, 1)})
        self.assertEqual(data['top_devices'][0]['code'], 'H101-PC-01')
        self.assertEqual(data['top_devices'][0]['incident_count'], 2)

    def test_periodo_y_laboratorio_elegidos(self):
        self.create(60)
        date_from = timezone.localdate() - timedelta(days=90)
        data = self.client.get(reverse('report-summary'), {'from': date_from.isoformat(),
                                                           'laboratory_id': self.lab.id}).data
        self.assertEqual(data['indicators']['registered_count'], 1)
        self.assertEqual([row['label'] for row in data['by_laboratory']], ['H101'])

    def test_rango_invertido(self):
        response = self.client.get(reverse('report-summary'), {'from': '2026-10-10', 'to': '2026-10-01'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
