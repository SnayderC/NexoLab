# NexoLab — Contexto completo para el desarrollo

> **Qué es este documento:** la referencia única del proyecto para desarrollar en VS Code. Sirve para el equipo y también como contexto para asistentes de IA (GitHub Copilot, Claude, etc.).
> **Dónde va:** en el repositorio, en `docs/CONTEXTO_DESARROLLO.md`.
> **Regla de oro:** si algo del código contradice este documento, se corrige uno de los dos y se registra en la sección 17 (Decisiones).
> **Última actualización:** 16/11/2026 · Calidad: límite de intentos de login (RN-25, D-46), sesión vencida (D-47), respaldos (D-48), rendimiento medido (D-50), adaptación a tablet (D-51), bitácora (D-52), pruebas del frontend (D-53); se descartó la integración continua (D-54).

---

## Índice

1. [El proyecto](#1-el-proyecto)
2. [Alcance](#2-alcance)
3. [Roles y funcionalidades](#3-roles-y-funcionalidades)
4. [Stack tecnológico](#4-stack-tecnológico)
5. [Arquitectura](#5-arquitectura)
6. [Estructura del repositorio](#6-estructura-del-repositorio)
7. [Convenciones](#7-convenciones)
8. [Modelo de datos](#8-modelo-de-datos)
9. [Reglas de negocio](#9-reglas-de-negocio)
10. [Modelo K-Means](#10-modelo-k-means)
11. [Sistema de diseño](#11-sistema-de-diseño)
12. [Pantallas y rutas](#12-pantallas-y-rutas)
13. [API planificada](#13-api-planificada)
14. [Datos de demostración](#14-datos-de-demostración)
15. [Plan de desarrollo por fases](#15-plan-de-desarrollo-por-fases)
16. [Seguridad y calidad](#16-seguridad-y-calidad)
17. [Decisiones registradas](#17-decisiones-registradas)
18. [Pendientes y preguntas abiertas](#18-pendientes-y-preguntas-abiertas)
19. [Fuera de alcance](#19-fuera-de-alcance)

---

## 1. El proyecto

**Título:** Aplicativo web de gestión de incidencias con clustering de riesgo de equipos para el Bloque H.
**Institución:** UNEMI — Carrera de Ingeniería de Software. Proyecto de titulación (Grupo F).
**Equipo:** Jostyn Snayder Cedeño Jiménez · Joan Martin Rodríguez Cruz.

**Problema:** en los laboratorios del Bloque H muchas incidencias se atienden sin registrarse. No hay historial por equipo ni tiempos de atención, el personal técnico desconoce su carga real de trabajo y las decisiones de reemplazo no se basan en datos.

**Solución:** una aplicación web donde los técnicos registran y cierran incidencias, el sistema calcula automáticamente el tiempo de atención, y un modelo **K-Means** agrupa los equipos en tres niveles de riesgo (alto, medio, bajo) para priorizar su atención.

**Frase para la defensa:** el modelo **prioriza** equipos según sus patrones de falla; **no predice** la fecha exacta en que un equipo va a fallar.

---

## 2. Alcance

### Dentro del alcance (aprobado)

- Registro y seguimiento de incidencias por laboratorio y equipo.
- Cierre con la solución aplicada y el resultado de la atención: Resuelto, Requiere reemplazo o Derivado (D-44).
- Retiro automático del equipo cuando la acción es "Requiere reemplazo".
- Cálculo automático del tiempo de atención.
- Agrupamiento de equipos por riesgo con K-Means y dashboard con los 3 niveles.
- Historial y evolución del riesgo por equipo.
- **Configuración visual del catálogo de tipos de equipo** (pedida por el tutor): demuestra que el sistema sirve para otras instituciones.
- Administración de laboratorios, equipos, catálogo y usuarios.
- Dos roles: Técnico de soporte y Administrador.
- Ejecución local con Docker (sin despliegue en la nube).

### Fuera del alcance

Ver la sección 19.

---

## 3. Roles y funcionalidades

El administrador trabaja en dos modos (RN-24, D-45): su **modo normal** (administración) y el **modo técnico**,
que activa desde el menú de usuario cuando necesita registrar o cerrar incidencias.

| Funcionalidad | Técnico | Administrador | Administrador en modo técnico |
|---|:---:|:---:|:---:|
| Iniciar sesión y cambiar su contraseña | ✅ | ✅ | ✅ |
| Ver el dashboard de riesgo y filtrarlo por laboratorio o tipo | ✅ | ✅ | ✅ |
| Ver y filtrar la lista de incidencias y su detalle | ✅ | ✅ | ✅ |
| Ver el historial y la evolución del riesgo de un equipo | ✅ | ✅ | ✅ |
| Ver reportes | ✅ | ✅ | ✅ |
| Registrar incidencias | ✅ | ❌ | ✅ |
| Cerrar incidencias (solución aplicada y resultado) | ✅ | ❌ | ✅ |
| Anular incidencias (RN-22) | ❌ | ✅ | ❌ |
| Recalcular el riesgo manualmente | ❌ | ✅ | ❌ |
| Gestionar laboratorios, equipos, catálogo y usuarios | ❌ | ✅ | ❌ |
| Consultar la bitácora de cambios (D-52) | ❌ | ✅ | ❌ |

- Un técnico puede atender **cualquier** laboratorio. No está atado a uno.
- Los permisos se aplican **en el backend**. Ocultar un botón en el frontend no es seguridad.
- En modo técnico, el backend sigue aceptando las funciones de administración (la cuenta es de administrador); la
  interfaz las oculta para que cada modo muestre solo su trabajo. Lo que el backend sí exige es el modo técnico para
  registrar y cerrar.

---

## 4. Stack tecnológico

Versiones verificadas el 24/10/2026. Al instalar, se fijan con los archivos de bloqueo (`package-lock.json`) y rangos en `requirements.txt`.

### Backend

| Herramienta | Versión | Para qué |
|---|---|---|
| Python | 3.12 o superior (el desarrollo usa 3.14, ver D-27) | Lenguaje |
| Django | 5.2 LTS (5.2.18) | Framework web. LTS = soporte extendido |
| Django REST Framework | 3.18 | API REST |
| PostgreSQL | 17 (en Docker) | Base de datos |
| psycopg | 3 | Conector de PostgreSQL |
| django-environ | 0.14 | Leer variables de entorno |
| scikit-learn, pandas, numpy | (fase K-Means) | Modelo de riesgo |
| Celery (`celery[redis]`) | 5.6 | Tareas en segundo plano y recálculo programado (D-55) |
| Redis | 7 (en Docker) | Cola de tareas de Celery (D-55) |

### Frontend

| Herramienta | Versión | Para qué |
|---|---|---|
| Node.js | 22 LTS o superior (mínimo 20.19 / 22.12) | Requisito de Vite |
| Vite | 8 | Servidor de desarrollo y build |
| React | 19 | Interfaz |
| TypeScript | la que instale la plantilla de Vite | Tipado |
| Tailwind CSS | 4 (`@tailwindcss/vite`) | Estilos |
| React Router | 8 | Navegación entre pantallas |
| TanStack Query | 5 | Pedir datos a la API, con caché y estados de carga |
| React Hook Form + Zod | 7 / 4 | Formularios y validaciones |
| @hookform/resolvers | 5 | Conecta Zod con React Hook Form (ver D-15) |
| lucide-react | actual | Íconos (el Figma usa estilo Lucide) |
| Recharts | 3 | Gráfico de evolución del riesgo |
| Vitest | 5 | Pruebas del frontend (solo desarrollo, D-53) |
| Testing Library (react, jest-dom, user-event) | 16 / 7 / 14 | Probar componentes como los usa una persona (solo desarrollo, D-53) |
| jsdom | 31 | Navegador simulado para las pruebas (solo desarrollo, D-53) |

**Regla:** no se agrega ninguna dependencia que no esté en esta tabla sin justificarla y registrarla en la sección 17.

### Herramientas de desarrollo

VS Code, Git y GitHub, Docker Desktop, GitHub Copilot (necesario para conectar Figma con VS Code).

---

## 5. Arquitectura

```
┌──────────────────────┐   HTTP / JSON    ┌─────────────────────────────┐      ┌──────────────┐
│ Frontend (React SPA) │ ───────────────► │ Backend (Django + DRF)      │ ───► │ PostgreSQL   │
│ Vite · localhost:5173│   /api/v1/...    │ localhost:8000              │      │ (Docker)     │
└──────────────────────┘                  │  ├─ apps/users              │      └──────────────┘
                                          │  ├─ apps/infrastructure     │
                                          │  ├─ apps/incidents          │
                                          │  └─ apps/risk (K-Means)     │
                                          └─────────────────────────────┘
```

- **Monorepo:** frontend y backend en el mismo repositorio.
- **El frontend no tiene lógica de negocio.** Muestra datos y valida formularios para mejorar la experiencia, pero el backend vuelve a validar todo.
- **En desarrollo**, Vite redirige `/api` al backend (proxy). Así ambos parecen estar en el mismo origen y se evitan problemas de CORS y de cookies.
- **La lógica de negocio va en servicios** (`apps/<app>/services.py`), no en las vistas. Las vistas solo reciben la petición, llaman al servicio y responden.
- **K-Means se ejecuta en segundo plano con Celery y Redis** (D-55): al confirmar el cierre o la anulación de una incidencia, o el registro de un equipo, se encola una tarea que el *worker* de Celery ejecuta aparte; Celery Beat programa además un recálculo cada 15 minutos. El catálogo y el botón "Recalcular ahora" calculan en el momento. Sin Redis, todo se calcula en el momento (como antes).

---

## 6. Estructura del repositorio

```
nexolab/
├── docs/
│   ├── CONTEXTO_DESARROLLO.md    # este documento
│   ├── GUIA_DEL_PROYECTO.md      # explicación del proyecto y glosario en español
│   ├── GUION_DEMOSTRACION.md     # guion para presentar el sistema
│   ├── NEXOLAB_BD_v4.dbml        # modelo de datos aprobado
│   ├── DOCUMENTO_PARA_TESIS.md   # lo construido, para redactar la tesis
│   ├── evidencias/               # informes de rendimiento y ficha de usabilidad (D-50)
│   └── PROMPT_FIGMA_MAKE_NEXOLAB.md  # datos de demostración de referencia
├── docker-compose.yml            # base de datos; con --profile app, también backend y frontend (D-41)
├── scripts/                      # respaldar.sh y restaurar.sh (D-48); medir_rendimiento.py (D-50)
├── respaldos/                    # archivos de respaldo (no se suben a Git)
├── .env.example
├── .gitignore
├── README.md
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .env.example
│   ├── data/                     # ITSM_data.csv: dataset de Kaggle (sección 10)
│   ├── config/                   # settings.py, urls.py, celery.py (D-55)
│   └── apps/
│       ├── core/                 # BaseModel y utilidades comunes
│       ├── users/                # cat_roles, mst_users
│       ├── infrastructure/       # laboratorios, tipos, estados y equipos
│       ├── incidents/            # incidencias y sus catálogos
│       └── risk/                 # niveles de riesgo y tablas hst_ de K-Means
└── frontend/
    ├── index.html
    ├── vite.config.ts
    └── src/
        ├── main.tsx
        ├── index.css             # Tailwind + tokens del sistema de diseño
        ├── app/                  # router y proveedores (TanStack Query)
        ├── components/
        │   ├── ui/               # Button, Badge, Input, Select, Modal, Table, Toast, Skeleton, EmptyState
        │   └── layout/           # AppLayout, Sidebar, Topbar
        ├── features/             # una carpeta por módulo
        │   ├── audit/            # pantalla Bitácora (D-52)
        │   ├── auth/
        │   ├── dashboard/
        │   ├── incidents/
        │   ├── devices/
        │   ├── laboratories/
        │   ├── catalog/
        │   ├── users/
        │   ├── profile/
        │   └── reports/          # pantalla Reportes (D-40)
        ├── types/                # tipos de TypeScript que reflejan la BD
        ├── lib/                  # cliente de API, formato de fechas, utilidades
        └── test/                 # configuración y ayudantes de las pruebas (D-53); las pruebas van junto a cada archivo (*.test.tsx)
```

Cada carpeta de `features/` contiene `pages/` (pantallas completas), `components/` (piezas propias del módulo) y `api.ts` (funciones que piden datos).

---

## 7. Convenciones

### Idioma

| Qué | Idioma |
|---|---|
| Código: variables, funciones, clases, archivos, tablas y columnas | Inglés |
| Textos que ve el usuario | Español (Ecuador) |
| Rutas de la interfaz (URLs del navegador) | Español (`/incidencias`) |
| Rutas de la API | Inglés (`/api/v1/incidents`) |
| Commits | Español, con el formato de la tabla de abajo |
| Documentación | Español |

### Base de datos (aprobada por la docente)

- Inglés, minúsculas, `snake_case`. Tablas en plural con **prefijo por tipo**:
  `cat_` catálogo · `mst_` maestra · `trx_` transaccional · `hst_` histórica.
- Clave primaria: `id`. Clave foránea: `<entidad>_id` o `<rol>_id` (`reported_by_id`).
- Booleanos: `is_` o `has_`. Fecha y hora: `_at`. Cantidades: `_count`. Promedios: `avg_`. Unidades al final: `_minutes`, `_days`, `_ms`.
- **Todas las tablas** tienen `is_active`, `created_at` y `updated_at`.
- Códigos internos en inglés y mayúsculas (`OPEN`, `RETIRED`). Texto visible en la columna `name`, en español.
- Nombres de índices y restricciones: máximo **30 caracteres** (límite de Django).

### Python / Django

- PEP 8. Modelos en singular (`Device`) con `db_table` explícito (`mst_devices`).
- Todo modelo hereda de `apps.core.models.BaseModel`, excepto `User` (declara los mismos campos a mano).
- Lógica de negocio en `services.py`. Operaciones que tocan varias tablas, dentro de `transaction.atomic()`.
- Nunca borrar filas (`.delete()`) desde la aplicación: se usa `is_active = False`.

### TypeScript / React

- Componentes en `PascalCase` (`RiskBadge.tsx`), hooks con prefijo `use` (`useIncidents`).
- El JSON de la API usa `snake_case`, igual que la BD. Los tipos de TypeScript respetan esos nombres; no se traducen a `camelCase`.
- **Ningún color, tamaño o espacio "quemado"** en los componentes: se usan los tokens de la sección 11.
- **Ningún dato de prueba dentro de un componente.** Los datos vienen de `features/<módulo>/api.ts`, que llama a la API real (`lib/apiClient.ts`). La carpeta `mocks/` se eliminó el 29/10/2026 (D-38).
- Componentes pequeños. Si un archivo supera unas 200 líneas, probablemente hay que dividirlo.

### Git

- Ramas: `main` (siempre funciona) y ramas de trabajo `feature/<tema>`, `fix/<tema>`.
- Commits con formato `tipo: descripción`. Tipos: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `style`.
  Ejemplo: `feat: pantalla de login con estados de error`.
- Nada se sube a `main` sin probarlo antes en local.

---

## 8. Modelo de datos

Fuente de verdad: `docs/NEXOLAB_BD_v4.dbml`. 15 tablas y 20 relaciones (v4.1: se agregó `hst_audit_logs`, D-52), verificadas contra PostgreSQL.

| Tipo | Tabla | Qué guarda |
|---|---|---|
| Catálogo | `cat_roles` | TECHNICIAN, ADMIN |
| Catálogo | `cat_device_types` | 32 tipos de equipo. `is_selected` = elegido por la institución |
| Catálogo | `cat_device_statuses` | ACTIVE, RETIRED. `is_included_in_kmeans` |
| Catálogo | `cat_components` | PC, MONITOR, KEYBOARD, MOUSE, UPS, SOFTWARE, NETWORK, OTHER (componente afectado; ver D-24) |
| Catálogo | `cat_incident_statuses` | OPEN, CLOSED. `is_final` |
| Catálogo | `cat_resolution_actions` | RESOLVED, REPLACEMENT_REQUIRED, REFERRED. `is_retirement_action` |
| Catálogo | `cat_risk_levels` | HIGH, MEDIUM, LOW, con color y acción recomendada |
| Maestra | `mst_users` | Usuarios. Login por `email`; `password_hash` |
| Maestra | `mst_laboratories` | Laboratorios. `responsible_technician_id` opcional |
| Maestra | `mst_devices` | Equipos físicos. `device_status_id` = estado de negocio |
| Transaccional | `trx_incidents` | Incidencias |
| Histórica | `hst_kmeans_runs` | Bitácora de cada ejecución del modelo |
| Histórica | `hst_kmeans_centroids` | Perfil promedio de cada grupo |
| Histórica | `hst_device_risk_results` | Nivel de riesgo de cada equipo por ejecución. `is_current` = el vigente |
| Histórica | `hst_audit_logs` | Bitácora de cambios administrativos: quién, qué acción, sobre qué elemento y qué cambió (D-52) |

**Estado de registro vs estado de negocio.** `is_active` indica si la fila es válida o fue anulada (eliminación lógica). `device_status_id` e `incident_status_id` indican la situación real. Un equipo **retirado** sigue siendo un registro **activo** con su historial; un equipo **registrado por error** se anula con `is_active = false`.

**Fechas de una incidencia.** `opened_at` = cuándo ocurrió la falla (la indica el técnico). `created_at` = cuándo se registró en el sistema. Pueden ser distintas.

---

## 9. Reglas de negocio

Cada regla se aplica en el **backend**. El frontend puede validarlas antes para dar mejores mensajes.

### Autenticación y usuarios

- **RN-01** El login es con correo y contraseña. Ante cualquier fallo de credenciales se muestra un mensaje **genérico**: "Correo o contraseña incorrectos". Nunca se revela si el correo existe.
- **RN-02** Un usuario con `is_active = false` no puede iniciar sesión: "Tu cuenta está desactivada. Contacta al administrador."
- **RN-03** No hay registro público ni recuperación de contraseña por correo. El administrador crea usuarios y restablece contraseñas.
- **RN-04** Las contraseñas cumplen los 4 validadores por defecto de Django: mínimo 8 caracteres, no solo números, no parecida a los datos del usuario y no común.
- **RN-05** Un usuario no puede desactivarse a sí mismo.
- **RN-06** Un técnico que intenta acceder a una función de administración recibe un error 403 (backend) y la pantalla "Acceso restringido" (frontend). Sin sesión la respuesta es 401 y el frontend lleva al login con el aviso "Tu sesión expiró" (D-47).
- **RN-24** Registrar y cerrar incidencias es trabajo del técnico. El administrador solo puede hacerlo con el **modo técnico** activo (`POST auth/technician-mode`); sin él, la API responde 403 "Activa el modo técnico para registrar o cerrar incidencias.". El modo se guarda en la sesión, empieza apagado en cada inicio de sesión y lo que se registra queda a nombre del administrador (RN-15). Ver D-45.
- **RN-25** Tras 5 intentos de login fallidos con el mismo correo desde la misma dirección, el login se bloquea 15 minutos (429: "Demasiados intentos fallidos. Intenta de nuevo en N minutos."), aunque la contraseña sea correcta. Se bloquea igual si el correo no existe (RN-01). Un login correcto reinicia el contador. Los valores se ajustan en `backend/.env` (`LOGIN_MAX_FAILED_ATTEMPTS`, `LOGIN_LOCKOUT_MINUTES`). Ver D-46.

- **RN-26** Un equipo registrado por error se **anula** (`is_active = false`, solo administrador) únicamente si no tiene incidencias válidas; si las tiene, se retira (RN-12) para conservar su historial. Su código queda reservado y la anulación queda en la bitácora. Ver D-56.

### Catálogo e infraestructura

- **RN-07** Solo los tipos con `is_selected = true` aparecen en formularios y entran al cálculo de riesgo. Debe haber al menos un tipo seleccionado.
- **RN-08** Al guardar cambios en el catálogo se recalcula el riesgo (disparador `CATALOG_CHANGE`).
- **RN-09** Un nuevo tipo agregado al catálogo se crea con `is_selected = false`.
- **RN-10** No se puede desactivar un laboratorio con incidencias abiertas.
- **RN-11** Formato de código de equipo: `LAB-TIPO-NN` (ej. `H103-PC-03`, `H106A-PC-05`), con cualquier código de laboratorio y un número de 2 o 3 cifras (D-43). Es único.
- **RN-12** Al retirar un equipo se llena `retired_at` y deja de aparecer en formularios y en el cálculo de riesgo. Su historial se conserva.

### Incidencias

- **RN-13** Solo se registran incidencias en equipos con estado ACTIVE, `is_active = true`, de un laboratorio activo y de un tipo seleccionado.
- **RN-14** `incident_number` lo genera el backend con el formato `INC-AAAA-NNNN`, correlativo por año.
- **RN-15** `reported_by` y `closed_by` son siempre el usuario autenticado. **Nunca** se aceptan desde el cliente.
- **RN-16** `description` entre 10 y 500 caracteres. `opened_at` no puede ser futura. Con el componente "Otro", `component_other` es obligatorio (3 a 60 caracteres); con cualquier otro, se guarda vacío (D-62).
- **RN-17** Para cerrar: `diagnosis` obligatorio (10–500 caracteres; en pantalla se llama "Solución aplicada", D-44), `resolution_action` obligatoria ("Resultado de la atención") y `closed_at` posterior o igual a `opened_at` y no futura.
- **RN-18** Al cerrar, `resolution_time_minutes = closed_at − opened_at` (en minutos, calculado por el backend).
- **RN-19** Si la acción tiene `is_retirement_action = true`, el equipo pasa a RETIRED con `retired_at = closed_at`. **En la misma transacción** que el cierre.
- **RN-20** "Derivado" (enviado a taller externo) **cierra** la incidencia. Si el equipo vuelve a fallar, se registra una nueva.
- **RN-21** Una incidencia cerrada (`is_final = true`) no se modifica.
- **RN-22** Anular una incidencia registrada por error es `is_active = false` (solo administrador). Las anuladas no cuentan para el riesgo ni para los indicadores.
- **RN-27** Por trazabilidad, **el técnico que registra una incidencia es quien la cierra**: si otro técnico lo intenta, la API responde 403 "Solo el técnico que registró la incidencia puede cerrarla." (`not_reporter`) y en la interfaz solo ve "Ver". El administrador en modo técnico (RN-24) sí puede cerrar cualquiera, para los casos en que quien la abrió no puede hacerlo. Ver D-58.

---

## 10. Modelo K-Means

### Variables (por equipo)

| Variable | Cálculo |
|---|---|
| `incident_count` | Cantidad de incidencias válidas (`is_active = true`) del equipo |
| `days_since_last_failure` | Días entre la última `opened_at` y el momento del cálculo |
| `avg_failure_interval_days` | (última `opened_at` − primera `opened_at`) / (cantidad − 1) |

### Proceso

1. Tomar los equipos elegibles: `is_active = true`, estado con `is_included_in_kmeans = true` y tipo con `is_selected = true`.
2. **Regla de historial insuficiente (RN-23):** los equipos con menos de 2 incidencias se clasifican como LOW con `classification_method = INSUFFICIENT_HISTORY` y sin centroide. No entran al algoritmo.
3. Escalar las 3 variables (tienen magnitudes distintas) y ejecutar K-Means con `k = 3` y una **semilla fija**, que se guarda.
4. Asignar el nivel a cada grupo según el perfil de su centroide: el grupo con más incidencias y fallas más recientes y frecuentes es HIGH.
5. Guardar en una sola transacción: la ejecución (`hst_kmeans_runs`) con sus métricas, los centroides y un resultado por equipo. Los resultados anteriores pasan a `is_current = false`.

### Disparadores (`trigger_type`)

`INITIAL_LOAD` (entrenamiento inicial con el dataset de Kaggle), `INCIDENT_CREATED` (al registrar una incidencia, en segundo plano, D-63), `INCIDENT_CLOSED` (en segundo plano), `CATALOG_CHANGE`, `MANUAL` (botón del administrador; también al anular una incidencia, en segundo plano), `SCHEDULED` (Celery Beat cada 15 minutos) y `DEVICE_CHANGE` (equipo nuevo, en segundo plano). Ver D-55.

### Métricas que se guardan

Inercia, coeficiente de silueta (de −1 a 1, más alto es mejor) e índice Davies-Bouldin (más bajo es mejor).

### Dataset de Kaggle

- Se guarda como archivo en el repositorio (`backend/data/`). **No se inserta** en las tablas de operación, porque no son equipos de la UNEMI.
- Se usa en la ejecución `INITIAL_LOAD`: sus centroides permiten clasificar los equipos del Bloque H mientras no haya suficiente historial propio.
- El origen (archivo, cantidad de registros y hash) queda en `hst_kmeans_runs.parameters`.
- Pendiente de definir el mínimo de equipos con historial propio para dejar de usar el modelo inicial (sección 18).

### Implementación (29/10/2026)

Código en `backend/apps/risk/`: `kmeans.py` (algoritmo, sin base de datos), `kaggle.py` (lectura del dataset),
`services.py` (cálculo completo y guardado) y el comando `recalculate_risk`.

- **Dataset:** `backend/data/ITSM_data.csv` (ITSM de Kaggle, 46 606 registros de 2012 a 2014). Se usan solo las
  filas `Category = incident` de equipos parecidos a los del laboratorio (`CI_Subcat`: Desktop, Laptop, Thin Client,
  Monitor, Keyboard, UPS): 2 519 incidencias de 1 219 equipos, de los cuales **142 tienen 2 o más** y entrenan el
  modelo. El equipo es `CI_Name` y la fecha de la falla es `Open_Time` (día primero). "Días desde la última falla" se
  mide desde la última fecha del dataset (31/03/2014). Ver D-34.
- **Algoritmo:** `StandardScaler` y `KMeans(n_clusters=3, random_state=42, n_init=10, max_iter=100)` de scikit-learn.
- **Niveles (paso 4):** cada centroide recibe un puntaje con sus variables estandarizadas:
  incidencias − días desde la última falla − intervalo promedio. El mayor es HIGH, el siguiente MEDIUM y el menor
  LOW (D-35). Con Kaggle quedan: HIGH ≈ 47 incidencias, última falla hace 8 días, cada 7 días · MEDIUM ≈ 2, 126 y 16 ·
  LOW ≈ 2, 74 y 65. Silueta 0,52 y Davies-Bouldin 0,75.
- **Modelo de cada ejecución (D-33):** `INITIAL_LOAD` entrena con Kaggle y clasifica los equipos del Bloque H por el
  centroide más cercano. Las demás ejecuciones entrenan con el historial propio si al menos
  `RISK_MIN_OWN_HISTORY_DEVICES` equipos (30 por defecto, configurable por instalación) tienen 2 o más incidencias;
  si no, clasifican con el modelo de la última carga inicial. El escalador y los centroides se guardan en `parameters.model` para repetir la
  clasificación.
- **Métricas:** en `INITIAL_LOAD` y con historial propio son las del entrenamiento; al reusar el modelo de Kaggle se
  calculan sobre los equipos propios clasificados (`parameters.source.metrics_scope`) y quedan vacías si no se
  pueden calcular (menos de 2 grupos con equipos).
- **Errores:** si el cálculo falla, la ejecución queda `FAILED` con `error_message` y los resultados vigentes no cambian.
- **Cómo se ejecuta:** `seed_demo` (al final, carga inicial), `python manage.py recalculate_risk [--initial]` y
  `POST risk/recalculate` (administrador, disparador `MANUAL`). `INCIDENT_CLOSED` y `CATALOG_CHANGE` se conectan al
  programar esas API (fases 4 y 5).

---

## 11. Sistema de diseño

Tokens tomados del prototipo de Figma. En el código se definen una sola vez en `frontend/src/index.css` (bloque `@theme` de Tailwind 4) y se usan como clases (`bg-primary`, `text-risk-high`).

### Colores

| Token | Valor | Uso |
|---|---|---|
| `primary` | `#3B82F6` | Acciones, enlaces, elementos activos |
| `primary-hover` | `#1E40AF` | Hover del primario |
| `accent` | `#7C3AED` | Final del degradado, detalles |
| Degradado principal | `#3B82F6 → #7C3AED` | Botón principal y panel del login |
| `text` | `#1F2937` | Texto principal |
| `text-muted` | `#6B7280` | Texto secundario |
| `text-secondary` | `#4B5563` | Opciones inactivas del menú lateral |
| `border` | `#D1D5DB` | Bordes de campos y botones secundarios |
| `border-subtle` | `#E5E7EB` | Bordes de barras, tarjetas y filas de tabla |
| `nav-active` | `#4F46E5` | Texto e ícono de la opción activa del menú |
| `nav-active-bg` | `#EEF2FF` | Fondo de la opción activa del menú |
| `background` | `#F3F4F6` | Fondo de página |
| `surface` | `#FFFFFF` | Tarjetas y modales |
| `success` | `#10B981` | Éxito |
| `warning` | `#F59E0B` | Advertencias |
| `danger` | `#EF4444` | Errores (fondo `#FEE2E2`) |

### Colores de riesgo (iguales a `cat_risk_levels.color_hex`)

| Nivel | Color |
|---|---|
| Riesgo alto | `#EF4444` |
| Riesgo medio | `#F59E0B` |
| Riesgo bajo | `#10B981` |

### Colores de badges, avisos y capas (tomados del Figma)

Fondos claros y textos oscuros de los badges, mensajes y modales. Todos son colores de la paleta estándar de Tailwind.

| Token | Valor | Uso |
|---|---|---|
| `risk-high-bg` / `risk-high-text` | `#FEF2F2` / `#B91C1C` | Badge y columna de riesgo alto |
| `risk-medium-bg` / `risk-medium-text` | `#FFFBEB` / `#B45309` | Badge y columna de riesgo medio |
| `risk-low-bg` / `risk-low-text` | `#ECFDF5` / `#047857` | Badge y columna de riesgo bajo |
| `danger-bg` / `danger-text` | `#FEE2E2` / `#B91C1C` | Prioridad alta, errores |
| `danger-strong` | `#DC2626` | Botón de acción peligrosa ("Retirar equipo") |
| `warning-bg` / `warning-text` | `#FEF3C7` / `#92400E` | Prioridad media |
| `warning-border` | `#FDE68A` | Borde del aviso de retiro del equipo (cerrar incidencia) |
| `success-bg` / `success-text` | `#ECFDF5` / `#047857` | Estados Activo y Cerrada |
| `info-bg` / `info-border` / `info-text` | `#EFF6FF` / `#BFDBFE` / `#1E40AF` | Estado Abierta, aviso de análisis, opción y página seleccionadas |
| `neutral-bg` / `neutral-text` | `#F3F4F6` / `#4B5563` | Prioridad baja, Retirado |
| `text-disabled` | `#9CA3AF` | Texto de campos deshabilitados |
| `skeleton` | `#E5E7EB` | Esqueletos de carga |
| `overlay` | `#111827` al 40 % | Fondo oscurecido de modales |

Sombras: `shadow-menu` (listas desplegables), `shadow-toast` (mensajes emergentes) y `shadow-modal` (modales). Tamaño extra: `text-2xs` (11 px) para rótulos de sección y cabeceras de tabla.

### Tipografía y formas

- Fuente **Inter**. Título de página 24 px semibold · título de tarjeta 16 px semibold · texto 14 px · secundario 12 px.
- Esquinas de 8 px, sombras suaves, íconos lineales (Lucide).
- Tablas: encabezado fijo, filas de 48 px, paginación al pie.
- Formularios: etiqueta arriba, `*` en obligatorios, error en rojo debajo del campo.
- Diseño para escritorio de 1440 px, adaptable a tablet (D-51): por debajo de 1280 px el menú lateral se abre con ☰; por debajo de 1440 px las tablas anchas se desplazan de lado; las cuadrículas pasan a menos columnas.

### Badges

- Prioridad: Alta (rojo), Media (ámbar), Baja (gris).
- Estado de incidencia: Abierta (azul), Cerrada (verde).
- Estado de equipo: Activo (verde), Retirado (gris).
- "Sin historial suficiente": gris con ícono de información.

### Estructura de la aplicación

Barra lateral fija con el logo y el menú (Dashboard, Incidencias, Registrar incidencia y, solo para el administrador, la sección Administración). Barra superior con el título de la página, la fecha y el menú del usuario ("Mi perfil" y "Cerrar sesión").

### Comportamientos comunes

Mensajes emergentes (toast) arriba a la derecha que se cierran a los 4 segundos; diálogos de confirmación en acciones importantes; esqueletos grises mientras carga; estado vacío con ícono y texto; pantalla de error con botón "Reintentar".

---

## 12. Pantallas y rutas

Referencia visual: archivo de Figma "Nexolab — Prototipo 1.0" (53 frames). Datos: ver sección 13.

| Pantalla | Ruta | Rol | Página de Figma | Datos principales |
|---|---|---|---|---|
| Iniciar sesión | `/login` | Público | 01 · Autenticación | `mst_users` |
| Dashboard de riesgo | `/` | Ambos | 02 · Dashboard | `hst_device_risk_results`, `hst_kmeans_centroids`, `hst_kmeans_runs`, `trx_incidents` |
| Lista de incidencias | `/incidencias` | Ambos | 03 · Incidencias | `trx_incidents` |
| Registrar incidencia | `/incidencias/nueva` | Ambos | 03 · Incidencias | `mst_laboratories`, `mst_devices`, `cat_components` |
| Cerrar incidencia (modal) | sobre `/incidencias` | Ambos | 03 · Incidencias | `trx_incidents`, `cat_resolution_actions` |
| Historial del equipo | `/equipos/:code` | Ambos | 04 · Equipos | `mst_devices`, `trx_incidents`, `hst_device_risk_results` |
| Laboratorios | `/admin/laboratorios` | Admin | 05 · Administración | `mst_laboratories` |
| Equipos | `/admin/equipos` | Admin | 05 · Administración | `mst_devices` |
| Catálogo de equipos | `/admin/catalogo` | Admin | 05 · Administración | `cat_device_types` |
| Usuarios | `/admin/usuarios` | Admin | 05 · Administración | `mst_users`, `cat_roles` |
| Bitácora | `/admin/bitacora` | Admin | No está en el Figma (D-52) | `hst_audit_logs` |
| Reportes | `/reportes` | Ambos | No está en el Figma (D-40) | `trx_incidents`, `mst_devices`, `hst_device_risk_results` |
| Mi perfil | `/perfil` | Ambos | 06 · Perfil | `mst_users` |
| Acceso restringido | (cualquier ruta `/admin` para técnicos) | Técnico | 05 · Administración | — |

**Elementos del prototipo que NO se programan:** el interruptor "Simular error de carga" (era solo para probar el prototipo). "Ver como técnico" tampoco se programa tal cual: lo reemplaza el **modo técnico** real del administrador (D-45), que sí cambia los permisos.

---

## 13. API planificada

Base: `/api/v1/`. JSON en `snake_case`. Todos los endpoints requieren autenticación, salvo el login. Los marcados con 🔒 son solo para administrador. Esta lista puede ajustarse al implementar; cualquier cambio se refleja aquí.

| Método y ruta | Uso |
|---|---|
| `GET auth/csrf` · `POST auth/login` · `POST auth/logout` · `GET auth/me` | Sesión ✅ (`auth/me` y `auth/login` incluyen `technician_mode`) |
| `POST auth/technician-mode` 🔒 | Activar o desactivar el modo técnico: `{"enabled": true}` (RN-24) ✅ |
| `POST auth/change-password` | Mi perfil ✅ |
| `GET catalogs` | Componentes, estados, acciones, niveles de riesgo y tipos seleccionados |
| `GET dashboard/summary` | Indicadores, grupos de riesgo y última ejecución ✅ |
| `GET incidents` · `POST incidents` | Lista con filtros y paginación · registrar (técnico o modo técnico, RN-24) |
| `GET incidents/{id}` · `POST incidents/{id}/close` | Detalle · cerrar (técnico o modo técnico, RN-24) |
| `POST incidents/{id}/void` 🔒 | Anular (registro por error) |
| `GET devices` · `GET devices/{code}` | Lista y detalle con riesgo vigente y evolución mensual (D-36) ✅ |
| `GET devices/{code}/incidents` | Historial ✅ |
| `POST devices` 🔒 · `PATCH devices/{id}` 🔒 (incluye el retiro) | Gestión (D-36) ✅ |
| `POST devices/{id}/void` 🔒 | Anular un equipo registrado por error, sin incidencias (RN-26) ✅ |
| `GET device-types` | Tipos de equipo para filtros y formularios ✅ |
| `GET laboratories` · `POST` 🔒 · `PATCH laboratories/{id}` 🔒 · `POST laboratories/{id}/activate` 🔒 · `POST laboratories/{id}/deactivate` 🔒 | Laboratorios ✅ |
| `GET device-types` 🔒 · `POST device-types` 🔒 · `PUT device-types/selection` 🔒 | Catálogo |
| `GET users` 🔒 · `POST users` 🔒 · `PATCH users/{id}` 🔒 | Usuarios ✅ |
| `POST users/{id}/reset-password` 🔒 · `POST users/{id}/activate` 🔒 · `POST users/{id}/deactivate` 🔒 | Usuarios ✅ |
| `POST risk/recalculate` 🔒 | Recálculo manual ✅ |
| `GET audit-logs` 🔒 | Bitácora con filtros `entity_type`, `user_id`, `from`, `to` y páginas de 20 (D-52) ✅ |
| `GET reports/summary` | Reportes de un periodo, por laboratorio (D-40) ✅ |

Los marcados con ✅ ya están programados y probados (detalle en `backend/README.md`).

**Errores:** códigos HTTP estándar (400 validación, 401 sin sesión (D-47), 403 sin permiso, 404 no existe, 409 conflicto de regla de negocio, 429 demasiados intentos de login (RN-25)). Cuerpo: `{"detail": "mensaje en español"}` o, en validaciones, `{"campo": ["mensaje"]}`. Nunca se devuelven trazas internas.

---

## 14. Datos de demostración

Los datos de demostración viven en la base de datos y los carga `python manage.py seed_demo` (D-42). Describen un Bloque H de ejemplo, definido por el autor el 05/11/2026; el sistema sirve para cualquier laboratorio de cómputo y el Bloque H es el caso de origen:

| Laboratorios | Computadoras | Además, en cada laboratorio |
|---|---|---|
| H101, H102, H106A, H106B, H108, H109 | 30 PC de escritorio (monitor, teclado y mouse son parte de la PC) | 1 PC docente, 1 o 2 aires acondicionados, 1 o 2 televisores |
| H103, H104 | 30 PC gamer, cada una con su UPS | Igual |
| H105 | 30 todo en uno | Igual |
| H107 | 60 PC de escritorio | Igual |

- **Inventario:** 10 laboratorios y 432 equipos (429 en uso y 3 retirados con "Requiere reemplazo").
- **Historial:** 325 incidencias de mayo a octubre de 2026 (8 abiertas a fines de octubre e inicios de noviembre). Unas 15 computadoras fallan seguido, unas 45 tienen 2 o 3 fallas y unas 55 una sola; los aires fallan más en los meses de calor; los televisores y las PCs docentes, poco. Carlos atiende la mayoría, Andrea algunas y Luis solo hasta agosto (su cuenta está desactivada).
- **Riesgo:** una carga inicial con Kaggle (01/05/2026), un cálculo al cierre de cada mes y el de hoy. En mayo y junio se usa el modelo de Kaggle; desde fines de julio hay 30 equipos con historial y el modelo se entrena con los datos propios (D-33).
- **Usuarios:** Andrea Villacís (administradora), Carlos Mendoza (técnico) y Luis Bravo (técnico inactivo), del prototipo.

Los indicadores y el riesgo **se calculan** con estos datos, así que no coinciden con los números fijos del Figma (D-31, D-32).

Valores del prototipo (referencia del diseño, no de los datos):

- Usuarios: Andrea Villacís (administradora), Carlos Mendoza (técnico), Luis Bravo (técnico inactivo).
- 5 laboratorios (H101–H105), **142 equipos activos** y 3 retirados.
- 5 tipos seleccionados de 32: PC, Monitor, Todo en uno, UPS y Televisor.
- Riesgo: **6 alto, 18 medio, 118 bajo** (21 por K-Means + 97 sin historial).
- Incidencias: **205 en total** (7 abiertas, 198 cerradas).
- "Hora actual" del prototipo: 17/10/2026 11:30.

En la defensa se aclara que son **datos de demostración**: el inventario se basa en la descripción del Bloque H y las incidencias son simuladas.

---

## 15. Plan de desarrollo por fases

Orden acordado: **primero la interfaz con datos de demostración, después el backend, y al final conectarlos.**

### Fase 0 — Preparación ✅ (base lista)
- [x] Proyecto Django con modelos v4, migraciones y catálogos (29/10/2026).
- [x] PostgreSQL 17 en Docker (`docker-compose.yml`, puerto 5433).
- [ ] Pruebas de integridad de la BD (restricciones y claves foráneas) sobre PostgreSQL.
- [x] Crear el repositorio privado en GitHub y subir la base.
- [x] Agregar `docs/` con este documento, el DBML y el prompt de Figma.
- [ ] Crear `.github/copilot-instructions.md`.

### Fase 1 — Base del frontend
- [x] Crear el proyecto con Vite (React + TypeScript) en `frontend/`.
- [x] Configurar Tailwind 4 y los tokens de la sección 11.
- [ ] Conectar Figma con VS Code (guía aparte: `GUIA_FIGMA_A_CODIGO.md`).
- [x] Componentes base de `components/ui/`.
- [x] `AppLayout` con barra lateral y superior, y router con todas las rutas.
- **Terminado cuando:** se puede navegar entre todas las rutas (aunque estén vacías) con el layout igual al Figma.

### Fase 2 — Pantallas con datos de demostración
- [x] Tipos de TypeScript en `types/` que reflejan la BD.
- [x] Datos de demostración en `mocks/`: catálogos, usuarios, laboratorios, 145 equipos, resultados de riesgo y las 12 incidencias del documento (ver D-17).
- [x] Pantallas en este orden: Login → Dashboard → Incidencias (lista, registrar, cerrar) → Historial → Administración → Perfil.
- [ ] Cada pantalla con sus estados: carga, vacío, error y validaciones.
- **Terminado cuando:** la aplicación se ve y se comporta como el prototipo, leyendo de `mocks/` a través de `api.ts`.

### Fase 3 — Autenticación y permisos (backend) ✅
- [x] Decidir el método de autenticación: sesión de Django con CSRF (D-25).
- [x] Login, logout, usuario actual, cambio de contraseña.
- [x] Permisos por rol (técnico y administrador) con pruebas (16 pruebas en `apps/users/tests.py`).

### Fase 4 — API de administración
- [x] Laboratorios: listar, crear, editar, activar y desactivar (RN-10), con 13 pruebas (`apps/infrastructure/tests.py`).
- [x] Usuarios: listar con carga de trabajo, crear con contraseña temporal, editar, activar, desactivar (RN-05) y restablecer contraseña (RN-03, RN-04), con 9 pruebas nuevas en `apps/users/tests.py`.
- [x] Equipos: listar con riesgo y filtros, crear (RN-11, D-21, RN-07), editar y retirar (RN-12, D-20), historial e incidencias del equipo, con 8 pruebas.
- [x] Catálogo de tipos: lista con equipos activos, agregar (RN-09, D-37) y guardar la selección (RN-07, RN-08), con pruebas.
- [x] Comando `seed_demo` con catálogos, usuarios, laboratorios, equipos y las 33 incidencias de demostración (D-28, D-29). Falta el inventario real (sección 18).

### Fase 5 — API de incidencias
- [x] Registrar (RN-13 a RN-16, D-24), listar con filtros, detalle, cerrar (RN-17, RN-21) y anular (RN-22, solo API).
- [x] Retiro automático (RN-19), tiempo de atención (RN-18) y numeración (RN-14), con pruebas en `apps/incidents/tests.py`.
- [x] Pantalla Reportes con `GET reports/summary` (D-40), con 3 pruebas.

### Fase 6 — Modelo K-Means
- [x] Servicio de cálculo de variables, agrupamiento y asignación de niveles (sección 10, 18 pruebas en `apps/risk/tests.py`).
- [x] Entrenamiento inicial con Kaggle, disparador `MANUAL` y comando `recalculate_risk`.
- [x] Disparadores `INCIDENT_CLOSED` (después de confirmar el cierre, D-06) y `CATALOG_CHANGE`.
- [x] Endpoint del dashboard e historial de riesgo, con pruebas.

### Fase 7 — Conectar frontend y backend
- [x] Cliente de API (`lib/apiClient.ts`) y proxy de Vite (D-25).
- [x] `features/auth/api.ts`: login, sesión, cierre de sesión y cambio de contraseña con la API real.
- [x] `features/laboratories/api.ts` y `features/users/api.ts` con la API real (D-30). Se borró `userWorkload` de `mocks/users.ts`.
- [x] `features/dashboard/api.ts` y `features/devices/api.ts` con la API real: el riesgo sale del K-Means (D-36).
- [x] `features/catalog/api.ts` e `features/incidents/api.ts` con la API real. Se eliminó `src/mocks/` (D-38).
- [x] Probar los flujos principales con los dos roles en el navegador (29/10/2026).

### Fase 8 — Cierre
- [x] Docker Compose con todos los servicios: `docker compose --profile app up -d` (D-41).
- [x] Comando de datos de demostración completo (`seed_demo` termina con la carga inicial de K-Means).
- [x] Documentación final: `docs/GUIA_DEL_PROYECTO.md` (explicación y glosario en español) y `docs/GUION_DEMOSTRACION.md` (05/11/2026).
- [x] Documento para la tesis: `docs/DOCUMENTO_PARA_TESIS.md` (10/11/2026).

### Fase 9 — Cambios pedidos en la revisión (12/11/2026)
- [x] "Solución aplicada" y "Resultado de la atención" al cerrar, en lugar de "Diagnóstico" y "Acción tomada" (D-44).
- [x] Modo técnico del administrador, controlado también en el backend (RN-24, D-45), con 4 pruebas nuevas (94 en total).

### Fase 10 — Calidad (16/11/2026)
- [x] Límite de intentos de login (RN-25, D-46), con 3 pruebas.
- [x] 401 sin sesión y aviso "Tu sesión expiró" en el login (D-47). 97 pruebas en total.
- [x] Respaldos de la base (D-48).
- [x] Se quitó la página de prueba de componentes `features/dev` (D-49).
- [x] RNF03 medido: cumple con 10 y 30 usuarios (D-50).
- [ ] RNF06: aplicar `docs/evidencias/ficha_usabilidad.md` a 5 participantes (lo hace el equipo).
- [x] Adaptación a tablet (D-51).
- [x] Bitácora de cambios administrativos, con 4 pruebas (D-52). 101 pruebas del backend en total.
- [x] Pruebas del frontend con Vitest: 19 pruebas (D-53).
- [x] ~~Integración continua con GitHub Actions~~: se quitó; el proyecto se ejecuta solo en local (D-54).

### Fase 11 — Decisiones finales del autor (16/11/2026)
- [x] Celery y Redis: K-Means en segundo plano y recálculo cada 15 minutos (D-55), con 7 pruebas.
- [x] "Anular equipo" registrado por error (RN-26, D-56), con 3 pruebas.
- [x] Análisis de k con el codo y la silueta (D-57), con 1 prueba. 111 pruebas del backend en total.

### Fase 12 — Cambios pedidos por la MSc de la materia (23/11/2026)
- [x] Incidencias abiertas plegables en el dashboard (D-60).
- [x] El técnico que abre una incidencia es quien la cierra; el administrador en modo técnico, cualquiera (RN-27, D-58).
- [x] Calendario del cierre limitado entre la apertura y el momento actual (D-61).
- [x] Una sesión por pestaña: administrador y técnico a la vez en el mismo navegador (D-59).
- [x] Con el componente "Otro", un campo para escribir qué componente es (D-62, DBML v4.2; pedido de la MSc, 26/11/2026).
- [x] Registrar una incidencia también recalcula el riesgo, y la numeración queda protegida con una transacción (D-63, DBML v4.3; 27/11/2026).
- 117 pruebas del backend y 23 del frontend (140 en total).

---

## 16. Seguridad y calidad

### Seguridad

- Ninguna credencial en el código. Todo en `.env` (excluido por `.gitignore`), con un `.env.example` de referencia.
- Contraseñas siempre con hash (Django lo hace con `set_password`).
- Permisos verificados en el backend en cada endpoint.
- El usuario que registra o cierra se toma de la sesión, nunca del cuerpo de la petición.
- Validación de entradas en el backend aunque el frontend ya valide.
- Mensajes de error genéricos en el login y sin trazas internas en las respuestas.
- No guardar tokens o datos sensibles en `localStorage`. La llave de la sesión va en `sessionStorage`, propio de cada pestaña y que se borra al cerrarla (D-59).
- Límite de intentos de login (RN-25) y aviso de sesión vencida (D-47).
- Respaldos con `scripts/respaldar.sh` y `scripts/restaurar.sh`; la carpeta `respaldos/` no se sube (D-48).

### Antes de cada commit

- [ ] `python manage.py check` y `python manage.py test apps` sin errores (backend).
- [ ] `npm run lint`, `npm test` y `npm run build` sin errores (frontend).
- [ ] Probar en el navegador la pantalla o función que se cambió.
- [ ] Revisar que no se suba ningún `.env`.

---

## 17. Decisiones registradas

| ID | Decisión | Motivo |
|---|---|---|
| D-01 | Carga inicial de equipos por comando, sin pantalla de importación CSV | El alcance aprobado no incluye importación masiva |
| D-02 | `components` separada de `device_types` | El estudio de caso distingue equipos de componentes afectados (mouse y teclado no son equipos) |
| D-03 | Equipos con menos de 2 incidencias → riesgo bajo por regla | K-Means necesita las 3 variables, que no existen sin historial |
| D-04 | Los técnicos no están atados a un laboratorio | En la práctica, un técnico puede atender todos |
| D-05 | Nombres en inglés con prefijos por tipo y campos de control en todas las tablas | Buenas prácticas y retroalimentación de la docente |
| D-06 | *(Reemplazada por D-55 el 16/11/2026)* Sin Celery ni Redis: K-Means se ejecuta dentro de Django después de confirmar la transacción | Con ~142 equipos tarda milisegundos; dos servicios menos *(pendiente de confirmación del equipo)* |
| D-07 | Django 5.2 LTS | Django 4.2 terminó su soporte en abril de 2026 |
| D-08 | "Derivado" cierra la incidencia | Simplicidad; una nueva falla se registra como nueva incidencia |
| D-09 | Sin registro público ni recuperación por correo | Sistema interno; el estudio de caso excluye notificaciones por correo |
| D-10 | Login con mensaje de error genérico | Evita revelar qué correos están registrados |
| D-11 | Frontend primero con datos de demostración, después el backend | Acuerdo del equipo para avanzar por partes |
| D-12 | Tokens `text-secondary`, `border-subtle`, `nav-active` y `nav-active-bg` agregados a la sección 11 | El layout del Figma usa esos colores y no existían como tokens |
| D-13 | Tokens de badges, avisos, sombras y `text-2xs` agregados a la sección 11 | Los componentes del Figma los usan; así ningún componente lleva colores fijos |
| D-14 | `Select` con lista desplegable propia en lugar del `<select>` del navegador | El `<select>` nativo no permite el estilo del Figma (opción marcada con ✓ y fondo índigo) |
| D-15 | Se agrega `@hookform/resolvers` 5 | Es el adaptador oficial para validar formularios de React Hook Form con Zod. La versión 6 tiene un conflicto entre sus dependencias opcionales |
| D-16 | *(Reemplazada por D-25 el 29/10/2026)* Login simulado hasta la fase 7: contraseña de demostración en `VITE_DEMO_PASSWORD` (`frontend/.env.local`) y sesión en `localStorage` | Permite probar todos los estados del login sin backend y sin credenciales en el código. Se reemplaza por la sesión de Django (sección 18) |
| D-17 | Los datos de demostración copian el Figma tal cual: solo las 12 incidencias del documento, y los indicadores y promedios del prototipo (48 min, 9,2 incidencias) se guardan como valores fijos | Son datos temporales que desaparecen al conectar el backend (fase 7); el backend calculará los valores reales |
| D-18 | La hora de referencia de los datos de demostración es el 17/10/2026 11:30 (`mocks/demoClock.ts`); registrar y cerrar incidencias modifican los datos en memoria | Es la hora que usa la página 03 del Figma. Los cambios permiten probar el flujo completo y se pierden al recargar, igual que todo dato de demostración |
| D-19 | El gráfico "Evolución del riesgo" se dibuja con SVG propio en lugar de Recharts | Son escalones de 3 niveles con un color por tramo (Figma 4.0): con SVG queda idéntico y se evita una dependencia. Recharts queda en la sección 4 por si se necesitan gráficos más complejos |
| D-20 | Un equipo retirado no vuelve a activarse; al editar un equipo no se cambian su código, laboratorio ni tipo | El retiro es el final de la vida del equipo (un registro por error se anula con `is_active`, sección 18). El código `LAB-TIPO-NN` incluye el laboratorio y el tipo |
| D-21 | El código de un equipo nuevo debe empezar con el laboratorio y el tipo elegidos (ej.: H103 + PC → `H103-PC-`) | Complementa RN-11: evita códigos con formato válido pero que no corresponden al equipo |
| D-22 | Los códigos de los 32 tipos del catálogo y la carga de trabajo de los usuarios (incidencias registradas y cerradas) se copian del Figma en `mocks/` | Son datos de demostración; el backend calculará la carga de trabajo con las incidencias reales |
| D-23 | En el Dashboard, la tabla "Incidencias abiertas" va antes de las columnas de riesgo (cambia el orden del Figma 2.0) | Retroalimentación de la tutora: lo primero que se atiende son las incidencias abiertas |
| D-24 | Se agregan los componentes Software, Red / Internet y Otro a `cat_components`; con "Otro", la descripción debe tener al menos 20 caracteres | Retroalimentación de la tutora: hay fallas que no son de una pieza física (ej.: sistema operativo). Se mantiene una lista cerrada para poder contar por componente, y el detalle va en la descripción. Son filas del catálogo: el DBML no cambia |
| D-25 | *(La llave de la sesión pasó de la cookie a la cabecera `X-Session-Key` con D-59, 23/11/2026.)* Autenticación con la sesión de Django: cookie `sessionid` `httpOnly` (8 horas) y protección CSRF. El frontend pide `GET auth/csrf`, lee la cookie `csrftoken` y la envía en la cabecera `X-CSRFToken`. En desarrollo, Vite reenvía `/api` a Django (`changeOrigin: false`), así que todo funciona en un solo origen y sin CORS. Sin sesión, la API responde 403 (no 401). *(Actualizada por D-47: ahora responde 401)* | Más segura que un token JWT en `localStorage` (JavaScript no puede leer la cookie) y requiere menos código. DRF responde 403 con autenticación por sesión porque no hay cabecera `WWW-Authenticate`; el frontend trata 401 y 403 igual al pedir el usuario actual |
| D-26 | La restricción única de `hst_kmeans_centroids` se llama `uq_hst_kmc_run_cluster` en lugar del nombre del DBML | Django limita los nombres de restricciones a 30 caracteres y el del DBML tiene 35. Las columnas y la regla son las mismas. **Resuelto (29/10/2026):** con la aprobación del autor, el DBML usa también el nombre corto |
| D-27 | El backend se desarrolla con Python 3.14 | Es la versión instalada en el equipo de desarrollo y Django 5.2.18 la soporta (desde 5.2.8). El código no usa nada exclusivo de 3.14, así que 3.12 sigue funcionando |
| D-28 | *(Actualizada por D-42)* Comando `seed_demo` (`apps/core`) con la contraseña de `DEMO_PASSWORD` y los mismos identificadores que `frontend/src/mocks/`. Por ahora carga catálogos, usuarios, laboratorios y equipos; las incidencias y el riesgo se cargan en las fases 5 y 6 | Ninguna credencial en el código. Mismos identificadores para que las pantallas que aún usan datos de demostración coincidan con la API |
| D-29 | *(Reemplazada por D-42)* `seed_demo` carga desde ya las 33 incidencias de demostración (`apps/core/management/commands/_demo_incidents.py`), adelantándose a la fase 5. Sus `created_at` y `updated_at` siguen a `opened_at` y `closed_at` | Sin ellas, la pantalla de laboratorios (API real) mostraría 0 incidencias abiertas mientras el resto (datos de demostración) muestra 7, y no se podría demostrar RN-10 |
| D-30 | Conexión por módulos: cada `api.ts` pasa a la API real cuando su backend está listo, sin cambiar las pantallas. `GET laboratories` devuelve la composición como lista (`device_counts`) y el frontend arma el texto "PC 10 · Monitor 10". Mientras tanto, los responsables del formulario de laboratorio se leen de `mocks/users` (los ids coinciden con `seed_demo`) | Cambios pequeños y probados uno a uno. **Límite temporal:** un laboratorio creado con la API todavía no aparece en las pantallas que siguen con datos de demostración (equipos, incidencias, dashboard) hasta conectarlas |
| D-31 | Los datos de demostración de `mocks/` se quitan de a poco, módulo por módulo, al conectar cada pantalla (no todos de una vez). Equipos, historial y dashboard se conectan cuando se decida cómo guardar el riesgo mientras no exista K-Means: (A) cargar los resultados del Figma en las tablas `hst_` con `seed_demo`, o (B) programar antes el K-Means real | Decisión del 29/10/2026: avanzar con lo que no depende del riesgo (usuarios, catálogo). **Resuelto:** se eligió B; el Figma es solo la referencia del diseño, los números salen de los datos reales |
| D-32 | La carga de trabajo de Usuarios (registradas y cerradas) se calcula con `trx_incidents`, sin contar las anuladas. Con los datos de demostración, Carlos muestra 30 y 24 en lugar de 168 y 161 del Figma | Con la API ya no se copian los números del Figma (D-22); salen de las incidencias reales de la base |
| D-33 | La carga inicial (`INITIAL_LOAD`) entrena con Kaggle. Las demás ejecuciones entrenan con el historial propio cuando al menos 30 equipos tienen 2 o más incidencias; mientras tanto clasifican con el modelo de Kaggle guardado. El mínimo es configurable por instalación (`RISK_MIN_OWN_HISTORY_DEVICES` en `backend/.env`) y nunca baja de 3 (k) | Decisión del autor (29/10/2026), tras evaluar dos alternativas: (1) sin mínimo: con los datos de demostración (6 equipos) la silueta fue 0,19 y los grupos resultaron poco coherentes (un equipo con 3 fallas quedó más bajo que uno con 2); (2) un criterio de calidad con la silueta. Se eligió 30 (unos 10 equipos por grupo) porque es simple de explicar, y configurable porque el sistema apunta a laboratorios de cómputo en general, de 30, 60 o más equipos |
| D-34 | Del dataset de Kaggle se usan solo incidencias (`Category = incident`) de Desktop, Laptop, Thin Client, Monitor, Keyboard y UPS, y los días se miden desde la última fecha del dataset | Son los equipos más parecidos a los del laboratorio; aplicaciones, servidores y redes fallan de otra forma. Medir desde la fecha actual daría más de 10 años para todos |
| D-35 | El nivel de cada grupo se asigna con el puntaje incidencias − días desde la última falla − intervalo promedio, sobre los centroides estandarizados | Traduce la regla del paso 4 ("más incidencias y fallas más recientes y frecuentes es HIGH") a un cálculo reproducible, con las 3 variables con el mismo peso |
| D-36 | Dashboard y Equipos usan el riesgo vigente de la base. `GET devices/{code}` incluye el riesgo actual, el perfil del grupo y la evolución mensual (no hay `risk-history` aparte). El retiro se hace con `PATCH devices/{id}` (`status = RETIRED`) y quita el resultado vigente. Un equipo nuevo recibe un resultado LOW por RN-23 en la última ejecución hasta el próximo cálculo. Los "días desde la última falla" son los del momento del cálculo. Las opciones de filtros y formularios vienen de `GET laboratories` y `GET device-types`. El panel "Información del equipo" del registro sigue con `mocks/` hasta conectar Incidencias | Menos rutas y los mismos datos que muestra el Figma. El "Promedio" de cada columna es el centroide del modelo usado: mientras se use el de Kaggle (D-33), muestra el perfil de Kaggle |
| D-37 | El código de un tipo de equipo tiene de 2 a 5 letras (antes: hasta 10 letras y números) | Es parte del código del equipo (`H103-PC-01`, RN-11). Un tipo como "ABC123" nunca podría usarse para crear equipos |
| D-38 | Se eliminó `frontend/src/mocks/` y la hora de demostración: todo sale de la API y la hora es la real. Reemplaza a D-16, D-17, D-18 y D-22 y a los límites temporales de D-30 y D-36. Incidencias: la URL usa el número (`incidents/INC-2026-0001`); la numeración usa un candado de PostgreSQL para no repetir números; al cerrar, el riesgo se recalcula después de confirmar (si el modelo falla, el cierre no se deshace y la ejecución queda FAILED); `POST incidents/{número}/void` existe solo en la API (falta su botón, sección 18). El catálogo recalcula el riesgo al guardar la selección | Pedido del 29/10/2026: trabajar solo con datos reales. El número es lo que ve y busca el usuario. Un fallo del modelo no debe impedir registrar el trabajo del técnico |
| D-39 | Botón "Anular incidencia" (RN-22) solo para el administrador, abajo a la izquierda de los modales "Cerrar incidencia" y "Detalle de incidencia", con confirmación. Usa el botón y el diálogo de peligro de "Retirar equipo" (Figma 5.8). Al anular, el backend recalcula el riesgo con el disparador `MANUAL` (lo pidió el administrador) | No está en el Figma; se diseñó con los componentes y colores existentes por pedido del autor. Una incidencia anulada cambia las variables del modelo, así que el riesgo debe actualizarse |
| D-40 | Pantalla "Reportes" (`/reportes`) para técnicos y administradores: periodo (por defecto, los últimos 30 días) y laboratorio; indicadores (registradas, cerradas, tiempo promedio de atención y equipos retirados en el periodo), barras por laboratorio, componente y prioridad, atención por técnico y los 10 equipos con más incidencias con su riesgo actual. Una incidencia cuenta como registrada si su falla ocurrió en el periodo y como cerrada si se cerró en el periodo; las anuladas no cuentan. Barras hechas con los tokens existentes, sin librerías nuevas. Sin exportar a PDF o Excel | Pedido del autor (05/11/2026). No está en el Figma: usa sus tarjetas, tablas y colores. La exportación sigue fuera de alcance (sección 19). Recharts (sección 4) no hizo falta |
| D-41 | Docker Compose con perfiles: `docker compose up -d` levanta solo PostgreSQL (como antes) y `docker compose --profile app up -d` agrega el backend (`backend/Dockerfile`, Python 3.14, aplica migraciones al arrancar) y el frontend (`frontend/Dockerfile`, Node 22, Vite). El código se monta en los contenedores para recargar los cambios. `DATABASE_URL` lo define Compose (host `db`, puerto 5432) y el proxy de Vite usa `API_PROXY_TARGET` (`http://backend:8000`). `seed_demo` no corre al arrancar | Un solo comando para levantar el sistema completo (fase 8) sin romper la forma de trabajar anterior. Cargar los datos de demostración en cada arranque borraría los datos que el usuario registra |
| D-42 | Nuevos datos de demostración (`apps/core/management/commands/_demo_history.py`): el Bloque H descrito por el autor (tabla de la sección 14) y un historial simulado de mayo a octubre de 2026, generado con una semilla fija (siempre el mismo resultado). Se agregan los tipos "Aire acondicionado" (`AC`) y "PC docente" (`DOC`); "Monitor" queda sin seleccionar porque el monitor es parte de la PC (D-02): si falla, se registra en la PC con el componente "Monitor" y se cierra como "Resuelto" (no "Requiere reemplazo", que retira la PC completa). `calculate_risk` acepta `as_of` para calcular como en una fecha pasada; `seed_demo` lo usa para la carga inicial y un cálculo al cierre de cada mes, así el gráfico "Evolución del riesgo" tiene historia. Los aires y televisores usan el componente "Otro" | Pedido del autor: tener un historial creado con sus datos. Con más de 30 equipos con historial se demuestra el entrenamiento con datos propios (D-33). La semilla fija hace que la demostración sea repetible |
| D-43 | RN-11 acepta cualquier código de laboratorio (`H106A`, `LAB-2`) y números de 2 o 3 cifras: `^[A-Z0-9][A-Z0-9-]{0,9}-[A-Z]{2,5}-\d{2,3}$`. D-21 sigue exigiendo que el código empiece con el laboratorio y el tipo elegidos | El Bloque H tiene H106A y H106B, y el sistema apunta a laboratorios de cómputo en general, algunos con más de 99 equipos |
| D-44 | Al cerrar una incidencia, "Diagnóstico" pasa a llamarse **"Solución aplicada"** ("Describe qué se hizo para resolver la incidencia") y "Acción tomada" pasa a **"Resultado de la atención"**. En el historial del equipo, las columnas son "Solución aplicada" y "Resultado". Solo cambian los textos visibles: las columnas `diagnosis` y `resolution_action_id` y el DBML no cambian | Pedido de la docente en la revisión (12/11/2026): el diagnóstico es una etapa anterior a la resolución. Los nombres siguen a ITIL (resolución y código de cierre) y a herramientas como ServiceNow (*Resolution notes* y *Resolution code*). Renombrar la columna obligaría a cambiar el DBML aprobado sin cambiar lo que se guarda |
| D-45 | **Modo técnico del administrador** (RN-24). El modo se guarda en la sesión de Django (`technician_mode`), se cambia con `POST auth/technician-mode` (solo administrador) y empieza apagado en cada inicio de sesión. El permiso `CanOperateIncidents` exige el modo para registrar y cerrar. En la interfaz: opción "Activar modo técnico / Volver al modo administrador" en el menú de usuario, etiqueta "Modo técnico" en la barra superior, y cada modo muestra solo su menú (el técnico no ve Administración, Anular ni Recalcular; el normal no ve Registrar ni Cerrar, y las abiertas se abren con "Ver"). Si se entra por URL a una sección del otro modo, "Acceso restringido" ofrece cambiar de modo. Reemplaza la regla de no programar "Ver como técnico" | Pedido de la docente en la revisión (12/11/2026): el administrador no debe tener las funciones del técnico mezcladas con las suyas. Guardarlo en la sesión (y no en una columna) evita cambiar el DBML; controlarlo en el backend cumple la sección 3 ("ocultar un botón no es seguridad") |
| D-46 | Límite de intentos de login (RN-25) con la caché de Django (`apps/users/login_attempts.py`), sin dependencias nuevas: 5 fallos con el mismo correo desde la misma dirección bloquean 15 minutos (configurable en `.env`). El bloqueo se revisa antes de la contraseña y aplica también a correos inexistentes | Sin límite, cualquiera puede probar contraseñas sin parar. Se cuenta por correo + dirección para que un tercero no pueda bloquear desde otra computadora la cuenta de alguien más. **Límite conocido:** en desarrollo todas las peticiones llegan por el proxy de Vite con la misma dirección, así que el bloqueo es, en la práctica, por correo. La caché en memoria se borra al reiniciar el backend; con varios servidores haría falta una caché compartida |
| D-47 | Sin sesión, la API responde **401** (`apps/users/authentication.py`, cabecera `WWW-Authenticate: Session`, que no abre la ventana de contraseña del navegador). En el frontend, `apiClient` avisa a `AuthProvider` ante un 401 (salvo en las rutas de la propia sesión): se olvida al usuario, se borra la caché y el login muestra "Tu sesión expiró. Vuelve a iniciar sesión para continuar."; al entrar vuelve a la pantalla anterior. Actualiza D-25 | Antes, al vencer la sesión con la página abierta, las pantallas mostraban errores. Con 401 se distingue "la sesión venció" (lleva al login) de "no tienes permiso" (403) |
| D-48 | Respaldos con `scripts/respaldar.sh` (`pg_dump --clean --if-exists` dentro del contenedor `db`, archivo `respaldos/nexolab_AAAAMMDD_HHMM.sql`) y `scripts/restaurar.sh` (pide confirmación y restaura en una sola transacción: si algo falla, no cambia nada). `respaldos/` está en `.gitignore` | Los respaldos son parte de la fiabilidad (ISO 25010). No se instala nada: se usan las herramientas de PostgreSQL del contenedor. Contienen datos reales (correos y hashes de contraseñas), por eso no se suben |
| D-49 | Se eliminó `frontend/src/features/dev/` (página `/dev/componentes` con datos copiados del Figma para revisar los componentes) | Solo existía en desarrollo y ya no se usa. Evita que un revisor la confunda con datos "quemados" (la regla es que los datos vienen de la API) |
| D-50 | RNF03 se mide con `scripts/medir_rendimiento.py`, que usa solo la biblioteca estándar de Python (hilos y `urllib`): varios usuarios inician sesión y repiten 9 consultas habituales a través del frontend. Solo hace consultas, no cambia datos. Resultado del 16/11/2026, con 432 equipos: 10 usuarios, 100 % ≤ 3 s (percentil 95: 0,43 s); 30 usuarios, 100 % ≤ 3 s (percentil 95: 1,2 s). Informes en `docs/evidencias/`. La prueba de usabilidad (RNF06) tiene su protocolo con el cuestionario SUS en `docs/evidencias/ficha_usabilidad.md` | Medir sin instalar herramientas de carga (sección 4). Se mide por el frontend para incluir el proxy, como un usuario real. La medición usa el servidor de desarrollo, así que en producción el resultado sería igual o mejor |
| D-51 | **Adaptación a tablet.** Menor de 1280 px: el menú lateral se oculta y se abre con el botón ☰ de la barra superior (fondo oscurecido; se cierra al elegir una opción, al tocar fuera o con Escape). Menor de 1440 px (punto de corte `desktop` en `index.css`): las tablas conservan un ancho mínimo y se desplazan de lado dentro de su caja, y su encabezado deja de ser fijo. Menor de 1024 px: indicadores en 2 columnas, columnas de riesgo apiladas, historial del equipo y perfil en una columna, panel del equipo debajo del formulario de registro, filtros en varias líneas y modales del ancho de la pantalla. Con 1440 px o más todo queda igual que el Figma. Verificado a 768, 1024, 1280 y 1440 px: ninguna pantalla se desborda | La sección 11 pedía "adaptable a tablet" y no se cumplía (el menú ocupaba un tercio de la pantalla y las tablas cortaban columnas). Las tablas de incidencias y equipos necesitan unos 1 150 px; con el menú visible solo caben desde 1440 px. Por eso el desplazamiento lateral llega hasta 1440 px y el menú desplegable hasta 1280 px. El Figma no tiene versión tablet: se usaron los mismos componentes y colores |
| D-52 | **Bitácora de cambios administrativos.** Tabla nueva `hst_audit_logs` (DBML v4.1, aprobada por el autor el 16/11/2026): usuario, acción, tipo y id del elemento, texto del elemento al momento del cambio y cambios en JSON (`{"campo": [antes, después]}`). Se registra, en la misma transacción que el cambio: crear, editar, activar y desactivar usuarios y laboratorios; restablecer contraseña (sin guardarla); crear, editar y retirar equipos; agregar tipos y guardar la selección del catálogo (tipos agregados y quitados); anular incidencias; activar y desactivar el modo técnico. Solo se anotan los campos que cambiaron, y si nada cambió no se crea entrada. Pantalla Administración › Bitácora (`/admin/bitacora`) con filtros por elemento, usuario y fechas. `seed_demo --reset` también la vacía. Código: `apps/core/audit.py` | Permite responder "¿quién desactivó a este usuario?" o "¿quién retiró este equipo?": rendición de cuentas (ISO 25010, seguridad). En una tabla y no en un archivo, para consultarla desde la aplicación. Registrar un cambio no requiere tocar los modelos existentes |
| D-53 | Pruebas del frontend con **Vitest 5**, Testing Library y jsdom (dependencias de desarrollo aprobadas por el autor el 16/11/2026; no llegan al usuario final). Se ejecutan con `npm test`. 19 pruebas en 5 archivos: cliente de la API (CSRF, errores, 401 y sesión vencida), menú según rol y modo (RN-24), formulario de login (RN-01, RN-25, D-47), formulario de cierre (D-44, RN-19) y cambios de la bitácora. Los datos de prueba están en `src/test/fixtures.tsx`. `npm audit` reporta 9 avisos moderados en `minimatch`, dependencia interna de las herramientas de desarrollo: no se forzó la corrección porque cambiaría versiones a la fuerza y no afecta a la aplicación | El backend ya tenía pruebas automáticas; el frontend solo se probaba a mano. Las pruebas se escriben como las usaría una persona (por etiqueta y rol), así siguen sirviendo si cambia el código interno |
| D-54 | *(Descartada el 16/11/2026)* Se probó una integración continua con GitHub Actions y se quitó por decisión del autor: el sistema se ejecuta solo en local y las verificaciones se corren en la computadora antes de cada commit (sección 16). El push además exigía un permiso extra del token de GitHub (`workflow`) | El proyecto no se despliega ni se publica; las 111 pruebas del backend y las 19 del frontend se ejecutan localmente con `python manage.py test apps` y `npm test` |
| D-55 | **Celery y Redis** (decisión del autor, 16/11/2026; reemplaza a D-06). Docker Compose agrega `redis` (cola), `worker` (`celery -A config worker --concurrency 1`) y `beat` (`celery -A config beat`). `apps/risk/tasks.py`: `recalculate_risk_task` y `schedule_recalculation`, que encola después de confirmar la transacción. En segundo plano: cierre (`INCIDENT_CLOSED`), anulación (`MANUAL`), equipo nuevo (`DEVICE_CHANGE`) y el programado cada `RISK_RECALC_MINUTES` minutos (15; `SCHEDULED`). En el momento: catálogo y "Recalcular ahora", porque el administrador espera el resultado. Un candado de PostgreSQL (`pg_advisory_xact_lock`) evita que dos cálculos se crucen. Sin `REDIS_URL` (backend sin Docker) o en las pruebas, las tareas corren en el mismo proceso; si Redis no responde, se calcula en el momento en unos 3 s (tiempo de conexión de 1 s y sin reintentos al publicar; el worker sí se reconecta solo, y worker, beat y redis tienen `restart: unless-stopped`). Verificado: tarea encolada completada por el worker en 207 ms; Beat (con 1 minuto para la prueba) disparó una ejecución `SCHEDULED`; con Redis detenido, el cálculo se hizo igual | El objetivo específico 3, RF11 y RNF07 de la tesis piden Celery, Redis y recálculo cada 15 minutos; cumplirlos es más sencillo que cambiar un objetivo aprobado. Además, el recálculo programado mantiene al día los "días desde la última falla" aunque nadie registre nada. Dependencias nuevas aprobadas por el autor |
| D-56 | **Anular equipo** (RN-26): `POST devices/{id}/void`, solo administrador y solo sin incidencias válidas (409 `has_incidents` si las tiene). Quita su riesgo vigente, lo registra en la bitácora y su código queda reservado ("El código … perteneció a un equipo anulado"). En la interfaz: botón "Anular equipo" en el modal Editar equipo, con confirmación, visible solo si el equipo no tiene incidencias | Resuelve el pendiente "Eliminar equipo" (sección 18) y la observación de RF04 de la tesis: un error de registro se corrige sin borrar nada, y con historial el equipo se retira |
| D-57 | **Análisis de k**: `python manage.py analizar_k` prueba k = 2 a 8 (codo, silueta y Davies-Bouldin) con Kaggle y con los datos propios, y guarda `docs/evidencias/analisis_k.md` y tres gráficos SVG. Resultado del 16/11/2026: el codo cae en k = 4, pero la silueta de k = 3 es casi igual (0,522 frente a 0,536 con Kaggle) y con k = 4 aparece un grupo de 6 equipos; con los datos propios la silueta solo mejora con k ≥ 5, a costa de grupos de 5 equipos. **Se mantiene k = 3** | La tesis pide comprobar si tres grupos son adecuados (referente de Vita et al.). k = 3 tiene calidad casi óptima, grupos estables y se interpreta directamente como tres niveles de acción. Se recomienda repetir el análisis cuando el historial crezca |
| D-58 | **El que abre, cierra** (RN-27, pedido de la MSc de la materia, 23/11/2026). `IncidentCloseView` responde 403 `not_reporter` si un técnico intenta cerrar una incidencia que no registró; el administrador en modo técnico puede cerrar cualquiera. La lista de incidencias y el dashboard devuelven `reported_by_id`, y `useCurrentUser().canCloseIncident` decide si se muestra "Cerrar" o "Ver"; si alguien abre el enlace de cierre de una incidencia ajena, el modal dice quién puede cerrarla. 2 pruebas del backend | Trazabilidad: quien conoce la falla es quien la resuelve y responde por ella. La excepción del administrador evita incidencias que nadie puede cerrar (por ejemplo, si el técnico ya no está); para lo registrado por error sigue la anulación (RN-22) |
| D-59 | **Una sesión por pestaña** (pedido de la MSc, 23/11/2026): se puede tener al administrador en una pestaña y al técnico en otra. `apps/users/middleware.py` (`TabSessionMiddleware`, reemplaza a `SessionMiddleware`) lee la llave de la sesión de la cabecera `X-Session-Key` en lugar de la cookie `sessionid`, la devuelve en cada respuesta (vacía cuando la sesión terminó) y borra la cookie antigua. `apiClient` la guarda en `sessionStorage`, que es propio de cada pestaña. Todo lo demás sigue igual: sesión de Django en `django_session`, 8 horas, modo técnico (RN-24), CSRF, 401 al vencer (D-47) y límite de intentos (RN-25). Sin tablas nuevas. `apps/core/testing.py` da a las pruebas un cliente que se comporta como una pestaña. 2 pruebas del backend y 1 del frontend; verificado de punta a punta por el proxy de Vite con dos sesiones en el mismo navegador | Con la cookie, todas las pestañas del navegador comparten la sesión: entrar como técnico en una cambia también la otra. **Costo:** la llave ya no está en una cookie `httpOnly`, así que un código malicioso inyectado en la página (XSS) podría leerla; se mitiga porque React escapa todo lo que muestra y la aplicación no inserta HTML. Cerrar la pestaña obliga a volver a iniciar sesión, y una pestaña abierta desde un enlace de la aplicación hereda la sesión |
| D-60 | **Incidencias abiertas plegables** en el dashboard (pedido de la MSc, 23/11/2026): botón "Minimizar / Mostrar" junto al título; plegada, el título muestra cuántas hay. El navegador recuerda la elección (`localStorage`, solo una preferencia visual). `Table` acepta `titleAction` y `collapsed` | Con muchas incidencias abiertas, los grupos de riesgo quedaban muy abajo |
| D-61 | **Calendario del cierre limitado** (pedido de la MSc, 23/11/2026): el campo "Fecha y hora de cierre" tiene `min` = apertura y `max` = momento en que se abre el formulario, así que el calendario del navegador muestra en gris y no deja elegir los demás días. Debajo dice "Desde la apertura (dd/mm/aaaa hh:mm) hasta ahora". El backend ya lo validaba (RN-17). 1 prueba del frontend | Evita el error antes de enviar, en lugar de mostrarlo después |
| D-62 | **"¿Qué componente?" con "Otro"** (pedido de la MSc, 26/11/2026; aprobado por el autor): al elegir "Otro" aparece un campo de texto obligatorio (3 a 60 caracteres) que se guarda en la columna nueva `trx_incidents.component_other` (DBML v4.2). Con cualquier otro componente se guarda vacío. La API muestra el componente como "Otro: Proyector" (`Incident.component_label`) en la lista, el detalle, el dashboard y el historial del equipo. Reportes sigue agrupando todo como "Otro". Se mantiene D-24 (descripción de al menos 20 caracteres). 1 prueba del backend y 2 del frontend | Con D-24, el componente solo podía deducirse de la descripción. En un campo propio queda limpio y se puede mostrar sin mezclarlo con el texto |
| D-63 | **Recálculo al registrar una incidencia** (27/11/2026, aprobado por el autor; DBML v4.3, sin cambios de tablas): `create_incident` encola el recálculo con el disparador nuevo `INCIDENT_CREATED` (migración `risk/0003`). Además, el registro va dentro de `transaction.atomic`: sin ella, el candado `pg_advisory_xact_lock` de la numeración (RN-14) se soltaba al terminar la consulta y dos registros simultáneos podían chocar. Verificado de punta a punta: el equipo pasa de 0 a 1 incidencia en menos de 1 s y 8 registros simultáneos reciben números distintos. 1 prueba del backend | Un compañero registró una incidencia y la página del equipo seguía diciendo 0: "Incidencias" del riesgo actual es el valor del último cálculo, y registrar no recalculaba (solo cerrar, anular, el catálogo, un equipo nuevo o el recálculo cada 15 min). Las incidencias abiertas ya cuentan para el modelo, así que recalcular al registrar es lo coherente |

---

## 18. Pendientes y preguntas abiertas

- [x] **Método de autenticación** (fase 3). Resuelto en D-25: sesión de Django con cookie `httpOnly` y CSRF.
- [x] **Nombre de la restricción única de `hst_kmeans_centroids`** (D-26): el DBML se actualizó con el nombre corto.
- [x] **Riesgo mientras no exista K-Means** (D-31): se eligió B, el K-Means real.
- [x] **D-06** (sin Celery ni Redis): reemplazada por D-55; se implementaron Celery y Redis para cumplir el objetivo específico 3.
- [x] **Inventario del Bloque H:** descrito por el autor y cargado por `seed_demo` con un historial simulado (D-42).
- [x] Revisar que el CSV filtrado de Kaggle permita calcular las 3 variables: sí, 142 equipos con 2 o más incidencias (sección 10).
- [x] **Mínimo de equipos con historial** para dejar de usar el modelo de Kaggle: 30, configurable (D-33).
- [x] **Anular incidencia** en la interfaz (D-39).
- [x] **Eliminar equipo**: "Anular equipo" solo sin incidencias (RN-26, D-56).
- [x] **Pantalla de reportes** (D-40), sin cambios en la BD. Contenido aprobado por el tutor (17/11/2026).

---

## 19. Fuera de alcance

Se mencionan en Recomendaciones Futuras de la tesis, **no se programan**:

- Mantenimiento preventivo programado y ciclo de vida de los equipos.
- Importación masiva por CSV desde la interfaz.
- Exportación de reportes a PDF o Excel.
- Notificaciones por correo, Slack u otros medios.
- Integración con inventario institucional o directorio activo (LDAP).
- Predicción de fechas de falla (series de tiempo).
- Aplicación móvil y despliegue en la nube.
