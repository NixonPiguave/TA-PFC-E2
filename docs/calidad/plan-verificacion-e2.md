# Plan de verificación de Calidad — TA-PFC-E2

Fecha de preparación: 1 de diciembre de 2026.  
Última revisión: 3 de diciembre de 2026.  
Responsabilidad: Calidad.  
Estado: revisión estática del contrato y del Gateway realizada; ensayos de ejecución definidos en el plan.

## 1. Objetivo y alcance

Como responsable de Calidad, defino la cobertura y los criterios con los que comprobaré el diseño, el contrato y la prueba de concepto del RTV. El plan desarrolla el inventario de RF-01 a RF-10 y sus 41 criterios de aceptación, junto con RNF-01 a RNF-06. La revisión realizada comprende la estructura y los ejemplos del contrato; los ensayos de ejecución se aplican al entorno funcional.

La matriz se integra en `docs/informe.tex` mediante `\input{calidad/matriz-trazabilidad-e2}` y la síntesis del plan mediante `\input{calidad/plan-verificacion-e2}`. Este archivo Markdown conserva los procedimientos detallados.

## Revisión de la arquitectura disponible

Revisé el C4 de componentes de Inspecciones publicado en `docs/diagramas/c4-componentes-inspecciones.drawio` y su imagen. El diagrama permite relacionar Gateway e Inspecciones con VC-E2-03, VC-E2-04 y VC-E2-13; el componente Claves y la base propia con VC-E2-07 y VC-E2-11; y ClienteTurnos con VC-E2-08 y VC-E2-09. La entrada con Gateway y JWT está indicada como propuesta y deberá contrastarse con el OpenAPI y la configuración efectiva. Esta revisión del diagrama comprende el flujo de inicio de inspecciones.

## 2. Alcance y estados

El diseño y el contrato deben cubrir los requisitos acordados. La prueba de concepto de E2 debe levantar Gateway, Inspecciones y Turnos y Pagos con sus bases; también el broker si se adopta. Debe demostrar al menos una operación del contrato con autenticación a través del Gateway. La implementación completa del negocio corresponde a la etapa posterior.

| Estado | Significado |
|---|---|
| Propuesto | Servicio, ruta o criterio pendiente de acuerdo técnico. |
| Pendiente | Caso definido que todavía no se ha ejecutado. |
| Aprobado | Caso ejecutado con evidencia cuyo resultado satisface el criterio. |
| Fallido | Caso ejecutado con evidencia que muestra incumplimiento. |
| Bloqueado | No se pudo ejecutar por una dependencia identificada; no equivale a aprobado. |
| No aplica | Decisión justificada por el diseño aprobado, por ejemplo ausencia de broker. |

**VC-E2-02:** comprobación estructural y de ejemplos realizada el 02-12-2026, documentada en `docs/calidad/revision-contrato-e2.tex`. Los casos de ejecución se evalúan con evidencias obtenidas en el entorno funcional. Los vínculos de la matriz se completarán con las rutas y operaciones acordadas por Arquitectura y Desarrollo antes de utilizarlas como oráculo de prueba. Ningún porcentaje de cobertura documental se presenta como porcentaje de pruebas aprobadas.

## 3. Preparación de cada ejecución

Antes de ejecutar registraré el commit exacto de E2, fecha y hora con zona UTC-5, sistema operativo, versiones de Docker y Compose, puertos, imagen y versión de PostgreSQL y herramienta de llamadas HTTP. Conservaré los comandos empleados y las respuestas completas sin secretos. La configuración de prueba utilizará datos sintéticos identificables.

Desarrollo debe proporcionar las instrucciones del README, el contrato aprobado, el método de obtención de tokens, cuentas ficticias con roles distintos y datos para turnos válidos, inexistentes, no habilitados y con pago pendiente. Cada escenario utilizará un turno nuevo, salvo los que comprueban reintentos. Las claves de idempotencia y los identificadores se conservarán para relacionar respuestas y registros.

Las verificaciones de persistencia se realizarán en un entorno de pruebas y con volúmenes conservados. Para comparar datos antes y después, Calidad podrá consultar cada base con sus credenciales de prueba o un mecanismo de inspección acordado; esta comprobación no autoriza a un microservicio a acceder a la base de otro.

## 4. Cobertura funcional del diseño y del contrato

