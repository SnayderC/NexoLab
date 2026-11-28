# Guía de sustentación de NexoLab

> **Para quién es:** para Jostyn y Joan, para preparar la sustentación y mostrársela al tutor.
> **Qué es:** el orden de la exposición que pidió el tutor, con lo que va en cada diapositiva, lo que se dice y las
> preguntas que pueden hacer en esa parte. Todo coincide con el documento final de la tesis y con el sistema.
> **Complementos:** [GUION_DEMOSTRACION.md](GUION_DEMOSTRACION.md) (la demo paso a paso),
> [DEFENSA_DE_LA_TESIS.md](DEFENSA_DE_LA_TESIS.md) (cómo explicar el modelo y más preguntas difíciles) y
> [RECORRIDO_DE_NEXOLAB.md](RECORRIDO_DE_NEXOLAB.md) (cada pantalla en detalle).

---

## Orden y tiempos

Unos 20 minutos de exposición. Ajusten los tiempos a lo que indique la plantilla oficial cuando la entreguen.

| # | Parte | Min. | Quién (a definir) |
|---|---|---|---|
| 1 | Introducción: el problema | 2 | |
| 2 | Objetivos | 1,5 | |
| 3 | Línea de investigación | 0,5 | |
| 4 | Metodología | 1,5 | |
| 5 | Requerimientos | 2 | |
| 6 | Arquitectura | 2 | |
| 7 | Patrones aplicados | 2 | |
| 8 | Tecnologías | 1 | |
| 9 | Demostración del aplicativo | 6 | |
| 10 | Conclusiones | 1,5 | |

**Sugerencia de reparto:** uno expone las partes 1 a 5 y el otro las partes 6 a 8. En la demo, uno maneja el
computador y el otro narra. Las conclusiones las cierran entre los dos. Así cada uno defiende una mitad y el tribunal
ve que los dos dominan el proyecto.

---

## 1. Introducción: el problema (2 min)

**En la diapositiva:**
- Título: "NexoLab: gestión de incidencias con clustering de riesgo de equipos para el Bloque H".
- El proceso de antes en 4 pasos: falla → aviso en la oficina → atención en el laboratorio → **no queda registro**.
- Tres consecuencias: se repite trabajo, no se ven los equipos que fallan una y otra vez, no hay datos para decidir.

**Qué decir:**
> "Durante nuestras pasantías en los laboratorios del Bloque H vimos que, cuando una computadora fallaba, se reparaba
> en el momento pero no quedaba ningún registro. Solo se dejaba constancia cuando el equipo se enviaba a reparación,
> y era un correo. Eso tenía tres consecuencias: cuando la misma PC volvía a fallar, el técnico empezaba de cero; no se
> sabía qué equipos fallaban una y otra vez; y el coordinador no tenía datos para decidir qué revisar o reemplazar.
> NexoLab nace para que esa información no se pierda y, además, para aprovecharla."

**Si preguntan "¿cómo saben que era un problema real?":** "Lo vivimos durante dos meses como ayudantes de soporte. Los
referentes de Serrano Preciado et al. (2024) y Pérez Romero y Mendoza Callupe (2024) describen la misma situación en
otras instituciones."

---

## 2. Objetivos (1,5 min)

**En la diapositiva** (versión corta; el texto completo está en la tesis):

- **General:** desarrollar una aplicación web que centralice el registro y seguimiento de incidencias de los
  laboratorios del Bloque H e incorpore K-Means (k = 3) para clasificar los equipos según los patrones de fallas de su
  historial, facilitando la priorización de las revisiones.
- **Específico 1:** analizar el proceso actual y diseñar la base de datos en PostgreSQL.
- **Específico 2:** desarrollar los módulos de gestión de incidencias con React, TypeScript y Django REST Framework.
- **Específico 3:** implementar K-Means con scikit-learn, procesarlo en segundo plano con Celery y Redis cada 15
  minutos, y mostrar los resultados en un panel visual.

**Qué decir:** leer el general completo y los específicos solo por su título. En las conclusiones se vuelve a cada uno
para decir cómo se cumplió: **conviene que la diapositiva de conclusiones repita estos tres títulos**.

---

## 3. Línea de investigación (0,5 min)

