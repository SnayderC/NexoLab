# NexoLab — Backend

API REST de NexoLab con Django 5.2 LTS, Django REST Framework y PostgreSQL 17.
La puesta en marcha completa está en el [README de la raíz](../README.md).

## Estructura

```
backend/
├── data/                   # ITSM_data.csv: dataset de Kaggle para la carga inicial de K-Means
├── config/                 # settings.py (lee .env) y urls.py (prefijo /api/v1/)
└── apps/
    ├── core/               # BaseModel (is_active, created_at, updated_at) y el comando seed_demo
    ├── users/              # cat_roles, mst_users, autenticación y permisos
    ├── infrastructure/     # cat_device_types, cat_device_statuses, mst_laboratories, mst_devices
    ├── incidents/          # cat_components, cat_incident_statuses, cat_resolution_actions, trx_incidents
    └── risk/               # cat_risk_levels y las tablas hst_ de K-Means
```

Los modelos replican `docs/NEXOLAB_BD_v4.dbml`: mismos nombres de tablas y columnas (`db_table`, `db_column`).
Además de las 15 tablas del modelo (v4.1), Django crea sus tablas internas (`django_session`,
`django_migrations`, `django_content_type`, `auth_permission`, `auth_group`); no forman parte del modelo de datos.

## Variables de entorno (`backend/.env`)

| Variable | Uso |
|---|---|
| `SECRET_KEY` | Clave de Django. Se genera con el comando que indica `.env.example` |
| `DEBUG` | `True` en desarrollo. Con `False`, las cookies solo viajan por HTTPS |
| `DATABASE_URL` | Conexión a PostgreSQL (`postgres://usuario:clave@localhost:5433/nexolab`) |
| `DEMO_PASSWORD` | Contraseña de los usuarios que crea `seed_demo` |
| `ALLOWED_HOSTS` | Opcional. Por defecto `localhost,127.0.0.1` |
| `CSRF_TRUSTED_ORIGINS` | Opcional. Por defecto `http://localhost:5173` |
| `RISK_MIN_OWN_HISTORY_DEVICES` | Opcional. Equipos con historial propio para dejar de usar el modelo de Kaggle. Por defecto 30 (D-33) |
| `REDIS_URL` | Opcional. Cola de Celery (D-55). Docker Compose la define; sin ella, el riesgo se calcula en el momento |
| `RISK_RECALC_MINUTES` | Opcional. Minutos entre recálculos programados por Celery Beat. Por defecto 15 |
| `LOGIN_MAX_FAILED_ATTEMPTS`, `LOGIN_LOCKOUT_MINUTES` | Opcionales. Límite de intentos de login (RN-25). Por defecto 5 y 15 |

## Datos de demostración

```bash
.venv/bin/python manage.py seed_demo          # falla si ya hay datos, para no duplicarlos
.venv/bin/python manage.py seed_demo --reset  # borra los datos de las tablas del modelo y vuelve a cargarlos
```

Carga los catálogos, los 3 usuarios del prototipo y un Bloque H de ejemplo (D-42): 10 laboratorios, 432 equipos
(3 retirados) y 325 incidencias de mayo a octubre de 2026 (8 abiertas). El inventario y el historial están en
`apps/core/management/commands/_demo_history.py` y se generan con una semilla fija, así que siempre salen iguales.
Al final calcula el riesgo: la carga inicial con Kaggle, un cálculo al cierre de cada mes y el de hoy.

## Modelo de riesgo (K-Means)

```bash
.venv/bin/python manage.py recalculate_risk --initial  # carga inicial: entrena con data/ITSM_data.csv (Kaggle)
.venv/bin/python manage.py recalculate_risk            # recálculo manual con los datos actuales
```

El código está en `apps/risk/`: `kmeans.py` (variables, entrenamiento y niveles), `kaggle.py` (lectura y filtro del
dataset) y `services.py` (elige el modelo y guarda la ejecución, los centroides y un resultado por equipo en una sola
transacción). Cada ejecución queda en `hst_kmeans_runs` con sus métricas, el origen de los datos y el modelo usado.
El detalle está en la sección 10 de `docs/CONTEXTO_DESARROLLO.md`.

**En segundo plano (D-55):** `apps/risk/tasks.py` define la tarea de Celery `recalculate_risk_task` y
`schedule_recalculation`, que la encola al confirmar el cierre o la anulación de una incidencia o el registro de un
equipo. Celery Beat la ejecuta cada `RISK_RECALC_MINUTES` minutos. Configuración en `config/celery.py`.

```bash
.venv/bin/celery -A config worker -l info --concurrency 1   # procesa las tareas (necesita REDIS_URL)
.venv/bin/celery -A config beat -l info                     # programa el recálculo cada 15 minutos
.venv/bin/python manage.py analizar_k                       # codo y silueta para k = 2..8 (D-57)
```

