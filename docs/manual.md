# Manual del gemelo digital para auditar creativos

Este manual explica qué hace el gemelo digital, cómo se usa día a día y qué reglas aplica. Está pensado para el dueño del criterio (quien decide qué video sale) y para el equipo de edición.

![Arquitectura](arquitectura.png)

## 1. Qué es y qué problema resuelve

El dueño de marketing tiene un criterio para decidir si un video publicitario sale o no. Cuando un asistente aplica ese criterio en un mismo chat, video tras video, a partir del 15 o 20 empieza a olvidarse reglas.

El gemelo digital resuelve eso así:

- **El criterio está escrito en una planilla**, regla por regla, y no en una conversación.
- **Cada video se evalúa en un pedido nuevo**, con el criterio completo y sin nada de los videos anteriores.
- **El LLM tiene que responder todas las reglas.** Si falta una, la respuesta se marca y esa regla cuenta como NO.
- **La nota y el veredicto los calculan reglas fijas.** El LLM aporta la evidencia (qué se ve y en qué segundo), no decide.
- **Se mide cuánto coincide con el dueño.** Hasta que la coincidencia no llega a la meta (90%), no se corre el histórico.

## 2. Las piezas

| Pieza | Para qué está |
| --- | --- |
| Carpeta de videos | Ahí se sueltan los videos a auditar. El sistema solo la lee. |
| Planilla | Es la única fuente de verdad: criterio, ajustes, resultados, coincidencia y controles. |
| Formulario "Correr auditoría" | Arranca una corrida sobre los videos de la carpeta. |
| Formulario "Criterio desde la sesión" | Convierte la transcripción de la sesión de calibración en un criterio propuesto. |
| Control mensual | Corre solo el 1 de cada mes y elige videos al azar para que el dueño los califique. |
| Avisos por Telegram | Resumen al terminar cada corrida y en cada control mensual. |
| Dashboard | Página en vivo con los números de la planilla. |

### Pestañas de la planilla

| Pestaña | Quién la escribe | Qué tiene |
| --- | --- | --- |
| Cómo usar | — | Esta guía resumida y los links. |
| Criterio | Dueño (o se copia desde Criterio propuesto) | Una fila por regla: id, activo, criterio, pregunta, tipo (Obligatorio o Suma puntos), peso, cómo se ve bien, cómo se ve mal, notas. |
| Ejemplos del dueño | Dueño | Videos calificados por él: BUENO o MALO y por qué. Con "usar como ejemplo = SI", el ejemplo se le muestra al LLM. |
| Ajustes | Equipo | version_criterio, umbral_bueno, meta_coincidencia, modelo, contexto_negocio, reevaluar_todo, telegram_chat_id, control_mensual_videos, control_dias, link_dashboard. |
| Resultados | Sistema | Una fila por video evaluado: fecha, video, versión, modelo, nota, veredicto, obligatorios que no cumple, motivo, resumen, veredicto del dueño, coincide, vigente. |
| Detalle por criterio | Sistema | Una fila por regla y por video: SI / PARCIAL / NO, evidencia con el segundo exacto y comentario. |
| Coincidencia | Fórmulas | % de videos donde el gemelo coincide con el dueño, para la versión actual. |
| Criterio propuesto | Sistema | Lo que sale de la calibración: reglas con la cita de la sesión, preguntas abiertas y videos calificados en la charla. |
| Control mensual | Sistema y dueño | Videos elegidos al azar cada mes. El dueño completa la columna amarilla. |

## 3. Cómo se usa

### 3.1 Calibrar el criterio (una vez por versión)

1. Hacer la sesión con el dueño: revisa 15 a 20 videos en voz alta y explica por qué cada uno sale o no.
2. Pegar o subir la transcripción en el formulario **Criterio desde la sesión**. En unos minutos aparece la pestaña **Criterio propuesto** con:
   - las reglas, cada una con la frase textual de la sesión de donde sale;
   - las preguntas que quedaron abiertas;
   - los videos que calificó en la charla.
3. Revisar la propuesta con el dueño, copiar lo aprobado a **Criterio** y cambiar **version_criterio** en Ajustes (por ejemplo v1).
4. Cargar en **Ejemplos del dueño** los videos que él ya calificó.

### 3.2 Correr una auditoría