> ⚠️ **Completar antes de exponer.** El documento final no menciona la línea de investigación. Pregunten al tutor cuál
> es la línea de la carrera en la que se inscribe el proyecto (y la sublínea, si la hay) y escríbanla igual en la
> diapositiva y en la tesis. No la inventen: es un dato institucional y el tribunal lo puede verificar.

**En la diapositiva:** la línea y, si aplica, la sublínea, tal como las da la UNEMI.

**Qué decir:**
> "El proyecto se inscribe en la línea [nombre], porque aplica el desarrollo de software y el aprendizaje automático a
> un problema de gestión de servicios tecnológicos de la propia universidad."

---

## 4. Metodología (1,5 min)

**En la diapositiva:**
- Kanban, con cuatro columnas: Por hacer → En curso → En revisión → Finalizado.
- Límite de 2 tareas en curso (un equipo de dos personas).
- 8 semanas, de la semana 0 (arquitectura) a la 7 (validación).
- Seguimiento con revisiones semanales y el historial de Git.

**Qué decir:**
> "Elegimos Kanban porque somos dos personas y Scrum nos habría obligado a roles y ceremonias que no aportaban. Kanban
> nos permitió ver el trabajo, limitar las tareas en curso a dos y avanzar por entregables semanales durante ocho
> semanas. Primero construimos las interfaces siguiendo el prototipo de Figma, después el backend y al final la
> integración y las pruebas."

**Si preguntan "¿dónde está el tablero?":** respondan con lo que realmente usaron. Si no tuvieron un tablero digital,
digan que el seguimiento quedó en el historial de commits de Git y en la bitácora de decisiones del proyecto; no
afirmen que existe un tablero que no puedan mostrar.

---

## 5. Requerimientos (2 min)

**En la diapositiva:** los números y los grupos, no las fichas.

| Tipo | Cantidad | Ejemplos |
|---|---|---|
| Requisitos de usuario | 11 (RU01–RU11) | Registrar incidencias, consultar niveles de riesgo, consultar la bitácora |
| Requisitos funcionales | 17 (RF01–RF17) | Registro y cierre de incidencias, K-Means, panel de riesgo, modo técnico, reportes, bitácora |
| Requisitos no funcionales | 7 (RNF01–RNF07) | Seguridad, integridad, rendimiento, trazabilidad, entorno reproducible, usabilidad, procesamiento asíncrono |
| Historias de usuario | 14 (HU01–HU14) | |
| Casos de prueba | 43 en la tesis (CP01–CP43) | Más los CP44–CP47 de los últimos cambios |

**Qué decir:**
> "Partimos de las necesidades del personal técnico y de los coordinadores y las organizamos en 11 requisitos de
> usuario, 17 funcionales y 7 no funcionales. Cada requisito funcional tiene criterios de aceptación verificables y
> está ligado a una historia de usuario y a casos de prueba en una matriz de trazabilidad. Los no funcionales tienen
> una métrica: por ejemplo, el rendimiento exige que el 95 % de las solicitudes responda en menos de 3 segundos."

**Conviene destacar los tres RNF que se midieron:**
- **RNF03 (rendimiento):** el 100 % de las solicitudes respondió en menos de 3 s con 10 y con 30 usuarios a la vez.
- **RNF07 (asíncrono):** el cierre de una incidencia responde sin esperar al modelo; K-Means corre en segundo plano.
- **RNF06 (usabilidad):** decir con honestidad si ya se aplicó la prueba con 5 participantes o si está pendiente.

---

## 6. Arquitectura (2 min)

**En la diapositiva:** un diagrama como este (pueden usar la figura de arquitectura de la tesis):

```
Navegador ──► Frontend (React + TypeScript, Vite)
                  │  HTTP/JSON  /api/v1  (sesión + CSRF)
                  ▼
              Backend (Django + DRF) ──► PostgreSQL 17
              vista → serializador → servicio → modelo
                  │ encola
                  ▼
              Redis (cola) ──► Worker de Celery (K-Means)
                               ▲
                     Celery Beat (cada 15 min)

Todo en Docker Compose: 6 contenedores.
```