## Endpoints disponibles

Base: `/api/v1/`. Autenticación por sesión de Django (cookie `sessionid`, `httpOnly`) con protección CSRF.

| Método y ruta | Acceso | Respuesta |
|---|---|---|
| `GET auth/csrf` | Público | 204 y la cookie `csrftoken` |
| `POST auth/login` | Público | 200 con el usuario · 400 credenciales incorrectas · 403 cuenta desactivada · 429 demasiados intentos (RN-25) |
| `POST auth/logout` | Con sesión | 204 |
| `GET auth/me` | Con sesión | 200 con el usuario · 401 sin sesión (D-47) |
| `POST auth/technician-mode` | Administrador | 200 con el usuario y `technician_mode` · 400 si `enabled` no es true o false (RN-24, D-45) |
| `POST auth/change-password` | Con sesión | 204 · 400 con los mensajes de validación |
| `GET audit-logs` | Administrador | 200 con la bitácora (páginas de 20; filtros `entity_type`, `user_id`, `from`, `to`) · 403 técnico (D-52) |
| `GET users` | Administrador | 200 con cada usuario, su rol, laboratorios a cargo y carga de trabajo · 403 técnico |
| `POST users` | Administrador | 201 · 400 (correo duplicado, `temporary_password` débil) |
| `PATCH users/{id}` | Administrador | 200 · 400. No cambia la contraseña |
| `POST users/{id}/activate` · `deactivate` | Administrador | 200 · 409 `{code: "self_deactivation"}` si es la propia cuenta |
| `POST users/{id}/reset-password` | Administrador | 204 · 400 con los mensajes de `new_password` |
| `GET catalogs` | Con sesión | 200 con roles, estados, componentes, acciones de cierre y niveles de riesgo |
| `GET device-types` | Con sesión | 200 con los tipos, si están seleccionados y sus equipos activos |
| `POST device-types` | Administrador | 201 sin seleccionar (RN-09) · 400 código de 2 a 5 letras (D-37) o duplicado |
| `PUT device-types/selection` | Administrador | 200 `{selected_ids, risk_error}`; recalcula el riesgo (`CATALOG_CHANGE`) · 400 sin tipos (RN-07) |
| `GET incidents` | Con sesión | 200 `{items, total, counts, now}`; filtros `status`, `search`, `laboratory_id`, `priority`, `from`, `to`, `page` |
| `POST incidents` | Con sesión | 201 con la incidencia y su número (RN-14) · 400 (RN-13, RN-16, D-24) |
| `GET incidents/{número}` | Con sesión | 200 · 404 (las anuladas no se muestran) |
| `POST incidents/{número}/close` | Con sesión | 200 con `retired_device_code` (RN-19) · 400 (RN-17) · 409 ya cerrada (RN-21). Recalcula el riesgo (`INCIDENT_CLOSED`) |
| `POST incidents/{número}/void` | Administrador | 204 (RN-22). Recalcula el riesgo (`MANUAL`, D-39) |
| `GET reports/summary` | Con sesión | 200 con indicadores, conteos por laboratorio, componente, prioridad y técnico, y los 10 equipos con más incidencias; filtros `from`, `to` (por defecto, los últimos 30 días) y `laboratory_id` · 400 rango invertido |
| `GET devices/eligible` | Con sesión | 200 con los equipos que admiten incidencias (RN-13), por `laboratory_id` o `code` |
| `GET devices` | Con sesión | 200 `{items, total}` con riesgo vigente; filtros `search`, `laboratory_id`, `device_type_id`, `status`, `risk_level` y `page` (10 por página) |
| `POST devices` | Administrador | 201 · 400 (formato RN-11, prefijo D-21, duplicado, laboratorio inactivo, tipo no seleccionado) |
| `POST devices/{id}/void` | Administrador | 204 · 409 `{code: "has_incidents"}` si tiene incidencias (RN-26) |
| `PATCH devices/{id}` | Administrador | 200 · 400. Ubicación, especificaciones y `status = RETIRED` (RN-12); un retirado no vuelve a activo |
| `GET devices/{code}` | Con sesión | 200 con datos, retiro, riesgo vigente, perfil del grupo y evolución mensual · 404 |
| `GET devices/{code}/incidents` | Con sesión | 200 `{items, total, now}`, 10 por página |
| `GET dashboard/summary` | Con sesión | 200 con indicadores, última ejecución, grupos de riesgo e incidencias abiertas; filtros `laboratory_id` y `device_type_id` |
| `POST risk/recalculate` | Administrador | 200 con la ejecución y los equipos por nivel · 409 `{code: "risk_failed"}` si el cálculo falla |
| `GET laboratories` | Con sesión | 200 con cada laboratorio, su responsable, equipos activos, composición por tipo (`device_counts`) e incidencias abiertas |
| `POST laboratories` | Administrador | 201 con el laboratorio · 400 con los mensajes por campo |
| `PATCH laboratories/{id}` | Administrador | 200 · 400 · 409 si se desactiva con incidencias abiertas |
| `POST laboratories/{id}/activate` · `deactivate` | Administrador | 200 · 409 `{code: "has_open_incidents", open_incident_count}` |