Cada grupo conserva los criterios de aceptación del RTV en su orden original. En E2 comprobaré que el contrato permita verificarlos; su ejecución completa se programará cuando la funcionalidad esté disponible. Los campos y códigos concretos se tomarán del OpenAPI aprobado, evitando inventar límites o reglas de clasificación.

| Caso | RF y criterios de aceptación | Comprobaciones previstas |
|---|---|---|
| VC-RF01 | RF-01, CA1–CA4 | Cuenta activa y credenciales válidas establecen sesión asociada al usuario; credenciales incorrectas no crean sesión; cuenta deshabilitada no ingresa; usuario o contraseña ausentes producen validación. |
| VC-RF02 | RF-02, CA1–CA4 | Administrador asigna roles y consulta su persistencia; usuario sin permiso no altera asignaciones; cuenta o rol inexistente rechaza el cambio completo; la siguiente operación protegida aplica los permisos actualizados, incluso con un JWT emitido antes del cambio. |
| VC-RF03 | RF-03, CA1–CA4 | Rol permitido accede sujeto al negocio; rol insuficiente no consulta ni modifica datos restringidos; sesión inválida se rechaza; la llamada HTTP directa conserva los controles. |
| VC-RF04 | RF-04, CA1–CA5 | Roles y registro de placa generan auditoría con usuario, fecha, hora, acción, registro y resultado; filtros devuelven coincidencias; usuario sin permiso no consulta; la aplicación no permite modificar ni borrar historial; registros sin contraseñas ni tokens completos. |
| VC-RF05 | RF-05, CA1–CA4 | Placa válida se guarda y recupera; placa ausente o fuera del formato acordado se rechaza; la misma placa en el mismo período no crea duplicados ni altera la ficha previa. |
| VC-RF06 | RF-06, CA1–CA4 | Tipo de catálogo se guarda y consulta; tipo ausente impide continuar la revisión; tipo ajeno al catálogo se rechaza; cambiar el tipo recalcula la clasificación antes de asignar línea. |
| VC-RF07 | RF-07, CA1–CA4 | Uso de catálogo se guarda; uso ausente impide guardar; cambio frente a la revisión anterior indica impronta; auditoría conserva valor anterior y nuevo. |
| VC-RF08 | RF-08, CA1–CA4 | Ejes enteros dentro del rango se guardan; valor vacío, no entero o fuera de rango se rechaza; incompatibilidad con el tipo se rechaza; cambio de ejes recalcula clasificación. |
| VC-RF09 | RF-09, CA1–CA4 | Peso positivo en kg se guarda; vacío, cero, negativo o no numérico se rechaza; fuera del rango del tipo solicita confirmación antes de guardar; cambiar peso recalcula clasificación. |
| VC-RF10 | RF-10, CA1–CA4 | Datos completos producen categoría; datos incompletos indican qué falta y no asignan categoría; combinación incompatible impide asignar línea; categoría y fecha quedan registradas y la misma categoría se utiliza para línea y tarifa. |

La cobertura planificada comprende **10 RF y 41 criterios de aceptación**. Un caso agrupado solo se aprobará si se verifican todos sus criterios aplicables. Las operaciones aún no implementadas conservarán el estado pendiente de ejecución, aunque su especificación documental sea correcta.

## 5. Prueba de concepto y controles de E2

Los números de entregable corresponden a la consigna de E2.

