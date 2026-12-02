# Arquitectura de la prueba de concepto RTV

Kevin García · Propuesta para acordar con Diego Giraldo y Nixon Piguave.

## Servicios y propiedad de los datos

| Servicio | Datos propios | Consulta entre servicios |
| --- | --- | --- |
| Turnos y Pagos | Turnos, estado del pago, habilitación, autorizaciones de inicio y claves de idempotencia de la autorización. | Evalúa el turno y emite una autorización persistente en su base de datos. |
| Inspecciones | Inicio de la revisión, identificador de inspección y claves de idempotencia del registro. Conserva el identificador del turno y el de la autorización como referencias externas. | Solicita una autorización a Turnos y Pagos antes de confirmar un inicio nuevo. |

La decisión de habilitar el turno depende de sus datos de pago y pertenece a Turnos y Pagos. Inspecciones registra la revisión y mantiene sus propias restricciones. Cada servicio escribe en su base PostgreSQL y consulta al otro por su contrato HTTP cuando necesita un dato de su dominio. El Gateway dirige las solicitudes y valida el acceso sin consultar bases de datos del negocio.

## Flujo base y cambios propuestos en E2

1. El cliente solicita el inicio mediante `POST /api/v1/inspecciones`, ruta pública propuesta para E2, con JWT de usuario e `Idempotency-Key`.
2. El Gateway valida la credencial y el permiso, conserva la clave y entrega la solicitud al controlador interno de E1, `POST /inspecciones`. Diego debe confirmar el mapeo con OpenAPI y el código de E2.
3. Para un inicio nuevo, Inspecciones invoca `POST /turnos/{turnoId}/autorizaciones-inspeccion` con la misma clave, `X-Request-Id` y credencial de servicio. Turnos y Pagos valida y confirma la autorización en su base.
4. Inspecciones confirma su propio registro y devuelve `201`. Una repetición válida devuelve `200` con ese registro. Si la respuesta se pierde o falla el registro local tras autorizar, repetir con la misma clave permite recuperar la autorización.

El código E1 implementa la creación y el intercambio interno. Las rutas adicionales se confirmarán contra el OpenAPI y la implementación de Diego antes de incorporarlas al Gateway.

El [C4 nivel 3 de Inspecciones](../diagramas/c4-componentes-inspecciones.drawio) muestra sus componentes y dependencias. La [figura exportada](../diagramas/c4-componentes-inspecciones.png) distingue la entrada propuesta para E2 del código existente en E1.

## CAP y PACELC por servicio

La prueba propone dos bases independientes de una sola instancia. CAP y PACELC orientan las decisiones ante una futura replicación.

| Servicio | Partición o pérdida de comunicación en la prueba | Si se replica el almacenamiento |
| --- | --- | --- |
| Turnos y Pagos | La autorización requiere verificar el pago y guardar una autorización única. Si el servicio o su base fallan, se suspende la autorización. | Priorizar consistencia ante partición y aceptar latencia de coordinación en condiciones normales para evitar autorizaciones contradictorias. |
| Inspecciones | Los inicios nuevos dependen de la confirmación remota. Un reintento con registro ya confirmado se resuelve localmente según E1. | Priorizar consistencia en el registro de inicios y aceptar la coordinación necesaria para mantener la unicidad por turno. |

## Fuentes

- [ADR-002 de E1](https://github.com/NixonPiguave/TA-PFC-E1-PFC-Entrega-1/blob/f675258e151c9458494707b4ae239afb9131636a/docs/adr/ADR-002-comunicacion.md).
- [Análisis CAP/PACELC de E1](https://github.com/NixonPiguave/TA-PFC-E1-PFC-Entrega-1/blob/f675258e151c9458494707b4ae239afb9131636a/docs/arquitectura/analisis-cap-pacelc.md).
- [Lercher et al. (2024), *Microservice API Evolution in Practice*, Journal of Systems and Software, 215, 112110](https://doi.org/10.1016/j.jss.2024.112110). El estudio respalda la coordinación de cambios entre proveedores y consumidores y motiva acordar las rutas públicas antes de integrarlas.
