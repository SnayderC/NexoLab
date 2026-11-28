# Lo que falta agregar al documento final de la tesis

> **Para quién es:** para quien edita "Grupo F - Documento de Caso Práctico Final (1).docx".
> **Qué se revisó:** ese archivo, completo, contra el sistema tal como está el 27/11/2026 (código, base de datos y
> pruebas).
> **Cómo usarlo:** seguir las secciones en orden; cada texto dice dónde va y está listo para pegar. Al final hay una
> lista para ir marcando.

---

## Resumen

El documento está bien redactado y lo que dice es correcto **para el sistema del 16/11/2026**. Desde entonces el
sistema cambió en cinco puntos que pidió la MSc y en una corrección encontrada en las pruebas, y el documento todavía
no los menciona:

| Cambio | Qué hace ahora el sistema | Decisión |
|---|---|---|
| El que abre cierra | Solo el técnico que registró la incidencia puede cerrarla; el administrador en modo técnico, cualquiera | RN-27, D-58 |
| Sesión por pestaña | Se puede tener al administrador en una pestaña y al técnico en otra del mismo navegador | D-59 |
| Incidencias abiertas plegables | En el dashboard, la sección se puede minimizar | D-60 |
| Calendario del cierre limitado | La fecha de cierre solo se puede elegir entre la apertura y el momento de cerrar | D-61 |
| "¿Qué componente?" con "Otro" | Al elegir "Otro" aparece un campo obligatorio para escribir cuál es; se muestra como "Otro: Proyector" | D-62 |
| Recálculo al registrar | Registrar una incidencia también recalcula el riesgo en segundo plano. Antes solo se hacía al cerrarla, y la página del equipo mostraba el conteo anterior (por ejemplo, 0 incidencias) hasta el cierre o el siguiente recálculo programado | D-63 |

Por eso cambian también las cifras de pruebas: de **130 a 140** (117 del backend y 23 del frontend).

Además, **ninguna de las correcciones de la revisión del 23/11 está aplicada** en este archivo (sección 5 de este
documento).

---

## 1. Cifras que hay que actualizar

Todas las pruebas se ejecutaron el 27/11/2026 y pasaron.

| Dónde | Dice ahora | Debe decir |
|---|---|---|
| Resumen | "se realizaron 130 pruebas automatizadas" | "se realizaron 140 pruebas automatizadas" |
| Abstract | "130 automated tests" | "140 automated tests" |
| 3.5 Seguimiento y control | "registra 111 pruebas automatizadas del backend y 19 del frontend" | "registra 117 pruebas automatizadas del backend y 23 del frontend" |
| 3.6 Estrategia de pruebas | "dispone de 111 pruebas automatizadas desarrolladas para el backend y 19 para el frontend" | "dispone de 117 … y 23 para el frontend" |
| 5.5.2, párrafo de la Tabla 47 | "del 16 de noviembre de 2026, las 111 pruebas del backend y las 19 del frontend" | "del 27 de noviembre de 2026, las 117 pruebas del backend y las 23 del frontend" |
| 5.5.2, texto y nota de la Figura 32 | "las 111 pruebas finalizaron … en 128,356 segundos" | "las 117 pruebas …" y el tiempo que salga en la captura nueva |
| 5.5.2, texto y nota de la Figura 33 | "las 19 pruebas distribuidas en cinco archivos … en 20,33 segundos" | "las 23 pruebas distribuidas en seis archivos …" y el tiempo de la captura nueva |
| Conclusiones (segundo objetivo) | "111 pruebas automatizadas en el backend y 19 en el frontend" | "117 pruebas automatizadas en el backend y 23 en el frontend" |

**Tabla 47** (Distribución de las pruebas automatizadas):

| Componente | Módulo evaluado | Pruebas | Resultado |
|---|---|---|---|
| Backend | Usuarios y autenticación | **30** (antes 28) | Cumple |
| Backend | Infraestructura y equipos | 26 | Cumple |
| Backend | Incidencias y reportes | **30** (antes 26) | Cumple |
| Backend | Modelo de riesgo K-Means | 27 | Cumple |
| Backend | Bitácora de auditoría | 4 | Cumple |
| Frontend | Componentes, formularios y comunicación con la API | **23** (antes 19) | Cumple |
| Total | | **140** | 140 satisfactorias |