1. Soltar los videos en la carpeta.
2. Abrir el formulario **Correr auditoría** y tocar el botón. Sin completar nada usa la carpeta y la planilla de siempre.
3. Cada video tarda entre 30 segundos y 2 minutos. Los resultados aparecen en **Resultados** y **Detalle por criterio**.
4. Al terminar llega un aviso por Telegram con BUENOS, MALOS, errores, coincidencia y lo que más falla.

Solo se evalúan los videos que no tienen resultado con la versión actual del criterio. Para volver a evaluar todo, elegir SI en el formulario o poner **reevaluar_todo = SI** en Ajustes.

### 3.3 Medir y ajustar

1. Mirar **Coincidencia** o el dashboard. Si está debajo de la meta, abrir los videos donde no coincide (columna coincide = NO) y leer el **Detalle por criterio**: muestra qué regla hizo la diferencia y en qué segundo.
2. Corregir esa regla en **Criterio** (o agregar una nota, o un ejemplo) y subir **version_criterio** (v1 → v2).
3. Volver a correr. Los resultados de cada versión quedan separados y el dashboard los compara.

Cuando la coincidencia llega a la meta, el criterio está listo para correr el histórico.

### 3.4 Control mensual

- El **1 de cada mes a las 9 h** el sistema elige al azar 10 videos evaluados en los últimos 30 días que nunca estuvieron en un control.
- Los deja en la pestaña **Control mensual** y avisa por Telegram.
- El dueño los califica BUENO o MALO en la columna amarilla, **sin mirar lo que dijo el gemelo**.
- El aviso del mes siguiente dice cómo salió el control anterior. Si quedó debajo de la meta, avisa que conviene revisar el criterio.
- La cantidad de videos y la ventana de días se cambian en Ajustes (control_mensual_videos, control_dias). También se puede correr a mano desde su formulario.

### 3.5 Avisos por Telegram

Los avisos van a los chats de **telegram_chat_id** en Ajustes. Para sumar a alguien, agregar su chat separado por coma. Vacío = sin avisos.

### 3.6 Dashboard

Muestra, para la versión del criterio que se elija:

- videos evaluados, BUENOS, MALOS y nota promedio;
- coincidencia con el dueño (total y por versión);
- cumplimiento por regla (SI / PARCIAL / NO);
- distribución de notas;
- controles mensuales;
- últimos videos con su motivo.

Lee la planilla cada vez que se abre, así que siempre está al día.

## 4. Reglas fijas

| Regla | Detalle |
| --- | --- |
| Puntaje por regla | SI = 1, PARCIAL = 0,5, NO = 0 |
| Nota | Σ(peso × puntaje) / Σ peso × 100, de 0 a 100 |
| MALO | Si cualquier regla Obligatoria no es SI |
| BUENO | Si no falla ninguna Obligatoria y la nota llega al umbral (70 por defecto) |
| Regla sin respuesta | Cuenta como NO y queda anotada en el resumen |
| ERROR | El video no se pudo procesar. No lleva nota y se reintenta solo en la próxima corrida |
| Versión | Cada resultado guarda la versión del criterio y el modelo usado |
| Vigente | Si un video se evalúa dos veces con la misma versión, cuenta el último resultado |
| Coincidencia | Videos donde gemelo y dueño dicen lo mismo / videos calificados por el dueño |

## 5. Dónde interviene el LLM

Solo en dos pasos:

1. **Calibración:** convierte la transcripción de la sesión en reglas verificables. Una llamada por versión del criterio.
2. **Auditoría:** mira un video y responde regla por regla SI, PARCIAL o NO, con el segundo exacto como evidencia. Una llamada por video, con temperatura 0 y el criterio completo.

El LLM nunca pone la nota ni el veredicto y nunca ve dos videos juntos. El video se borra del LLM apenas termina su evaluación. El modelo es un ajuste de la planilla: se puede cambiar sin tocar el criterio.

## 6. Problemas frecuentes

| Qué pasa | Qué hacer |
| --- | --- |
| Un video quedó como ERROR | Volver a correr: se reintenta solo. Si sigue, revisar que el archivo se abra y sea un video. |
| La coincidencia no sube | Leer el Detalle por criterio de los videos que no coinciden. Suele ser una regla ambigua: reescribirla con "se ve bien cuando / se ve mal cuando" o sumar un ejemplo. |
| Un video no se evaluó | Ya tenía resultado con esa versión. Usar reevaluar = SI. |
| No llegó el aviso | Revisar telegram_chat_id en Ajustes y que la persona haya iniciado el chat con el bot. |
| El dashboard muestra otra versión | Elegir la versión arriba, o cambiar version_criterio en Ajustes. |
