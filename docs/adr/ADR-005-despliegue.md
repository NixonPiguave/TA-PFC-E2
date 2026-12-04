# ADR-005 — Despliegue local con Docker Compose

**Estado:** Propuesta para E2. Pendiente de comprobar con los contenedores en ejecución.

## Decisión

El despliegue previsto tiene cinco contenedores: Gateway, Inspecciones, Turnos y Pagos y una instancia PostgreSQL por servicio. Cada base tendrá su propio volumen y compartirá una red privada solo con el servicio que la utiliza. El Gateway será el único contenedor con un puerto publicado en el host.

OpenAPI deja el Gateway en `127.0.0.1:8080`. En la red de Compose, el Gateway llama a `inspecciones:8082` e Inspecciones solicita autorización a `turnos-pagos:8081`. Se configuran los destinos por nombre de servicio. La clave del JWT, la credencial interna y las contraseñas de las bases se guardan fuera del repositorio. El archivo `.env.example` contiene los nombres de las variables y valores de muestra.

Las bases deben pasar una comprobación de disponibilidad antes de iniciar sus servicios. El Gateway ya tiene `GET /salud`, que comprueba que su proceso responde. La disponibilidad de Inspecciones y Turnos y Pagos se comprueba por separado. Sus rutas de salud y la configuración de arranque se cotejarán con los Dockerfiles y el Compose del equipo.

## Comprobaciones para el cierre

| Caso del plan | Comprobación |
| --- | --- |
| VC-E2-01 | Desde un clon limpio, ejecutar `docker compose config --quiet`, `docker compose up --build -d` y `docker compose ps`. Verificar los cinco contenedores y sus comprobaciones de salud. |
| VC-E2-03 y VC-E2-04 | Enviar el POST de inicio con JWT válido y verificar el `201`. Repetir sin JWT con datos de prueba distintos y verificar `401`, sin registros nuevos. |
| VC-E2-11 | Inventariar diez inspecciones y sus autorizaciones. Reiniciar los servicios y las bases conservando los volúmenes. Comparar los identificadores, vínculos y estados antes y después. |
| VC-E2-13 | Revisar los puertos publicados y la asignación de redes y volúmenes. Comprobar que el host solo accede por el Gateway. |

Al 3 de diciembre, `main` contiene el Gateway y el contrato. Quedan pendientes el archivo de Compose, los Dockerfiles y la prueba integral.
