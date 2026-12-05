# ADR-004 — Autorización REST y recuperación por idempotencia

**Estado:** Implementado para la prueba de concepto de E2. La recuperación tras una caída se verificó el 4 de diciembre.

La solicitud de inicio necesita confirmar el pago y la habilitación del turno. Inspecciones solicita la autorización mediante REST síncrono a Turnos y Pagos. La prueba utiliza ese intercambio sin broker. Ante un resultado incierto, el cliente reenvía la petición con la misma `Idempotency-Key` y el mismo turno.

| Tramo | Tiempo de espera | Comportamiento esperado |
| --- | --- | --- |
| Gateway → Inspecciones | 5 s en E2 | El Gateway devuelve `503` si no puede conectar y `504` si vence el plazo. No reintenta el POST automáticamente. |
| Inspecciones → Turnos y Pagos | 3 s por defecto en E2 | Inspecciones devuelve `503` por indisponibilidad, `504` por demora y `502` por respuesta inválida. No confirma el inicio sin autorización. |

Entre ambos plazos hay 2 s de margen. En la prueba completa hay que comprobar si ese margen alcanza para validar y guardar la inspección. Si Turnos y Pagos guardó la autorización pero la respuesta se perdió, el reintento con la misma clave debe recuperar esa autorización y completar el registro local si quedó pendiente.

## Decisión sobre el disyuntor

El 5 de diciembre de 2026, Arquitectura (Kevin García), Desarrollo (Diego Giraldo) y Calidad (Nixon Piguave) acordaron mantener la prueba de concepto de E2 sin disyuntor. Se conservan los plazos de 5 segundos en el Gateway y 3 segundos hacia Turnos y Pagos, y los reenvíos manuales con la misma clave de idempotencia.

El alcance de esta prueba permite verificar el rechazo ante la caída y la recuperación posterior con esos controles. Cada solicitud nueva vuelve a intentar la conexión al servicio caído. Si el sistema debe atender una carga sostenida durante una falla, habrá que revisar la incorporación del disyuntor y definir sus umbrales, su tiempo de recuperación y la respuesta mientras esté abierto.

**Ejecutado el 2 de diciembre:** con Inspecciones simulada, el Gateway respondió `504` en aproximadamente 5 s y `503` cuando el destino dejó de escuchar. Una solicitud demorada produjo una sola llamada al destino. **Ejecutado el 4 de diciembre:** en Docker, el primer inicio del turno 101 devolvió HTTP 201. Al repetirlo con la misma clave, devolvió HTTP 200 con los mismos identificadores de inspección y autorización. La repetición se hizo con los servicios disponibles.

Con Turnos y Pagos detenido, el turno ficticio 9102 recibió HTTP 504 y no se creó una inspección. Tras arrancar el servicio, el cuarto intento manual con la misma clave devolvió HTTP 201. La repetición devolvió HTTP 200 con los mismos identificadores. La prueba cubre la caída previa a la autorización. La pérdida de una respuesta después de guardar la autorización requiere otro escenario.