**Figuras 32 y 33:** hay que tomar las capturas de nuevo, porque las actuales muestran 111 y 19.

```bash
docker compose exec backend python manage.py test apps     # Figura 32
cd frontend && npm test                                     # Figura 33
```

---

## 2. Capítulo 3: requisitos e historias de usuario

**Tabla 1 (RF01), "Observaciones / restricciones".** Reemplazar la primera oración ("La autenticación utiliza
sesiones de Django mediante cookies HttpOnly y protección CSRF.") por:

> La autenticación utiliza sesiones de Django con protección CSRF. La llave de la sesión se envía en una cabecera
> propia y se conserva en el almacenamiento de cada pestaña, de modo que dos pestañas del mismo navegador pueden
> mantener sesiones de usuarios diferentes.

**Tabla 6 (RF06), "Criterios de aceptación".** Agregar al final:

> CA08: al seleccionar «Otro» como componente afectado, solicitar que se especifique cuál es antes de guardar el
> registro.

**Tabla 6 (RF06), "Observaciones / restricciones".** Después de "…se requiere una descripción mínima de 20
caracteres." agregar:

> En ese caso, el nombre del componente también es obligatorio y admite entre 3 y 60 caracteres.

**Tabla 8 (RF08), "Actores relacionados".** Reemplazar por:

> Técnico de soporte que registró la incidencia, o administrador con el modo técnico activo.

**Tabla 8 (RF08), "Criterios de aceptación".** Agregar al final, después de CA07:

> CA08: permitir el cierre únicamente al técnico que registró la incidencia; el administrador con el modo técnico
> activo puede cerrarla cuando el técnico responsable no pueda hacerlo. CA09: limitar la selección de la fecha de
> cierre al período comprendido entre la apertura de la incidencia y el momento del cierre.

**Tabla 8 (RF08), "Observaciones / restricciones".** Reemplazar la última oración ("La fecha de cierre no puede ser
futura ni anterior a la fecha de apertura.") por:

> La fecha de cierre solo puede seleccionarse entre la fecha de apertura y el momento actual; el calendario
> deshabilita los días fuera de ese rango y el servidor vuelve a validarla. Por trazabilidad, quien registra la
> incidencia es responsable de cerrarla.

**Tabla 11 (RF11), "Criterios de aceptación".** Reemplazar CA02 ("encolar un nuevo cálculo después del cierre de
una incidencia.") por:

> CA02: encolar un nuevo cálculo después del registro y del cierre de una incidencia.

**Tabla 12 (RF12), "Criterios de aceptación".** Agregar al final, después de CA07:

> CA08: permitir mostrar u ocultar la sección de incidencias abiertas.

**Tabla 29 (HU05), "Criterios de aceptación".** Agregar al final, después de CA08:

> CA09: especificar el componente afectado cuando se seleccione la opción «Otro».

---

## 3. Capítulo 4: diseño

**4.1, "Procesamiento asíncrono con Celery y Redis".** Reemplazar "Cuando se cierra o anula una incidencia, o se
registra un nuevo equipo," por:

> Cuando se registra, cierra o anula una incidencia, o se registra un nuevo equipo,

**4.3 Diseño de base de datos, párrafo de trx_incidents.** Reemplazar "Cada incidencia se relaciona con un equipo, un
componente y un estado." por:

> Cada incidencia se relaciona con un equipo, un componente y un estado; cuando el componente es «Otro», el campo
> component_other almacena el nombre del componente indicado por el técnico.

**Figura del modelo entidad-relación y diagrama de clases.** Agregar el campo `component_other` a la tabla
`trx_incidents` (clase `Incident`). Siguen siendo **15 tablas y 20 relaciones**; no hay tablas nuevas.

---

## 4. Capítulo 5: desarrollo y pruebas

**5.2 "Formularios y validación de datos".**

1. Después de la explicación del Fragmento 3, a continuación de "…se exige una descripción más detallada, de al
   menos 20 caracteres.", agregar:

   > Además, aparece el campo «¿Qué componente?», donde el técnico escribe el nombre del componente afectado, por
   > ejemplo un proyector o una cámara web. Este campo es obligatorio cuando se elige «Otro» y desaparece si se
   > selecciona un componente de la lista; el servidor repite esta validación antes de guardar.

2. Después del párrafo que empieza "Para finalizar una incidencia se desarrolló un formulario…", agregar:

   > Para evitar errores en la fecha de cierre, el calendario solo permite seleccionar fechas comprendidas entre la
   > apertura de la incidencia y el momento en que se realiza el cierre; los demás días aparecen deshabilitados.

**Fragmento 3 (IncidentForm.tsx).** El código del documento es el anterior. Hay que copiarlo de nuevo desde
`frontend/src/features/incidents/components/IncidentForm.tsx` (función `buildIncidentSchema`): ahora tiene el campo
`component_other` y una segunda validación `.refine` para "Otro".

**5.2 "Navegación y presentación de funciones según el usuario".** Después del párrafo que empieza "Cuando el
administrador activa el modo técnico…", agregar:

> Con el fin de mantener la trazabilidad de las atenciones, la opción de cerrar una incidencia solo se presenta al
> técnico que la registró. El administrador, con el modo técnico activo, puede cerrar cualquier incidencia cuando el
> técnico responsable no pueda hacerlo.

**5.2 "Pantallas e interacción con el aplicativo".** Al final del primer párrafo (el que empieza "La pantalla de
inicio de sesión permite acceder…"), antes de la Figura 18, agregar:

> La sección de incidencias abiertas puede minimizarse para dar más espacio a los grupos de riesgo; en ese caso, su
> título indica cuántas incidencias abiertas hay.

**Fragmento 6 (apiClient.ts).** El código cambió: ahora envía la cabecera `X-Session-Key` y guarda la llave que
devuelve el servidor. Hay que copiarlo de nuevo desde `frontend/src/lib/apiClient.ts`. Al final de su explicación
(el párrafo que empieza "La función apiRequest centraliza…"), agregar:

> Además, incorpora en cada solicitud la llave de la sesión de la pestaña y actualiza la que devuelve el servidor,
> eliminándola cuando la sesión finaliza.

**Fragmento 7 (IncidentCloseView).** Agregar estas líneas al código, después de la comprobación de `is_final`
(o copiar de nuevo la clase desde `backend/apps/incidents/views.py`):

```python
if not request.user.is_admin and incident.reported_by_id != request.user.id:
    return Response({'detail': NOT_REPORTER, 'code': 'not_reporter'}, status=status.HTTP_403_FORBIDDEN)
```

Y después de su explicación (el párrafo que empieza "El controlador IncidentCloseView procesa…"), agregar:

> Antes de validar los datos, el controlador comprueba que el técnico que solicita el cierre sea quien registró la
> incidencia. Si no lo es, devuelve una respuesta HTTP 403 con el mensaje «Solo el técnico que registró la
> incidencia puede cerrarla».

**5.3 "Autenticación, sesiones y permisos".** Después del primer párrafo (el que empieza "La autenticación de NexoLab
se implementó…"), agregar:

> Para permitir que un mismo navegador mantenga sesiones de usuarios distintos en pestañas diferentes, por ejemplo
> un administrador y un técnico, la llave de la sesión no se envía en una cookie, que es común a todas las pestañas,
> sino en la cabecera X-Session-Key. El frontend la conserva en sessionStorage, un almacenamiento independiente para
> cada pestaña. La sesión continúa administrándose en el servidor con su duración de ocho horas, el modo técnico y
> la protección CSRF.

**5.3 "Procesamiento en segundo plano y auditoría".** Reemplazar "Cuando se cierra o anula una incidencia, o se
registra un equipo," por:

> Cuando se registra, cierra o anula una incidencia, o se registra un equipo,

Y al final de ese párrafo agregar:

> El recálculo posterior al registro permite que el historial del equipo refleje de inmediato la nueva incidencia,
> ya que las incidencias abiertas también forman parte de las variables del modelo.

**Tabla 48 (casos de prueba).** El último caso del documento es el CP43. Agregar:

| Funcionalidad probada | Entrada o acción | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|
| CP44. Cierre por el responsable | Un técnico intenta cerrar una incidencia registrada por otro | Rechazar el cierre | La API responde 403 y la interfaz solo muestra «Ver» | Cumple |
| CP45. Sesiones en pestañas | Iniciar sesión como administrador en una pestaña y como técnico en otra | Mantener ambas sesiones | Cada pestaña conserva su usuario; cerrar una no cierra la otra | Cumple |
| CP46. Fecha de cierre | Abrir el calendario del cierre | Bloquear fechas anteriores a la apertura y posteriores al cierre | Los días fuera del rango aparecen deshabilitados | Cumple |
| CP47. Componente «Otro» | Registrar una incidencia con «Otro» sin especificar el componente, y luego escribiendo «Proyector» | Rechazar el primer registro y guardar el segundo | Se muestra «Escribe qué componente está afectado»; luego la incidencia aparece como «Otro: Proyector» | Cumple |
| CP48. Riesgo al registrar | Registrar una incidencia en un equipo sin incidencias y consultar su historial | Mostrar la nueva incidencia en el riesgo actual del equipo | El historial muestra 1 incidencia menos de un segundo después del registro | Cumple |

**Capturas nuevas sugeridas** (pueden ir en 5.2 o en anexos):
- El dashboard con la sección de incidencias abiertas minimizada.
- El calendario del cierre con los días fuera del rango en gris.
- Dos pestañas abiertas con usuarios distintos.
- El formulario de registro con "Otro" elegido y el campo "¿Qué componente?" lleno.

---

## 5. Correcciones de la revisión del 23/11 que siguen sin aplicar

El detalle y los textos están en [REVISION_DEL_DOCUMENTO_FINAL.md](REVISION_DEL_DOCUMENTO_FINAL.md), secciones 1 a 6.
En este archivo comprobé que siguen así:

- **Referencias a figuras corridas en uno** (sección 1 de esa revisión). Dicen Figura 27, 28, 29, 30 y 31 donde
  debería decir 28, 29, 30, 31 y 32. Están en "Flujo de peticiones", "Puesta en marcha", "Comprobación mediante el
  flujo de uso" y "Resultados de las pruebas automatizadas".
- **Erratas:** "junto coxn" (Tabla 21, RNF04) y "Explicacion" (Fragmento 8).
- **Textos fuera de lugar:** Figuras 9 y 10, Fragmentos 4 y 5, y otros (sección 3 de esa revisión).
- **Referencias bibliográficas:** "Alonso Jimenez" sin tilde en la lista y "Docker Inc." escrito de dos formas.
- **Fragmento 16:** la explicación dice que `changeOrigin: false` conserva el "encabezado de origen"; es el
  encabezado **Host**.
- **Anexo 8.B:** sigue diciendo "POR COMPLETAR".
- **Usabilidad (RNF06, CP33):** sigue pendiente de aplicar.

---

## Lista de verificación

- [ ] Cifras de pruebas: Resumen, Abstract, 3.5, 3.6, 5.5.2 y Conclusiones (sección 1)
- [ ] Tabla 47 con 140 pruebas (sección 1)
- [ ] Capturas nuevas de las Figuras 32 y 33 (sección 1)
- [ ] RF01, RF06, RF08, RF11 y RF12; HU05 (sección 2)
- [ ] Párrafo de Celery en 4.1, párrafo de trx_incidents, diagrama entidad-relación y diagrama de clases (sección 3)
- [ ] Textos de 5.2 y 5.3 (sección 4)
- [ ] Fragmentos 3, 6 y 7 actualizados (sección 4)
- [ ] CP44 a CP48 en la Tabla 48 (sección 4)
- [ ] Capturas nuevas de las funciones agregadas (sección 4)
- [ ] Correcciones pendientes de la revisión del 23/11 (sección 5)
- [ ] Al terminar, en Word: clic derecho sobre los índices → Actualizar campos
