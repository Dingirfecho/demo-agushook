# Gemelo digital para auditar creativos de video (demo)

Un ecommerce que produce unos 400 videos de pauta por mes ya tiene un criterio para
decidir qué video sale y cuál no. Cuando un asistente lo aplica de corrido, a partir
del creativo 15 o 20 empieza a olvidarse reglas. Esta demo resuelve eso con un
**gemelo digital**: el criterio del dueño escrito en una planilla y aplicado igual
a cada video.

![Arquitectura](docs/arquitectura.png)

## Cómo evita que "se pierdan reglas"

1. **El criterio vive en una planilla, separado del modelo.** Cada regla tiene id,
   tipo (Obligatoria o Suma puntos), peso y ejemplos de cómo se ve bien y mal.
2. **Un video por pedido, con contexto limpio.** Nunca se evalúan 20 videos en la
   misma conversación.
3. **Respuesta con forma fija.** El LLM tiene que contestar SI, PARCIAL o NO en
   *todas* las reglas, con el segundo del video como evidencia.
4. **La nota y el veredicto los calculan reglas fijas, no el LLM.**
   SI = 1, PARCIAL = 0,5, NO = 0, promedio ponderado (0 a 100).
   MALO si falla alguna Obligatoria; si no, BUENO cuando la nota llega al umbral.
5. **Versión del criterio y % de coincidencia.** Cada corrida queda con la versión
   del criterio usada, y se compara contra el veredicto del dueño hasta llegar a la
   meta (90%).

## Las etapas

| Etapa | Qué pasa |
| --- | --- |
| Calibrar | Sesión de 1 a 2 h con el dueño. La transcripción se convierte en reglas verificables, cada una con la cita textual de donde sale, más las preguntas abiertas. |
| Auditar | Se sueltan los videos en una carpeta. El orquestador los pasa de a uno al LLM y guarda nota, veredicto y evidencia por regla en la planilla. |
| Medir | La planilla calcula el % de coincidencia con el dueño. Si no llega a la meta, se ajusta la regla, se sube la versión y se vuelve a correr. |
| Seguir | Cada mes el orquestador elige 10 videos al azar para que el dueño los juzgue (control mensual), avisa por Telegram al terminar cada corrida y un dashboard muestra notas, fallas por criterio y coincidencia. |

Los flujos del orquestador no están en este repo: viven solo en el orquestador.

## Contenido

```
docs/arquitectura.png    gráfico de arquitectura detallado (1800 × 1010): cuándo se llama cada paso, dónde interviene el LLM, reglas fijas
docs/arquitectura.html   fuente del gráfico
docs/arquitectura-en.png el mismo gráfico en inglés (fuente: docs/arquitectura-en.html)
docs/manual.md           manual de uso: calibrar, auditar, medir, control mensual, avisos y dashboard
scripts/videos_prueba.py genera 4 avisos sintéticos de una marca ficticia para probar
```

Para regenerar el gráfico:
`google-chrome --headless --window-size=1800,1010 --screenshot=docs/arquitectura.png docs/arquitectura.html`