| Caso | Relación | Procedimiento y resultado esperado |
|---|---|---|
| VC-E2-01 | Contenedores; entregables 8 y 13 | Desde una copia limpia y siguiendo README, preparar configuración local y ejecutar `docker compose config --quiet`, `docker compose up --build -d` y `docker compose ps`. Gateway, dos servicios y sus bases deben alcanzar los estados saludables previstos; broker incluido si existe. Guardar salida y salud real, sin publicar la configuración resuelta con secretos. |
| VC-E2-02 | OpenAPI; entregable 5 | Ejecutar el validador acordado sobre `api/openapi.yaml`; registrar nombre, versión, comando y salida. Debe aceptar OpenAPI 3 sin errores. Revisar además parámetros, ejemplos, códigos, seguridad, versionado, paginación cuando corresponda y formato único de errores. La validación sintáctica no sustituye la revisión semántica. |
| VC-E2-03 | RF-01, RF-03; entregables 4, 7 y 13 | Obtener un JWT mediante el procedimiento aprobado y llamar por Gateway al endpoint de la prueba con un turno nuevo, habilitado y pagado. Comparar HTTP, cabeceras relevantes y cuerpo con OpenAPI; verificar autorización e inspección vinculadas. La ruta y el método se tomarán del contrato E2 aprobado; Calidad no fija una ruta nueva en este plan. |
| VC-E2-04 | RF-03; entregables 4, 7 y 13 | Repetir sin `Authorization`, usando datos independientes. Se espera 401 documentado, sin nueva inspección ni autorización y sin datos internos en la respuesta. |
| VC-E2-05 | RF-01, RF-03 y RNF-06; entregable 7 | Probar JWT alterado, vencido, con emisor o audiencia distintos y sujeto inválido: 401. Evaluar por separado el rol Inspector RTV y un rol insuficiente con JWT válido: el diseño prevé 403 sin efectos de negocio para falta de permiso. Registrar la comprobación por rol al implementar ese control. La emisión de demostración fija 300 s de vigencia. |
| VC-E2-06 | RNF-03 | Ejecutar tres turnos inexistentes, tres con pago pendiente y tres no habilitados. Los nueve intentos deben rechazarse sin autorización válida ni inspección; un control elegible debe funcionar. Códigos y cuerpos según el contrato E2. |
| VC-E2-07 | RNF-04 | Crear con una clave y un turno nuevos; repetir diez veces la misma solicitud con la misma clave. Debe conservarse una autorización y una inspección con los mismos identificadores. En escenario separado, dos solicitudes simultáneas con claves distintas para un turno no deben crear duplicados; revisar ambas bases. |
| VC-E2-08 | RNF-02; entregable 9 | Detener Turnos y Pagos y solicitar inicio por Gateway. En otro escenario, provocar una demora superior al timeout configurado. Debe existir error controlado, dentro del presupuesto acordado de la cadena, y ninguna inspección confirmada sin autorización. Registrar la configuración efectiva de espera de la llamada interna y del Gateway. |
| VC-E2-09 | RNF-02 y RNF-04; entregable 9 | Provocar respuesta perdida después de guardar autorización, recuperar el proveedor y reintentar con la misma clave. Debe recuperarse la autorización original y completarse como máximo una inspección. Si se configuran reintentos automáticos, comprobar límite, espera y tipos de error reintentables; no reintentar rechazos de negocio como si fueran fallas transitorias. |
| VC-E2-10 | Resiliencia; entregable 9 | Según umbral, ventana y recuperación documentados, provocar fallas para observar el circuit breaker en cerrado, abierto y semiabierto. Durante apertura no se deben seguir acumulando llamadas al proveedor ni confirmar operaciones sin autorización. Una respuesta aislada 503 no demuestra funcionamiento del disyuntor. |
| VC-E2-11 | RNF-05; entregable 8 | Preparar diez inspecciones confirmadas y sus autorizaciones; inventariar identificadores, vínculos y estados. Reiniciar servicios y bases conservando volúmenes. Debe conservarse el 100 % de esos registros y de sus vínculos. No confundir reinicio con restauración de respaldo. |
| VC-E2-12 | RNF-06; entregable 7 | Sobre el punto interno de autorización, ejecutar cinco llamadas sin credencial de servicio y cinco con credencial inválida, además de un control válido. Las diez negativas no deben modificar negocio. Comprobar que un token de cliente no sustituya automáticamente una credencial interna si la política no lo autoriza. |
| VC-E2-13 | Gateway y bases; entregables 3, 4 y 8 | Contrastar rutas externas, destino y método con OpenAPI y configuración. Verificar que bases y puertos internos no queden publicados sin necesidad y que cada servicio use su propia base. Probar que las rutas protegidas no se eludan por un puerto público alternativo. |
| VC-E2-14 | Gateway; entregable 4 | Con una ventana exclusiva sin tráfico concurrente, enviar 61 solicitudes sin JWT a la ruta protegida en menos de 60 s: las primeras 60 deben responder 401 y la siguiente 429 con `Retry-After`. El contador es global por instancia e incluye rechazos de autenticación. Registrar duración, secuencia y recuperación al finalizar la ventana. |
| VC-E2-15 | Contrato y trazabilidad; entregables 2, 3, 5, 10 y 12 | Comparar los 10 RF y 41 criterios con matriz, C4, ADR, cambios y operaciones del contrato. No debe faltar ningún RF ni aparecer un servicio de negocio sin requisito. Para endpoints ejecutados, validar códigos, tipos, campos y ejemplos frente al contrato; registrar diferencias concretas. |
| VC-E2-16 | Mensajería; entregable 6 | Si existe broker, revisar eventos, esquemas, productor, consumidor y persistencia. Detener consumidor, publicar un evento y restaurarlo para observar la política real de entrega, reintentos y duplicados. Si no se usa broker, revisar la justificación basada en requisitos y marcar el ensayo de entrega como no aplicable. |
| VC-E2-17 | Seguridad; entregables 7 y 8 | Revisar archivos versionados y cambios antes de publicarlos. `.env.example` contiene nombres y ejemplos sin valores reales; `.env` y credenciales locales quedan excluidos. Verificar Dockerfiles y contexto de construcción para evitar copiar secretos a las imágenes. No guardar tokens completos en evidencias ni documentos. |
| VC-E2-18 | Documento y entrega | Desde otra copia limpia, regenerar el informe acumulativo con `pdflatex → biber → pdflatex → pdflatex`, conforme al README. Comprobar extensión de contenido nuevo exigida por la consigna, referencias y figuras. Revisar también repo público, formativa vinculada entregada, video de 5–7 minutos y PDF SGA de una página con URL completa en una sola línea. |
| VC-E2-19 | Límite de cuerpo; contrato y Gateway | Con JWT vigente y cuota disponible, enviar más de 16384 bytes y comprobar 413 con `CUERPO_DEMASIADO_GRANDE`, sin creación de inspección. Registrar el tamaño UTF-8 exacto. Contrastar con una solicitud válida dentro del límite. |

