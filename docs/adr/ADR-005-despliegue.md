# ADR-005 — Despliegue local con Docker Compose

**Estado:** Implementado y verificado para la prueba de concepto de E2.

## Decisión

Docker Compose levanta el Gateway, Inspecciones, Turnos y Pagos y una instancia PostgreSQL por microservicio. Cada base usa un volumen persistente y una red privada con su servicio. Solo el Gateway publica un puerto en el equipo anfitrión, en 127.0.0.1:8080.

El Gateway se comunica con Inspecciones por una red interna. Inspecciones solicita la autorización a Turnos y Pagos por otra. Las claves y contraseñas se suministran mediante variables de entorno. El archivo .env.example enumera las variables que se deben completar localmente.

Compose comprueba la disponibilidad de las bases con pg_isready y la de los microservicios con /actuator/health. El Gateway ofrece GET /salud. Las dependencias de arranque esperan a que los servicios requeridos estén saludables.

## Verificación

El 4 de diciembre, los cinco contenedores quedaron saludables (VC-E2-01). La solicitud de inicio devolvió HTTP 201 con JWT y HTTP 401 sin JWT (VC-E2-03 y VC-E2-04). Los pasos reproducibles están en el [README](../../README.md#ejecutar-el-sistema) y las capturas en [evidencias de ejecución](../../evidencias/ejecuci%C3%B3n/).

La declaración de redes, volúmenes y puertos se revisó en Docker Compose. Se compararon diez inspecciones y diez autorizaciones antes y después de reiniciar los servicios y sus bases. Los registros coincidieron (VC-E2-11). Los puertos 8081 y 8082 rechazaron conexiones desde el anfitrión y las bases de Compose carecen de puertos publicados (VC-E2-13). El puerto 5432 pertenece al PostgreSQL local del anfitrión. Los resultados están en evidencias/kevin/pruebas-2026-12-04.json.
