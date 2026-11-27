# Revisión del documento final de la tesis

> **Para quién es:** para Joan, que redacta el documento "Grupo F - Documento de Caso Práctico Final.docx".
> **Qué es:** lo que falta corregir o completar, comparando el documento con el sistema real (código, base de datos,
> configuración y pruebas). Revisión del 23/11/2026.

---

## Resumen

El documento está bien hecho y concuerda con el sistema. No se encontró ningún dato técnico falso:

- Las versiones de todas las tecnologías coinciden con las instaladas (Python 3.14, Django 5.2, DRF 3.18,
  TypeScript 6, React 19, Vite 8, Tailwind 4, React Router 8, Vitest 5, jsdom 31, ESLint 10, scikit-learn 1.8,
  NumPy 2.5, Celery 5.6, Redis 7, PostgreSQL 17, Node 22).
- Los 16 fragmentos de código son copia fiel del código y su "Origen" es correcto.
- Las cifras son correctas: 15 tablas y 20 relaciones, puertos y contenedores (Tabla 46), 130 pruebas (111 del backend
  y 19 del frontend, Tabla 47), rendimiento (Tabla 49), silueta 0,522 (Kaggle) y 0,395 (datos propios).
- El resumen tiene 146 palabras (límite de 150).

Lo que falta son **referencias a figuras mal numeradas, erratas, textos fuera de su lugar y dos pendientes**.

---

## 1. Referencias a figuras mal numeradas (prioridad alta)

En el capítulo de Desarrollo, el texto nombra la figura anterior a la correcta. El lector vería una imagen que no
corresponde.

| Sección | El texto dice | Debe decir |
|---|---|---|
| Flujo de peticiones y respuestas | "Este proceso se representa en la Figura 27." | Figura 28 |
| Puesta en marcha del prototipo | "La Figura 28 presenta esta comprobación" | Figura 29 |
| Mismo párrafo (respuesta 200 OK) | "Como se observa en la Figura 29" | Figura 30 |
| Comprobación mediante el flujo de uso | "La Figura 30 muestra los registros" | Figura 31 |
| Resultados de las pruebas automatizadas | "Como se muestra en la Figura 31" | Figura 32 |

La referencia a la Figura 33 (pruebas del frontend) sí está bien.

**Consejo:** usar referencias cruzadas de Word (Insertar → Referencia cruzada → Figura) para que el número se
actualice solo si se agrega o quita una figura.

---

## 2. Erratas

| Dónde | Dice | Debe decir |
|---|---|---|
| Tabla 21, RNF04, "Evidencia prevista" | "junto coxn los resultados" | "junto con los resultados" |
| Explicación del Fragmento 8 | "Explicacion" | "Explicación" |
| Títulos de las Tablas 15, 16 y 35 a 38 | "Tabla 15Ficha…" (sin espacio) | "Tabla 15 Ficha…" |

---

## 3. Textos que quedaron fuera de su lugar

Seguramente son cuadros de texto o imágenes que se movieron al maquetar. Hay que revisarlos en Word:

- **Figura 9 y Figura 10:** la explicación de la Figura 9 aparece después del título de la Figura 10.
- **Fragmentos 4 y 5:** el título "Explicación" del Fragmento 4 quedó vacío, y su texto (el que empieza "La función
  useCurrentUser obtiene…") quedó debajo del código del Fragmento 5.
- **Fragmentos 2, 8, 14 y 15:** un párrafo normal quedó pegado al título del fragmento o entre el título y el
  código. Por ejemplo, en el Fragmento 2 el párrafo "Para presentar la clasificación de los equipos se establecieron
  tres colores…" va antes del fragmento, no dentro.
- **Figuras 26 y 27:** la nota de la Figura 26 (bitácora) quedó debajo del título de la Figura 27 (tablet).
- **Figura 20:** el párrafo "Desde el módulo de incidencias es posible consultar…" quedó pegado al título de la figura.
- **Tabla 48:** el caso CP13 aparece después de CP17. Conviene ordenar los casos por número.

---

## 4. Referencias bibliográficas

| Problema | Corrección |
|---|---|
| En el texto: "Alonso Jiménez (2022)"; en la lista: "Alonso Jimenez, J. H." | Poner la tilde en la lista: "Alonso Jiménez, J. H." |
| En el texto: "Docker, Inc. (s. f.)"; en la lista: "Docker Inc." | Usar la misma forma en ambos (APA: "Docker, Inc.") |
| "Celery Project (2026)" cita la documentación de Celery 5.7, pero el sistema usa la 5.6 | Opcional: citar la misma página de la documentación de la 5.6 |

---

## 5. Precisiones técnicas

**Fragmento 16 (proxy de Vite).** La explicación dice que `changeOrigin: false` "conserva el encabezado de origen".
En realidad conserva el encabezado **Host**. Texto sugerido:

> La propiedad changeOrigin: false conserva el encabezado Host de la solicitud, de modo que Django la reconoce como
> proveniente del mismo origen que la interfaz y la validación CSRF funciona correctamente.

**Límite de intentos de inicio de sesión.** El documento dice que cuenta los intentos por "mismo correo y dirección
IP". Es correcto según el código. Solo hay que saber que, como todas las peticiones pasan por el proxy de Vite, en la
práctica el bloqueo actúa por correo. No hace falta cambiar el texto.

---

## 6. Pendientes por completar

1. **Evaluación de usabilidad (RNF06, CP33).** Falta aplicarla con los cinco participantes. La ficha está en
   `docs/evidencias/ficha_usabilidad.md`. Después hay que poner los resultados (puntaje SUS) en el capítulo de
   resultados y actualizar la frase de las conclusiones que dice que está pendiente.
2. **Anexo 8.B "Formato de tutorías firmado".** Dice "POR COMPLETAR".
3. **Notas de las Figuras 34 y 35 (tutorías).** Dicen solo "Elaboración propia". Conviene agregar la fecha de cada
   reunión.

---

## 7. Evidencias que se pueden anexar

Están en `docs/evidencias/` y respaldan lo que dice el documento:

| Archivo | Para qué sirve |
|---|---|
| `rendimiento_10_usuarios.md`, `rendimiento_30_usuarios.md` | Respaldo de la Tabla 49 (RNF03) |
| `analisis_k.md`, `codo_kaggle.svg`, `codo_propios.svg`, `silueta.svg` | Respaldo de la elección de k = 3 (método del codo y silueta) |
| `ficha_usabilidad.md` | Instrumento de la prueba de usabilidad (RNF06) |

---

## 8. Cambios pedidos por la MSc de la materia (23/11/2026)

Después de la presentación, la MSc pidió cuatro cambios. Ya están hechos en el sistema. La tesis tiene que
reflejarlos; abajo están los textos listos para pegar.

| Pedido | Qué se hizo | Decisión |
|---|---|---|
| Incidencias abiertas plegables en el dashboard | Botón "Minimizar / Mostrar"; plegada, el título dice cuántas hay | D-60 |
| El técnico que abre la incidencia es quien la cierra | Regla nueva RN-27. El administrador en modo técnico puede cerrar cualquiera, para los casos en que el técnico no puede | D-58 |
| Fecha de cierre solo entre la apertura y el momento de cerrar, con los demás días bloqueados | El calendario muestra en gris y no deja elegir los días fuera de ese rango | D-61 |
| Dos sesiones a la vez en dos pestañas (administrador y técnico) | Cada pestaña tiene su propia sesión | D-59 |

### 8.1 Cifras que cambian

Las pruebas automáticas pasaron de 130 a **136: 115 del backend y 21 del frontend** (ejecución del 23/11/2026, todas
correctas). Hay que actualizar:

- **Tabla 47:** Usuarios y autenticación **30**; Incidencias y reportes **28**; Frontend **21**; Total **136**.
- **Los párrafos que dicen "111 pruebas del backend y 19 del frontend":** en la sección de seguimiento, en la de
  pruebas, en el texto de las Figuras 32 y 33 y en las conclusiones (segundo objetivo).
- **Figuras 32 y 33:** hay que tomar las capturas de nuevo. Comandos:
  `docker compose exec backend python manage.py test apps` y, dentro de `frontend/`, `npm test`.

### 8.2 Textos de reemplazo

**Tabla 8 (RF08), "Actores relacionados".** Reemplazar por:

> Técnico de soporte que registró la incidencia, o administrador con el modo técnico activo.

**Tabla 8 (RF08), "Criterios de aceptación".** Agregar al final:

> CA08: permitir el cierre únicamente al técnico que registró la incidencia; el administrador con el modo técnico
> activo puede cerrarla cuando el técnico responsable no pueda hacerlo. CA09: limitar la selección de la fecha de
> cierre al período comprendido entre la apertura de la incidencia y el momento del cierre.

**Tabla 8 (RF08), "Observaciones / restricciones".** Reemplazar la última oración por:

> La fecha de cierre solo puede seleccionarse entre la fecha de apertura y el momento actual; el calendario
> deshabilita los días fuera de ese rango y el servidor vuelve a validarla. Por trazabilidad, quien registra la
> incidencia es responsable de cerrarla.

**Ficha de RF01 (autenticación), "Observaciones / restricciones".** Reemplazar la primera oración por:

> La autenticación utiliza sesiones de Django con protección CSRF. La llave de la sesión se envía en una cabecera
> propia y se conserva en el almacenamiento de cada pestaña, de modo que dos pestañas del mismo navegador pueden
> mantener sesiones de usuarios diferentes.

**Tabla 12 (RF12, dashboard), "Criterios de aceptación".** Agregar:

> Permitir mostrar u ocultar la sección de incidencias abiertas.

**Sección 5.2, "Formularios y validación de datos".** Después del párrafo del formulario de cierre, agregar:

> Para evitar errores en la fecha de cierre, el calendario solo permite seleccionar fechas comprendidas entre la
> apertura de la incidencia y el momento en que se realiza el cierre; los demás días aparecen deshabilitados.

**Sección 5.2, "Navegación y presentación de funciones según el usuario".** Agregar al final:

> Con el fin de mantener la trazabilidad de las atenciones, la opción de cerrar una incidencia solo se presenta al
> técnico que la registró. El administrador, con el modo técnico activo, puede cerrar cualquier incidencia cuando el
> técnico responsable no pueda hacerlo.

**Sección 5.3, "Autenticación, sesiones y permisos".** Agregar después del primer párrafo:

> Para permitir que un mismo navegador mantenga sesiones de usuarios distintos en pestañas diferentes, por ejemplo
> un administrador y un técnico, la llave de la sesión no se envía en una cookie, que es común a todas las pestañas,
> sino en la cabecera X-Session-Key. El frontend la conserva en sessionStorage, un almacenamiento independiente para
> cada pestaña. La sesión continúa administrándose en el servidor con su duración de ocho horas, el modo técnico y
> la protección CSRF.

**Sección 5.3, después del Fragmento 7 (controlador del cierre).** Agregar:

> Antes de validar los datos, el controlador comprueba que el técnico que solicita el cierre sea quien registró la
> incidencia. Si no lo es, devuelve una respuesta HTTP 403 con el mensaje "Solo el técnico que registró la incidencia
> puede cerrarla".

**Fragmento 7.** Si se quiere mostrar el código actualizado, agregar estas líneas después de la comprobación de
`is_final`:

```python
if not request.user.is_admin and incident.reported_by_id != request.user.id:
    return Response({'detail': NOT_REPORTER, 'code': 'not_reporter'}, status=status.HTTP_403_FORBIDDEN)
```

**Fragmento 6 (apiClient).** El código cambió: ahora envía la cabecera `X-Session-Key` y guarda la llave que devuelve
el servidor. Hay que tomarlo de nuevo de `frontend/src/lib/apiClient.ts`. Agregar a la explicación:

> Además, incorpora en cada solicitud la llave de la sesión de la pestaña y actualiza la que devuelve el servidor,
> eliminándola cuando la sesión finaliza.

**Tabla 48 (casos de prueba).** Agregar:

| Funcionalidad probada | Entrada o acción | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|
| CP44. Cierre por el responsable | Un técnico intenta cerrar una incidencia registrada por otro | Rechazar el cierre | La API responde 403 y la interfaz solo muestra "Ver" | Cumple |
| CP45. Sesiones en pestañas | Iniciar sesión como administrador en una pestaña y como técnico en otra | Mantener ambas sesiones | Cada pestaña conserva su usuario; cerrar una no cierra la otra | Cumple |
| CP46. Fecha de cierre | Abrir el calendario del cierre | Bloquear fechas anteriores a la apertura y posteriores al cierre | Los días fuera del rango aparecen deshabilitados | Cumple |

**Capturas nuevas sugeridas:** el dashboard con la sección minimizada, el calendario del cierre con los días en gris
y dos pestañas abiertas con usuarios distintos.

### 8.3 Campo "¿Qué componente?" con "Otro" (26/11/2026, D-62)

La MSc pidió que, al elegir "Otro" en "Componente afectado", aparezca un campo para escribir cuál es. Ya está hecho:
el campo es obligatorio en ese caso (de 3 a 60 caracteres), se guarda en una columna nueva de la base de datos y en
toda la aplicación se muestra como "Otro: Proyector".

**Cifras que cambian otra vez:** las pruebas pasan de 136 a **139: 116 del backend y 23 del frontend** (ejecución del
26/11/2026, todas correctas).
- **Tabla 47:** Incidencias y reportes **29**; Frontend **23**; Total **139**. Las demás filas quedan igual.
- Todo lo que en la sección 8.1 dice "136", "115" o "21" pasa a "139", "116" y "23".

**Tabla 6 (RF06), "Criterios de aceptación".** Agregar al final:

> CA08: al seleccionar «Otro» como componente afectado, solicitar que se especifique cuál es antes de guardar el
> registro.

**Tabla 6 (RF06), "Observaciones / restricciones".** Después de "…se requiere una descripción mínima de 20
caracteres." agregar:

> En ese caso, el nombre del componente también es obligatorio y admite entre 3 y 60 caracteres.

**Tabla 29 (HU05), "Criterios de aceptación".** Agregar al final:

> CA09: especificar el componente afectado cuando se seleccione la opción «Otro».

**Sección 4.3 (base de datos), párrafo de trx_incidents.** Reemplazar "Cada incidencia se relaciona con un equipo, un
componente y un estado." por:

> Cada incidencia se relaciona con un equipo, un componente y un estado; cuando el componente es «Otro», el campo
> component_other almacena el nombre del componente indicado por el técnico.

**Figura del modelo entidad-relación y diagrama de clases.** Agregar el campo `component_other` a `trx_incidents`
(clase `Incident`). Siguen siendo 15 tablas y 20 relaciones.

**Fragmento 3 (IncidentForm.tsx).** El código cambió: el esquema tiene el campo `component_other` y una segunda
validación para "Otro". Hay que tomarlo de nuevo de `frontend/src/features/incidents/components/IncidentForm.tsx`. En
la explicación, después de "…se exige una descripción más detallada, de al menos 20 caracteres." agregar:

> Además, aparece el campo «¿Qué componente?», donde el técnico escribe el nombre del componente afectado, por
> ejemplo un proyector o una cámara web. Este campo es obligatorio cuando se elige «Otro» y desaparece si se
> selecciona un componente de la lista; el servidor repite esta validación antes de guardar.

**Tabla 48 (casos de prueba).** Agregar:

| Funcionalidad probada | Entrada o acción | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|
| CP47. Componente "Otro" | Registrar una incidencia con «Otro» sin especificar el componente, y luego escribiendo «Proyector» | Rechazar el primer registro y guardar el segundo | Se muestra «Escribe qué componente está afectado»; luego la incidencia aparece como «Otro: Proyector» | Cumple |

**Captura nueva sugerida:** el formulario de registro con "Otro" elegido y el campo "¿Qué componente?" lleno.

---

## Lista de verificación

- [ ] Corregir las 5 referencias a figuras (sección 1)
- [ ] Corregir las erratas (sección 2)
- [ ] Reubicar los textos fuera de lugar (sección 3)
- [ ] Unificar las referencias bibliográficas (sección 4)
- [ ] Ajustar la explicación del Fragmento 16 (sección 5)
- [ ] Aplicar la prueba de usabilidad y poner sus resultados (sección 6)
- [ ] Completar el anexo 8.B (sección 6)
- [ ] Agregar los cambios pedidos por la MSc y las cifras nuevas: 139 pruebas (secciones 8 y 8.3)
- [ ] Actualizar el índice de figuras y tablas al final (en Word: clic derecho → Actualizar campos)
