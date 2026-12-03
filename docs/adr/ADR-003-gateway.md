# ADR-003 — Gateway como entrada a la API pública

**Estado:** Implementación parcial verificada el 2 de diciembre de 2026 sobre `9d4923b`. Pendiente de revisión con Desarrollo y Calidad.

## Política del prototipo

El Gateway expone `GET /salud` y `POST /api/v1/inspecciones`. Reenvía el segundo a `POST /inspecciones` con el cuerpo, el tipo de contenido y `Idempotency-Key`. La autorización de Turnos y Pagos queda en la red interna.

La ruta pública usa JWT HS256 y comprueba firma, emisor, audiencia, sujeto y vigencia. Un token ausente o inválido recibe `401` con `WWW-Authenticate: Bearer`. El código aplica una cuota global de 60 solicitudes por minuto antes de validar el token y responde `429` con `Retry-After`. Limita el cuerpo a 16 KiB y responde `413` al superarlo.

## Observaciones para cerrar con el equipo

- **Permisos:** el prototipo valida el JWT. Queda por definir con Diego qué permiso exige RF-03 para iniciar una inspección y cómo se documenta el rechazo en OpenAPI.
- **Cuota:** la implementación actual comparte el contador entre usuarios y solicitudes sin JWT. Revisar con Desarrollo y Calidad si se mantiene una cuota global y se añade un límite por identidad autenticada.
- **Correlación:** el Gateway devuelve el `X-Request-Id` recibido desde Inspecciones. Los errores generados por el propio Gateway carecen de ese identificador. Acordar su origen en el Gateway y su propagación por la red interna. E1 genera un identificador nuevo en la entrada a Inspecciones.

## Verificación del componente

Ejecuté el Gateway con Node y un servicio HTTP simulado para Inspecciones. Comprobé salud `200`, rechazo de la ruta interna desde el Gateway `404`, rechazo de JWT ausente y malformado `401`, reenvío autenticado con `201` simulado, propagación de la clave y del identificador de respuesta, límite de cuerpo `413` y cuota `429`. La verificación de permisos y el aislamiento de los servicios requieren la integración completa.
