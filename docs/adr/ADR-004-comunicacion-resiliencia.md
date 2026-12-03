# ADR-004 — Autorización REST y recuperación por idempotencia

**Estado:** Propuesto para E2. Revisión con Diego Giraldo y Nixon Piguave.

La solicitud de inicio necesita confirmar el pago y la habilitación del turno. Inspecciones solicita la autorización mediante REST síncrono a Turnos y Pagos. La prueba utiliza ese intercambio sin broker. Ante un resultado incierto, el cliente reenvía la petición con la misma `Idempotency-Key` y el mismo turno.

| Tramo | Tiempo de espera | Comportamiento esperado |
| --- | --- | --- |
| Gateway → Inspecciones | 5 s en E2 | El Gateway devuelve `503` si no puede conectar y `504` si vence el plazo. No reintenta el POST automáticamente. |
| Inspecciones → Turnos y Pagos | 3 s en E1, por cotejar con la configuración de E2 | Inspecciones devuelve `503` por indisponibilidad, `504` por demora y `502` por respuesta inválida. No confirma el inicio sin autorización. |

Entre ambos plazos hay 2 s de margen. En la prueba completa hay que comprobar si ese margen alcanza para validar y guardar la inspección. Si Turnos y Pagos guardó la autorización pero la respuesta se perdió, el reintento con la misma clave debe recuperar esa autorización y completar el registro local si quedó pendiente.

El Gateway publicado no incorpora un disyuntor. Acordar con Desarrollo y Calidad si se incorpora a la prueba y, en ese caso, definir umbrales, tiempo de recuperación y respuesta `503` cuando esté abierto.

**Ejecutado el 2 de diciembre:** con Inspecciones simulada, el Gateway respondió `504` en aproximadamente 5 s y `503` cuando el destino dejó de escuchar. Una solicitud demorada produjo una sola llamada al destino. Queda pendiente comprobar fallas de Turnos y Pagos, recuperación con la misma clave y unicidad de los registros con los servicios y las bases en ejecución.