Las configuraciones de límites, reintentos y disyuntor deben proceder de las decisiones de Arquitectura; este plan no fija umbrales nuevos sin acuerdo. Los ensayos de falla y recuperación requieren datos y mecanismos de inyección de fallas preparados por Desarrollo. Una limitación de la prueba mínima se documentará y no se registrará como una comprobación superada.

## 6. Rendimiento y continuidad con los RNF

RNF-01 establece un criterio técnico local de p95 de 100 ms o menos para cada escenario de 1, 5 y 10 usuarios, con 100 solicitudes medidas por escenario. La medición incluirá Gateway y JWT y se realizará en el entorno documentado de esta entrega.

Cuando el entorno esté disponible, mediré por la ruta externa, registraré calentamiento por separado y conservaré las 100 duraciones por escenario, códigos y porcentaje de errores. El p95 será la observación 95 de las 100 duraciones ordenadas; se conservarán fallas y tiempos agotados para no ocultarlos. Usaré turnos independientes y documentaré el equipo y configuración. Si el equipo cambia la meta, el registro de cambios y el ADR correspondiente deberán expresar evidencia, motivo y nuevo criterio antes de evaluar la corrida; no se ajustará el umbral para convertir un resultado fallido en aprobado. La prueba de concepto mínima no sustituye la evaluación completa de rendimiento posterior.

## 7. Evidencias y registro de resultados

Al ejecutar crearé una carpeta de resultados de E2 identificada por fecha y revisión. Guardaré los registros de prueba y estas cuatro capturas obligatorias, con usuario del prompt, nombre de máquina, fecha y hora visibles:

1. `docker compose up` y comprobación de contenedores saludables.
2. Validación de `api/openapi.yaml` sin errores.
3. Llamada exitosa a través del Gateway con token.
4. Llamada rechazada por el Gateway sin token.

Para demostrar autenticación sin publicar secretos, cargaré el token en una variable local y ejecutaré la llamada usando la variable, sin imprimir su valor ni el cuerpo de la respuesta que lo emite. Las capturas mostrarán comando y respuesta reales; no se editarán para sustituir usuario, fecha, resultados u otros datos.

Cada resultado debe registrar ID del caso, revisión, entorno, precondiciones, comando, datos ficticios, resultado esperado, resultado observado, estado, ruta de evidencia e issue si hubo defecto. Los casos agrupados deben detallar sus subcomprobaciones. Los defectos incluirán pasos de reproducción y se cerrarán después de repetir la comprobación sobre la corrección. Hasta ejecutar las pruebas no se crean filas de resultados aprobados ni carpetas con capturas de ejemplo.

## 8. Alcance de la revisión

Este plan desarrolla la cobertura inicial de los 10 RF y sus 41 criterios, el vínculo con los seis RNF y los controles específicos de E2. La revisión estática del OpenAPI y de sus ejemplos está realizada y registrada en `evidencias/calidad/2026-12-02/contrato.json`. La correspondencia con las respuestas HTTP y la ejecución en Docker requieren el entorno funcional.