Toda petición que no sea `GET` debe enviar la cabecera `X-CSRFToken` con el valor de la cookie `csrftoken`
(el frontend lo hace en `src/lib/apiClient.ts`).

### Reglas aplicadas

- **RN-01 / D-10:** correo inexistente y contraseña incorrecta devuelven el mismo mensaje
  ("Correo o contraseña incorrectos"). Con un correo inexistente igual se calcula un hash, para que el
  tiempo de respuesta no revele qué correos existen.
- **RN-02:** "Tu cuenta está desactivada" solo se muestra si la contraseña es correcta.
- **Contraseñas:** mínimo 8 caracteres y los validadores de Django (no muy común, no solo números,
  no parecida a los datos del usuario). Se guardan con hash en `password_hash`.
- **Cambio de contraseña:** exige la contraseña actual y mantiene la sesión abierta.
- **RN-06:** las rutas de administración usan el permiso `IsAdmin` (`apps/users/permissions.py`).
- **Usuarios (RN-03 a RN-05):** el administrador crea usuarios con una contraseña temporal y la restablece;
  ambas pasan los validadores de Django. El correo se guarda en minúsculas y no se repite. Nadie puede
  desactivar su propia cuenta. Un usuario desactivado pierde también su sesión abierta. La carga de trabajo
  cuenta las incidencias registradas y cerradas, sin las anuladas.
- **Laboratorios:** el código se guarda en mayúsculas y es único sin distinguir mayúsculas
  ("Ya existe un laboratorio con el código H101"); los puestos son al menos 1; el responsable debe ser un
  técnico activo (se puede conservar el actual aunque ya no lo sea).
- **RN-10:** no se desactiva un laboratorio con incidencias abiertas, ni con el botón ni desde el formulario (409).
  Las incidencias anuladas (`is_active = false`) no cuentan.
- **Incidencias (RN-13 a RN-22):** solo en equipos que admiten incidencias; número `INC-AAAA-NNNN` correlativo por
  año (con un candado de PostgreSQL para no repetirlo); quien registra y cierra es siempre el usuario de la sesión;
  descripción y solución aplicada (columna `diagnosis`, D-44) de 10 a 500 caracteres (20 con el componente "Otro"); fechas no futuras y cierre no
  anterior a la falla; tiempo de atención calculado por el backend; "Requiere reemplazo" retira el equipo en la misma
  transacción; una cerrada no se modifica. Al confirmar el cierre se recalcula el riesgo; si el modelo falla, el
  cierre se mantiene y la ejecución queda como FAILED.
- **RN-24:** registrar y cerrar exigen ser técnico o administrador con el modo técnico activo (403 si no). El modo
  se guarda en la sesión y empieza apagado en cada inicio de sesión.

## Pruebas

```bash
.venv/bin/python manage.py test apps
```

- `apps/users/tests.py` (30): login, límite de intentos (RN-25), CSRF, sesión, una sesión por pestaña (D-59), cierre de sesión, cambio de contraseña, permiso de administrador
  y administración de usuarios.
- `apps/infrastructure/tests.py` (26): laboratorios (RN-10), equipos (RN-07, RN-11, RN-12, D-21), anular equipos (RN-26) y recálculo al registrar un equipo, con RN-06.
- `apps/risk/tests.py` (27): variables, algoritmo, RN-23, carga inicial con Kaggle, reuso del modelo, recálculo, dashboard, tareas de Celery (D-55) y análisis de k (D-57).
- `apps/incidents/tests.py` (30): registrar (con recálculo del riesgo), listar, cerrar (solo quien la registró, RN-27), retiro, numeración, recálculo al cerrar, anular, modo técnico (RN-24), catálogo de tipos y reportes.
- `apps/core/tests.py` (4): bitácora de cambios administrativos (D-52): qué se registra, que nunca guarde contraseñas, filtros y permisos.

Total: 117 pruebas. El cliente de las pruebas (`apps/core/testing.py`) envía la llave de la sesión en `X-Session-Key`, como el frontend (D-59). En las pruebas, Celery corre en el mismo proceso (no hace falta Redis). Sin sesión, cualquier ruta protegida responde 401 (D-47).