**Qué decir:**
> "Es una arquitectura cliente-servidor con una API REST. El backend es un monolito modular: un solo servicio,
> organizado en módulos de usuarios, infraestructura, incidencias, riesgo y uno común. Dentro de cada módulo hay
> capas: la vista recibe la petición y revisa permisos, el serializador valida, el servicio aplica las reglas de
> negocio y el modelo accede a la base. El cálculo de K-Means no bloquea al usuario: se encola en Redis y lo ejecuta
> un worker de Celery; Celery Beat lo programa cada 15 minutos. Todo se levanta con un comando en Docker Compose."

**Si preguntan "¿por qué no microservicios?":** "Para el volumen de un bloque de laboratorios, un monolito modular es
más simple de desarrollar, probar y desplegar. Carvalho et al. (2025) lo recomiendan cuando las responsabilidades
están bien separadas, y la API permitiría separar módulos más adelante si hiciera falta."

---

## 7. Patrones aplicados (2 min)

> ⚠️ **El documento final no tiene una sección de patrones.** Si la diapositiva oficial la pide, conviene agregar un
> apartado corto en el capítulo 4 (Diseño) con esta misma tabla. Todos los patrones están en el código; la columna
> "Dónde" sirve para responder si el tribunal pregunta.

**Patrones de arquitectura:**

| Patrón | Para qué se usó | Dónde |
|---|---|---|
| Cliente-servidor con API REST | Separar la interfaz de las reglas de negocio | `frontend/` ↔ `backend/` por `/api/v1` |
| Monolito modular | Un solo servicio organizado por módulos de negocio | `backend/apps/` (users, infrastructure, incidents, risk, core) |
| Arquitectura en capas | Cada capa con una responsabilidad: vista, serializador, servicio, modelo | `views.py` → `serializers.py` → `services.py` → `models.py` |
| Productor–consumidor (cola de tareas) | El backend encola el cálculo y el worker lo procesa aparte | `apps/risk/tasks.py`, Redis y Celery |

**Patrones de diseño en el backend:**

| Patrón | Para qué se usó | Dónde |
|---|---|---|
| Capa de servicios (Service Layer) | Las reglas de negocio no están en las vistas: cerrar, anular, recalcular | `apps/*/services.py` (por ejemplo, `close_incident`) |
| Selectores / consultas reutilizables | Las consultas que usan varias pantallas están en un solo lugar | `apps/risk/selectors.py`, `apps/infrastructure/selectors.py` |
| DTO y validación (serializadores) | Validar y transformar los datos de entrada antes de tocar la base | `apps/*/serializers.py` |
| Estrategia | Elegir el modelo de cada ejecución: entrenar con Kaggle, con datos propios o clasificar con el modelo guardado | `_build_model` en `apps/risk/services.py` |
| Políticas de permisos | Cada regla de acceso es una clase que se aplica a las vistas | `apps/users/permissions.py` (`IsAdmin`, `CanOperateIncidents`) |
| Middleware | La sesión viaja en una cabecera propia, una por pestaña | `apps/users/middleware.py` (`TabSessionMiddleware`) |
| Clase base común | Todas las tablas heredan los campos de control | `BaseModel` en `apps/core/models.py` |
| Borrado lógico (soft delete) | Anular no borra: conserva el historial | campo `is_active` en todas las tablas |
| Registro de auditoría (Audit Log) | Guardar quién cambió qué y qué cambió | `apps/core/audit.py`, tabla `hst_audit_logs` |
| Transacción atómica (Unit of Work) | Cerrar una incidencia y retirar el equipo: o se hacen los dos o ninguno | `transaction.atomic()` en `close_incident` |
| Exclusión mutua (candado) | Que dos números de incidencia o dos cálculos no se crucen | `pg_advisory_xact_lock` en los servicios de incidencias y riesgo |
| Ejecutar después de confirmar | El cálculo se encola solo si el cierre se guardó | `transaction.on_commit` en `apps/risk/tasks.py` |
| Degradación controlada | Si Redis no responde, el cálculo se hace en el momento | `schedule_recalculation` en `apps/risk/tasks.py` |

**Patrones en el frontend:**