La comprobación del sistema utiliza la configuración de rutas, autenticación y comunicación, el contrato y un entorno funcional reproducible. Cada ensayo relacionará sus resultados con los casos y evidencias definidos en este plan.

## 9. Revisión estática del Gateway

La inspección estática del 03-12-2026 revisó rutas, JWT, cuota global de 60 solicitudes por minuto, cuerpo máximo de 16384 bytes y plazo saliente de 5000 ms. Los doce puntos de lectura y sus fuentes se conservan en `evidencias/calidad/2026-12-03/revision-gateway.json`; no son resultados de llamadas HTTP. El emisor utiliza HS256, `rtv-demo`, `rtv-gateway`, sujeto `operador-demo` y vigencia de 300 s. VC-E2-05 comprueba además emisor, audiencia, sujeto y expiración, distinguiendo estos controles de los permisos por rol.

Los casos del plan relacionan cada control identificado en el código con su criterio de comprobación. Esta revisión documenta las fuentes y los parámetros publicados; los resultados de ejecución se registran únicamente al realizar los escenarios en el entorno funcional.

## 10. Contraste de evidencias publicadas del 4 de diciembre

El registro `evidencias/calidad/2026-12-04/revision-publicada.json` conserva las fuentes y el contraste realizado por Calidad. Las cuatro capturas de Desarrollo respaldan arranque saludable, validación de OpenAPI, HTTP 201 con JWT y HTTP 401 sin JWT. El registro de Arquitectura permite contrastar tres cuerpos con OpenAPI, la igualdad de recuperación y repetición, y diez inspecciones y diez autorizaciones idénticas antes y después del reinicio.

El estado de estos controles es **evidencia publicada contrastada**: identifica resultados ejecutados por sus autores y revisados por Calidad. Se diferencia de una nueva ejecución personal. Las comprobaciones se aplican a los escenarios y datos guardados; la aprobación global de cada caso exige revisar todos sus subcriterios.


## 11. Resultados de mi ejecución manual del 4 de diciembre

Ejecuté personalmente los escenarios desde PowerShell, con usuario `user`, equipo `NIXON`, Docker 29.9.3 y Compose 5.7.0. El contexto original conserva la revisión Git y el proyecto de Compose. El arranque dejó cinco servicios saludables y la validación de OpenAPI terminó con código 0.

Se registraron ocho respuestas: inicio con JWT 201, ausencia de JWT 401, repetición 200, pago pendiente 409, solicitud inválida 400, turno inexistente 404, turno no habilitado 409 y cuerpo excesivo 413. Los ocho cuerpos satisfacen el esquema del estado correspondiente y los códigos esperados. Inicio y repetición conservan el mismo recurso. Las consultas finales de ambas tablas completas contienen únicamente `101|1`.

Los archivos originales están en `evidencias/calidad/2026-12-04/respuestas/`; `validacion-respuestas.json` conserva el contraste reproducible. El lector Python `pruebas/verificar_evidencias.py` utiliza las dependencias ya fijadas en `pruebas/requirements-calidad.txt` y no envía solicitudes. Este resultado cubre los escenarios descritos; la concurrencia, cuota global, rendimiento y permisos por rol conservan sus criterios específicos.


## 12. Actualización del 5 de diciembre: contrato y permisos

La revisión actual conserva cuatro operaciones y treinta respuestas; valida 39 ejemplos (33 mensajes, dos parámetros y cuatro campos) sin errores. Las seis respuestas POST 200/201 incluyen ejemplos completos, y sus pares conservan los mismos identificadores. C-E2-02 queda resuelta en esta versión. Los registros están en `evidencias/calidad/2026-12-05/`.

El contraste de los ocho archivos HTTP originales del 4 de diciembre con el contrato actual termina con ocho casos conformes. Se conserva su fecha de ejecución y se registra la fecha de esta revisión.

La política acordada exige Inspector RTV para el inicio público, identifica al Gateway como consumidor interno de Inspecciones y a Inspecciones como consumidor de Turnos y Pagos. VC-E2-05 utiliza ese rol y el rechazo 403 previsto en el diseño. VC-E2-12 y VC-E2-13 distinguen la comprobación de identidad del consumidor y el aislamiento de red. Las pruebas por rol y por identidad se registrarán al estar implementados sus controles.