| Patrón | Para qué se usó | Dónde |
|---|---|---|
| Organización por funcionalidad (feature folders) | Cada módulo junta sus pantallas, componentes y llamadas a la API | `src/features/<módulo>/` |
| Proveedor de contexto (Provider) | Compartir la sesión y los mensajes en toda la aplicación | `AuthContext`, `ToastContext` |
| Hooks personalizados | Reutilizar la lógica de datos y permisos | `useCurrentUser`, `useDashboard`, `useIncidents` |
| Cliente de API centralizado | Un solo lugar para enviar peticiones, CSRF, sesión y errores | `src/lib/apiClient.ts` y los `api.ts` de cada módulo |
| Guardas de ruta | Proteger pantallas según sesión, rol y modo | `RequireAuth`, `RequireAdmin`, `RequireTechnicianWork` |
| Componentes reutilizables | Botones, tablas, modales y formularios con un solo estilo | `src/components/ui/` |

**Qué decir** (no lean la tabla entera; elijan cuatro o cinco):
> "En la arquitectura aplicamos cliente-servidor, monolito modular y capas. En el backend destacamos la capa de
> servicios, donde están todas las reglas de negocio; el patrón Estrategia, que decide de qué datos aprende K-Means en
> cada ejecución; las transacciones atómicas, para que un cierre y el retiro de un equipo se hagan juntos o no se
> hagan; y la cola de tareas, para que el técnico nunca espere al modelo. En el frontend, organizamos por
> funcionalidad, con un cliente de API central y guardas que protegen las pantallas según el rol."

---

## 8. Tecnologías (1 min)

**En la diapositiva:** los logos en tres columnas, con la versión.

| Frontend | Backend | Datos y entorno |
|---|---|---|
| React 19 | Python 3.14 | PostgreSQL 17 |
| TypeScript 6 | Django 5.2 LTS | Redis 7 |
| Vite 8 | Django REST Framework 3.18 | Docker Compose |
| Tailwind CSS 4 | scikit-learn 1.8 y NumPy 2.5 | Git y GitHub |
| React Router, TanStack Query, React Hook Form + Zod | Celery 5.6 | Figma, VS Code |
| Vitest y Testing Library | Pruebas de Django | |

**Qué decir:** una frase por columna, con el motivo:
> "React con TypeScript para una interfaz por componentes con tipos verificados; Django por su madurez, su soporte de
> largo plazo y porque Python es el lenguaje natural de scikit-learn; PostgreSQL por sus transacciones; y Docker
> Compose para que todo arranque igual en cualquier computador."

---

## 9. Demostración del aplicativo (6 min)

Sigan [GUION_DEMOSTRACION.md](GUION_DEMOSTRACION.md). Versión corta para 6 minutos:

| Min. | Qué mostrar | Qué decir |
|---|---|---|
| 0–1 | Login con contraseña incorrecta y luego como **Carlos** (técnico) | "El mensaje no revela si el correo existe. Cada rol ve solo su menú." |
| 1–2 | **Dashboard**: indicadores, incidencias abiertas, columnas de riesgo; filtrar por H107 | "Arriba lo urgente; debajo, los equipos agrupados por K-Means: revisar hoy, esta semana o monitoreo normal." |
| 2–3,5 | **Registrar** una incidencia (H101-PC-05, Monitor) y **cerrarla** con "Resuelto" | "El número y el responsable los pone el sistema. Al cerrar, el tiempo de atención se calcula solo y el riesgo se recalcula en segundo plano." |
| 3,5–4,5 | **Historial** de H107-PC-08 | "Pasó de riesgo bajo a alto: el sistema detectó que empezó a fallar seguido." |
| 4,5–5,5 | Entrar como **Andrea**: "Recalcular ahora", administración y **bitácora** | "Cada cambio administrativo queda registrado: quién, cuándo y qué cambió." |
| 5,5–6 | **Reportes** del periodo | "Qué laboratorio y qué componente fallan más, y los 10 equipos con más incidencias." |

**Antes de exponer, en el equipo donde van a presentar:**

1. Encender el equipo y esperar a que se monte el disco del proyecto.
2. Levantar el sistema: `docker compose --profile app up -d`.
3. Revisar que los 6 contenedores digan "Up": `docker compose --profile app ps`. Si el worker o Beat dicen
   "Restarting", ejecutar `docker compose --profile app up -d --force-recreate worker beat`.
4. Dejar los datos como nuevos: `docker compose exec backend python manage.py seed_demo --reset`.
5. Abrir http://localhost:5173 sin iniciar sesión y tener a mano la contraseña de demostración.
6. **Plan B:** tener capturas o un video corto del recorrido por si algo falla.

---

## 10. Conclusiones (1,5 min)

**En la diapositiva:** una conclusión por objetivo, más una general.

| Objetivo | Conclusión |
|---|---|
| 1. Análisis y base de datos | Base de datos en PostgreSQL con 15 tablas y 20 relaciones, que conserva los antecedentes de cada equipo |
| 2. Módulos de gestión | Registro, consulta y cierre de incidencias, administración, reportes y bitácora, validados con 140 pruebas automáticas y con el 100 % de las respuestas en menos de 3 s con 10 y 30 usuarios |
| 3. Clustering y panel | K-Means con k = 3 (silueta de 0,522 con Kaggle y 0,395 con los datos de demostración), en segundo plano con Celery y Redis cada 15 minutos |
| General | Es posible reunir en una sola herramienta la gestión de incidencias y el análisis de fallas, sin sensores, a partir del registro que el técnico ya hace |

**Qué decir:**
> "Cumplimos los tres objetivos. Pero somos honestos con el límite: los datos de la demostración son simulados, así
> que el beneficio real en los laboratorios hay que comprobarlo con una prueba piloto. Esa es nuestra primera
> recomendación, junto con repetir el análisis de k cuando haya más historial real y preparar un entorno seguro, con
> HTTPS y respaldos, si la universidad decide usarlo."

**Frase de cierre:**
> "NexoLab convierte cada reparación en información, y esa información le dice al técnico dónde mirar primero."

> **Ojo con las cifras:** la tesis todavía dice 130 pruebas (111 + 19). Si ya actualizaron el documento con
> [AGREGAR_A_LA_TESIS.md](AGREGAR_A_LA_TESIS.md), digan 140; si no, actualícenlo antes, porque el tribunal compara la
> diapositiva con el documento.

---

## Preguntas probables por parte

| Parte | Pregunta | Respuesta corta |
|---|---|---|
| Objetivos | ¿Por qué k = 3? | "Lo comprobamos con el método del codo y la silueta para k de 2 a 8: k = 4 mejora apenas (0,536 frente a 0,522) y deja un grupo de solo 6 equipos. Además, tres niveles se traducen directo en tres acciones." |
| Metodología | ¿Por qué no Scrum? | "Somos dos personas; Kanban nos dio seguimiento sin roles ni ceremonias que no aportaban." |
| Requerimientos | ¿Cómo comprobaron los RNF? | "Con métricas: pruebas de seguridad e integridad automáticas, medición de rendimiento con 10 y 30 usuarios, y registros de Celery para el procesamiento asíncrono." |
| Arquitectura | ¿Qué pasa si se cae Redis? | "El sistema lo detecta en unos 3 segundos y calcula en el momento; no se pierde ningún recálculo." |
| Patrones | ¿Dónde están las reglas de negocio? | "En la capa de servicios (`services.py`) y se repiten en el servidor aunque la pantalla también las valide." |
| Tecnologías | ¿Por qué sesión y no JWT? | "La cookie de sesión no la puede leer ningún script y al cerrar sesión el acceso se corta de inmediato. JWT conviene en apps móviles o con varios servidores." |
| Demo | ¿Los datos son reales? | "El inventario sigue la estructura real del Bloque H; las incidencias son simuladas con una semilla fija. Lo decimos en la tesis." |
| Conclusiones | ¿El modelo predice fallas? | "No. Prioriza los equipos que más fallan; no predice fechas." |
| General | ¿Qué hizo cada uno? | Acordarlo antes y responder con lo que realmente hizo cada uno. |

---

## Lista para la noche anterior

- [ ] Preguntar al tutor la **línea de investigación** y escribirla en la diapositiva y en la tesis
- [ ] Decidir si se agrega a la tesis el apartado de **patrones aplicados** (sección 7)
- [ ] Repartir las partes entre los dos y ensayar con cronómetro
- [ ] Ensayar la demo de 6 minutos al menos una vez en el equipo donde van a presentar
- [ ] Preparar capturas o un video como plan B
- [ ] Confirmar que las cifras de la diapositiva coinciden con las de la tesis
