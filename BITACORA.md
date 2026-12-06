# Bitácora del equipo — TA-PFC-E2

## 2026-12-01 — Sesión de trabajo individual — Responsable de Calidad
Nixon Antonio Piguave Montaño

- **Participación:** trabajo individual del responsable de Calidad.
- **Qué hice:** organicé el inventario de RF-01 a RF-10 y sus 41 criterios de aceptación del RTV. Preparé la portada de la entrega 2 y el README general con las instrucciones de compilación. Amplié el informe con el fundamento de la revisión, las interacciones que debo comprobar y las condiciones para cerrar la trazabilidad. Elaboré el plan de los diez grupos funcionales y los 18 controles de verificación, incluyendo los seis RNF, precondiciones y evidencias previstas.
- **Decisiones:** mantuve los identificadores de los requisitos y dejé pendientes los vínculos con servicios y operaciones hasta disponer del C4 y el contrato aprobados. Separé el inventario de las comprobaciones ejecutadas y organicé la publicación del inventario y del plan en dos aportes consecutivos. 
- **Resultados:** informe en LaTeX y PDF con portada de E2; matriz inicial de trazabilidad; plan de verificación en LaTeX y Markdown; bibliografía científica con citas IEEE; README general y carpetas de trabajo. El informe del segundo aporte conserva el inventario e incorpora la revisión y el plan.
- **Verificación realizada:** revisé la cobertura de los diez requisitos y sus 41 criterios, los identificadores de los 18 controles y su relación con los RNF. Contrasté los metadatos de las referencias científicas con sus publicaciones y DOI. Compilé ambos estados del informe con pdfLaTeX y Biber y revisé sus PDF renderizados. Las pruebas de ejecución y las mediciones del sistema permanecen pendientes.
- **Problemas y resolución:** evité presentar asignaciones de servicios, rutas o resultados de pruebas sin confirmar. Los vínculos entre requisitos, servicios y operaciones aún requieren confirmación; los dejé pendientes de revisión con Arquitectura y Desarrollo para evitar asignaciones sin respaldo.
- **Commits publicados:**
  - [`1c39322`](https://github.com/NixonPiguave/TA-PFC-E2/commit/1c39322d53fdf3f38f309c8105ee21ff6301e5a7) — Agrego portada e inventario de trazabilidad del RTV. 
  - [`ba0ebb8`](https://github.com/NixonPiguave/TA-PFC-E2/commit/ba0ebb8b5350ede6ec40e7e4f235eb0714ab2d42) — agrego el plan de verificación y completa la estructura de carpetas del RTV. 
- **Dependencias:** completar la descomposición y su revisión con Arquitectura, y recibir el OpenAPI y el entorno de Desarrollo para completar los vínculos y ejecutar las comprobaciones.

## 2026-12-01 — Sesión de trabajo individual — Arquitectura

Kevin García

- **Participación:** trabajo individual de Arquitectura.
- **Qué hice:** preparé el C4 nivel 3 de Inspecciones en blanco y negro y documenté la propiedad de los datos, el flujo de autorización y los criterios CAP/PACELC de cada servicio.
- **Decisiones:** mantuve la autorización REST síncrona de E1 como base y documenté como propuesta de E2 la ruta pública del Gateway. Dejé borradores locales de los ADR de Gateway, comunicación y despliegue para revisar con el equipo.
- **Verificación realizada:** cotejé los componentes, las rutas y la propiedad de los datos con los controladores y esquemas SQL de E1. Comprobé las siete conexiones del archivo editable, los dos colores del PNG y los enlaces al C4 publicados en `main`.
- **Pendiente:** acordar con Diego las rutas, JWT y comprobaciones de salud. Revisar con Nixon los casos de falla y recuperación. La ejecución del Gateway y de Docker Compose queda pendiente.
- **Commits publicados:**
  - [`47730df`](https://github.com/NixonPiguave/TA-PFC-E2/commit/47730df) — C4 nivel 3 de Inspecciones.
  - [`435794e`](https://github.com/NixonPiguave/TA-PFC-E2/commit/435794e) — Arquitectura y CAP/PACELC de E2.

## 2026-12-01 — Sesión de trabajo individual — Líder de Desarrollo

Diego Giraldo

- **Participación** — Trabajo individual del Líder de Desarrollo.
- **Qué hice** — Preparé el contrato OpenAPI 3.0.3 del flujo de autorización e inicio de una inspección. Documenté la consulta de salud del Gateway, la ruta pública de inicio, la ruta interna de Inspecciones y la autorización en Turnos y Pagos. En el informe expliqué el versionado, los nombres de recursos, el formato de errores y tres operaciones representativas.
- **Decisiones** — Usé el prefijo `/api/v1` para la ruta pública y JSON para el intercambio. Documenté `Idempotency-Key` para repetir una solicitud sin duplicar el registro y `X-Request-Id` para correlacionar el recorrido entre servicios. La ruta pública exige JWT y la autorización en Turnos y Pagos usa una credencial interna.
- **Resultados** — Quedaron publicados `api/openapi.yaml` y `docs/secciones/04-contrato-api.tex`. El contrato especifica HTTP 201 para un inicio nuevo, HTTP 200 para una repetición válida y HTTP 401 cuando falta el JWT en la ruta pública.
- **Verificación realizada** — Con apoyo de Codex, se validó el contrato con Redocly CLI 1.34.5 sin errores ni advertencias. La validación cubrió el archivo OpenAPI. Queda pendiente comprobar los códigos y cuerpos de respuesta con los contenedores en ejecución.
- **Problemas y resolución** — La validación inicial advirtió que faltaba un servidor global y que las rutas públicas usaban `localhost`. Se declaró un servidor local común en `127.0.0.1:8080`, se conservaron los servidores internos por ruta y se repitió la validación.
- **Commits publicados**
  - [`69342b4`](https://github.com/NixonPiguave/TA-PFC-E2/commit/69342b4c8abf95b103dff1c56471c3bab0e742d2) — Contrato OpenAPI de la prueba.
  - [`431cc72`](https://github.com/NixonPiguave/TA-PFC-E2/commit/431cc721b595d64938ebb1d27b0d4605c574b9d2) — Reglas de diseño del API.
- **Dependencias** — Revisar con Kevin las rutas y la paginación del contrato completo. Cotejar con Nixon las operaciones y los requisitos de la matriz. Ejecutar la prueba con Kevin y entregar las capturas para que Nixon compruebe la correspondencia con OpenAPI.

## 2026-12-01 — Sesión de trabajo individual — Responsable de Documentación
Allison Michelle Mera Jumbo
- **Participación:** Trabajo individual de la responsable de Documentación.
- **Qué hice:** Dividí el informe en archivos separados dentro de `docs/secciones/`, uno por cada parte de la entrega, con el nombre del responsable al inicio de cada archivo. Moví la portada a `00-portada.tex` y dejé `informe.tex` solo con el preámbulo y la lista de `\input`. Cambié el encabezado y los datos del PDF, que todavía decían "Calidad", para que correspondan al documento del equipo. Agregué el `.gitignore` en la raíz.
- **Decisiones:** Separé el documento por secciones para que cada integrante edite solo su archivo y no haya conflictos al subir cambios. Seguí el orden de los entregables del enunciado. Mantuve sin cambios el párrafo de Alcance de Calidad, la matriz y el plan de verificación de Nixon, y quedé en consultarle qué hacer con ese párrafo.
- **Resultados:** 14 archivos en `docs/secciones/` (de `00-portada.tex` a `13-uso-ia.tex`) incluidos desde `informe.tex`, índice general y `.gitignore` con los auxiliares de LaTeX y el archivo `.env`.
- **Verificación realizada:** Compilé con pdfLaTeX → Biber → pdfLaTeX → pdfLaTeX y revisé que el PDF mostrara la portada, el índice y las secciones; salió con 10 páginas. Revisé con `git status` que solo se subieran mis archivos y no los auxiliares. Con apoyo de Claude revisé la estructura de las secciones y los comandos.
- **Problemas y resolución:** El script para crear los archivos falló porque lo corrí en CMD; lo repetí en PowerShell y se crearon bien. Después de compilar, los auxiliares (`.aux`, `.log`, `.toc`, etc.) aparecían como archivos sin seguimiento porque no existía el `.gitignore` que menciona el README; lo creé y dejaron de aparecer.
- **Commits publicados:**
  - [`44cec32`](https://github.com/NixonPiguave/TA-PFC-E2/commit/44cec328d604afc49d696fc906e1c809724cdf4e) — Agrega gitignore y modulariza el informe.tex
- **Dependencias:** Que cada integrante pase su contenido a su archivo de `docs/secciones/` y conseguir el `.tex` y el `.bib` de la E1 para integrar el documento acumulativo.


## 2026-12-02 — Sesión de trabajo individual — Responsable de Calidad
Nixon Antonio Piguave Montaño
- **Participación:** trabajo individual del responsable de Calidad.
- **Qué hice:** revisé el contrato OpenAPI publicado, lo contrasté con el plan y preparé un verificador reproducible de estructura, referencias y ejemplos. Incorporé la revisión al informe, actualicé los vínculos documentales de la matriz y elaboré siete riesgos con mitigaciones y comprobaciones.
- **Decisiones:** mantuve el contrato y los archivos de Arquitectura y Desarrollo sin cambios. Diferencié la validez estructural del contrato, las observaciones de documentación y las pruebas pendientes del sistema.
- **Resultados:** cuatro operaciones y treinta respuestas inventariadas; cero errores estructurales y treinta y tres ejemplos válidos. Registré cuatro observaciones sobre el rechazo por falta de permiso, los ejemplos completos de éxito, la frontera interna y la correlación en errores. Guardé el resultado original y actualicé el informe y sus fuentes.
- **Verificación realizada:** ejecuté el verificador y la interfaz de línea de comandos de openapi-spec-validator; contrasté los identificadores de casos y las evidencias. Compilé el informe con pdfLaTeX y Biber y revisé el PDF. La ejecución de servicios, Docker, JWT real y mediciones permanece pendiente.
- **Problemas y resolución:** el contrato tiene estructura válida, pero requiere acuerdos y documentación adicionales para cerrar las observaciones. Los registré para revisión con Arquitectura y Desarrollo; no modifiqué sus decisiones ni presenté como ejecutados los casos pendientes.
- **Commits publicados:**
  - [b72d781](https://github.com/NixonPiguave/TA-PFC-E2/commit/b72d7811ae9b73ef9cdbfa32d88ba8979e57acd4) — Verificacion del contrato OpenAPI y documento riesgos de calidad de E2
- **Dependencias:** resolver las observaciones con el equipo y disponer de la prueba de concepto para contrastar el contrato con las respuestas reales.

## 2026-12-02 — Sesión de trabajo individual — Líder de Desarrollo
Diego Giraldo
- **Participación** — Trabajo individual del Líder de Desarrollo en la documentación de seguridad y el Gateway de la prueba de concepto.
- **Qué hice** — Completé `docs/secciones/06-seguridad.tex` con el flujo de emisión, verificación y renovación del JWT de demostración. Incorporé `gateway/server.mjs` para recibir `POST /api/v1/inspecciones`, validar el token y reenviar la solicitud a `POST /inspecciones`. También publiqué `gateway/token.mjs` para generar y verificar los tokens de la prueba.
- **Decisiones** — Usé un JWT HS256 de cinco minutos para la entrada pública y una credencial separada para la comunicación de Inspecciones con Turnos y Pagos. El Gateway conserva `Idempotency-Key` al reenviar la solicitud. La clave de firma se obtiene de la variable de entorno `RTV_JWT_KEY`.
- **Resultados** — Quedaron publicados la sección de seguridad y los dos módulos del Gateway. El código incluye la ruta de salud, el rechazo `401` cuando falta una credencial válida y el manejo de fallos al comunicarse con Inspecciones.
- **Verificación realizada** — Con apoyo de Codex, se comprobó que los dos archivos publicados coincidían con los de la copia local y que ambos pasaban `node --check`. Queda pendiente comprobar el arranque en Docker Compose y contrastar las respuestas HTTP observadas con OpenAPI.
- **Problemas y resolución** — La configuración de Compose y los servicios aún deben incorporarse a `main` para poder comprobar el flujo completo. La verificación de esta sesión quedó limitada a los módulos publicados. También quedó pendiente acordar la gestión de credenciales de usuario y la rotación de claves para el diseño final.
- **Commits publicados**
  - [c5ecfda](https://github.com/NixonPiguave/TA-PFC-E2/commit/c5ecfda2c94119dda65a0f18cf26adf3a160e9d9) — Documento la emisión del JWT y la autenticación entre servicios.
  - [9fdd839](https://github.com/NixonPiguave/TA-PFC-E2/commit/9fdd83970938f5c08ac73e5bb598f12ed0547a26) — Integro el Gateway y los servicios RTV en Docker Compose. Este commit incorpora `gateway/server.mjs`.
  - [9d4923b](https://github.com/NixonPiguave/TA-PFC-E2/commit/9d4923b76a66d337adf33cb5bf75291b0dfb0ffb) — Integro el Gateway y los servicios RTV en Docker Compose. Este commit incorpora `gateway/token.mjs`.
- **Dependencias** — Integrar con Kevin los Dockerfiles, Compose y los microservicios. Una vez levantado el entorno, comprobar con Nixon las respuestas con y sin JWT, contrastarlas con OpenAPI y guardar las capturas de ejecución.


## 2026-12-02 — Sesión de trabajo individual — Responsable de Documentación
Allison Michelle Mera Jumbo
- **Participación:** Trabajo individual de la responsable de Documentación.
- **Qué hice:** Registré en la bitácora mi sesión del 1 de diciembre. Revisé la referencia que propuso Diego (Blinowski et al., 2022) e integré en `docs/referencias.bib` las ocho referencias de la Entrega 1, más la de Lercher et al. (2024) que Kevin citaba en `docs/arquitectura/diseno-e2.md` y no estaba en el `.bib`. Unifiqué el formato de todas las entradas. Después completé el registro de cambios en `docs/secciones/01-registro-cambios.tex`, comparando los ADR y el informe de E1 con lo publicado en E2.
- **Decisiones:** Mantuve las claves de cita de E1 para que sus citas funcionen al integrar ese contenido. En el registro de cambios incluí solo las decisiones que sí cambiaron: entrada por Gateway, JWT, contrato OpenAPI con `/api/v1`, nuevo tiempo de espera del Gateway y una base por servicio en Docker Compose.
- **Resultados:** `referencias.bib` con 11 entradas (8 de E1 y 3 nuevas de E2), diez de ellas artículos con DOI. Tabla del registro de cambios con cinco decisiones modificadas y el ADR de cada una.
- **Verificación realizada:** Con apoyo de Claude comparé los DOI con sus registros en Crossref y contrasté E1 con E2 para el borrador del registro de cambios; revisé el contenido contra los ADR de E1 y E2. Compilé con pdfLaTeX → Biber → pdfLaTeX → pdfLaTeX sin errores.
- **Problemas y resolución:** La referencia de Blinowski et al. ya estaba en E1, así que no cuenta como nueva; se lo avisé a Diego. También vi que ADR-003 está como "Gateway", pero el enunciado lo pide para la descomposición en servicios; se lo comuniqué a Kevin para renumerar.
- **Commits publicados:**
  - [`2f3f596`](https://github.com/NixonPiguave/TA-PFC-E2/commit/2f3f596) — Registre la sesión del 1 de diciembre en la bitácora y agregue la referencia de Blinowski
  - [`ea1b07b`](https://github.com/NixonPiguave/TA-PFC-E2/commit/ea1b07b) — Integre las referencias de E1 al bib, unifique su formato y agregue la de Lercher
  - [`271a692`](https://github.com/NixonPiguave/TA-PFC-E2/commit/271a692) — Complete el registro de cambios de E1 a E2 con los cambios del Gateway, JWT, contrato, tiempos de espera y despliegue
- **Dependencias:** Una referencia nueva más; las observaciones del docente sobre E1 para completar el registro de cambios; integrar el contenido del `informe.tex` de E1.


## 2026-12-03 — Sesión de trabajo individual — Responsable de Documentación
Allison Michelle Mera Jumbo
- **Participación:** Trabajo individual de la responsable de Documentación.
- **Qué hice:** Integré el contenido de la Entrega 1 en el informe para que sea acumulativo, como pide el enunciado ("10 páginas nuevas además de las de la entrega 1"). Separé el `informe.tex` de E1 en 16 archivos dentro de `docs/secciones/e1/`, uno por sección, y copié sus 7 figuras a `docs/figuras/e1/`. Organicé `informe.tex` en dos partes: Parte I con la Entrega 1 y Parte II con la Entrega 2.
- **Decisiones:** Mantuve el texto de E1 sin cambios de redacción, porque ya fue entregado y revisado. Agregué el prefijo `e1:` a las etiquetas de E1, porque algunas coincidían con las de E2 (por ejemplo `sec:comunicacion`). Sumé al preámbulo los paquetes que usaba E1 (graphicx, tabularx, listings, xcolor, entre otros). Renombré "Tablero de issues.png" a `tablero-issues-e1.png` para evitar espacios en el nombre.
- **Resultados:** Informe de 69 páginas con la Entrega 1 completa en la Parte I y las secciones de E2 en la Parte II. Las citas de E1 se resuelven con el `referencias.bib` integrado el día anterior.
- **Verificación realizada:** Con apoyo de Claude separé el `.tex` de E1, renombré las etiquetas y probé la compilación. Compilé con pdfLaTeX → Biber → pdfLaTeX → pdfLaTeX, más una pasada adicional porque biblatex pedía volver a compilar. Revisé que no quedaran errores ni referencias sin resolver y que el índice mostrara las dos partes.
- **Problemas y resolución:** Al hacer `git pull` llegó un cambio de Nixon en `informe.tex` (su párrafo de Alcance de Calidad y la revisión del Gateway); comprobé que la versión nueva lo conservaba antes de reemplazar el archivo.
- **Commits publicados:**
  - [`81a68ff`](https://github.com/NixonPiguave/TA-PFC-E2/commit/81a68ff) — Integre el contenido de E1 al informe acumulativo en una Parte I con sus figuras
- **Dependencias:** Contenido de las secciones 07, 08, 10 y 11 de E2; la prueba de concepto (Compose, Dockerfiles y `.env.example`) para las capturas y el video; una referencia nueva más.

## 2026-12-03 — Sesión de trabajo individual — Líder de Desarrollo
Diego Giraldo
- Participación — Trabajo individual en la preparación del despliegue local de la prueba de concepto.
- Qué hice — Publiqué docker-compose.yml, .env.example y .dockerignore. Agregué los Dockerfiles del Gateway, Inspecciones y Turnos y Pagos. Incorporé el pom.xml raíz y el módulo Maven soporte-http/, que contiene las clases Api.java y Claves.java compartidas por los servicios.
- Decisiones — Configuré Compose con un Gateway, dos microservicios y una instancia PostgreSQL por servicio. Dejé el Gateway como único punto de entrada publicado en el equipo anfitrión y usé .env.example como plantilla para configurar las credenciales localmente.
- Resultados — Quedaron en main la configuración de Compose, los tres Dockerfiles, el pom.xml raíz y el módulo HTTP compartido.
- Verificación realizada — Con apoyo de Codex, revisé el árbol de main y confirmé que esos archivos estaban publicados. Al comparar los Dockerfiles con el contenido de src/, identifiqué que todavía faltaban los archivos necesarios para construir los dos microservicios desde un clon limpio.
- Problemas y resolución — Los Dockerfiles ya están publicados, pero la construcción de ambos servicios sigue pendiente hasta incorporar sus pom.xml, el código Java y los recursos SQL, incluido demo.sql de Turnos y Pagos.
- Commits publicados
 - **Commits publicados**
  - [8b79efb](https://github.com/NixonPiguave/TA-PFC-E2/commit/8b79efb) — Incorporé `docker-compose.yml`.
  - [1e18fb6](https://github.com/NixonPiguave/TA-PFC-E2/commit/1e18fb6) — Agregué `.env.example`.
  - [59546ad](https://github.com/NixonPiguave/TA-PFC-E2/commit/59546ad) — Agregué `.dockerignore`.
  - [1ef23f7](https://github.com/NixonPiguave/TA-PFC-E2/commit/1ef23f7) — Publiqué el Dockerfile del Gateway.
  - [0fd29a4](https://github.com/NixonPiguave/TA-PFC-E2/commit/0fd29a4) — Publiqué el Dockerfile de Inspecciones.
  - [eaab9d2](https://github.com/NixonPiguave/TA-PFC-E2/commit/eaab9d2) — Publiqué el Dockerfile de Turnos y Pagos.
  - [f3c10a8](https://github.com/NixonPiguave/TA-PFC-E2/commit/f3c10a8) — Agregué el `pom.xml` raíz.
  - [25ba758](https://github.com/NixonPiguave/TA-PFC-E2/commit/25ba758) — Agregué el módulo `soporte-http/`.
- Dependencias — Incorporar el código y los recursos de los dos servicios, actualizar los pasos de arranque del README y levantar la prueba con Kevin. Después, contrastar con Nixon las respuestas del Gateway con OpenAPI y guardar las capturas de ejecución.

## 2026-12-03 — Sesión de trabajo individual — Responsable de Calidad
Nixon Antonio Piguave Montaño
- **Participación:** trabajo individual del responsable de Calidad.
- **Qué hice:** revisé el código del Gateway y del emisor de JWT frente al contrato OpenAPI y los ADR publicados. Incorporé al informe la correspondencia entre rutas, autenticación, cuota, tamaño del cuerpo, reenvío y manejo de fallas. Actualicé el plan y los riesgos con los parámetros identificados.
- **Decisiones:** centré el aporte en la revisión estática del código disponible. Separé sus resultados de los ensayos del sistema y mantuve la ejecución de las pruebas como actividad personal con evidencias reales.
- **Resultados:** documenté doce puntos de inspección estática con sus fuentes y huellas de archivos. Precisé los criterios de JWT, la cuota global de 60 solicitudes por minuto y el plazo saliente de cinco segundos. Añadí VC-E2-19 para comprobar el límite de 16384 bytes y actualicé las fuentes y el PDF del informe.
- **Verificación realizada:** contrasté el código con OpenAPI y ADR-003 y ADR-004. Compilé el informe con pdfLaTeX y Biber, revisé el PDF y comprobé que la subida conservara el contenido de mis compañeros. Esta sesión no incluyó arranque de servicios ni llamadas HTTP.
- **Problemas y resolución:** corregí un desbordamiento de texto en la tabla del registro de cambios mediante puntos de corte tipográfico, conservando la redacción original.
- **Commits publicados:**
  - [a5355c1](https://github.com/NixonPiguave/TA-PFC-E2/commit/a5355c1bc691663d5e8881401ac63779ebe1ff0c) — Documento la revisión de Calidad del Gateway y actualizo sus criterios de verificación
- **Dependencias:** ejecutar personalmente los escenarios cuando el entorno completo esté disponible y guardar las respuestas, capturas y datos observados para contrastarlos con el contrato.

## 2026-12-04 — Integración y ejecución de la prueba de concepto — Líder de Desarrollo

Diego Giraldo

- **Participación** — Trabajo individual de integración y ejecución de la prueba de concepto.
- **Qué hice** — Incorporé el código Java, la configuración Maven y los recursos SQL de Inspecciones y Turnos y Pagos. Agregué los datos ficticios de Turnos y Pagos y ejecuté la prueba desde un clon nuevo en Windows PowerShell.
- **Decisiones** — Usé un proyecto de Compose con volúmenes nuevos para comprobar la primera creación de una inspección. Usé el turno `101` para la llamada autenticada y el `102` para la llamada sin JWT. Conservé el token en una variable de PowerShell para mantener su valor fuera de las capturas.
- **Problemas y resolución** — El servicio de Turnos y Pagos se había publicado en `src/turnos-pago/`. Retiré esa carpeta e incorporé el servicio en `src/turnos-pagos/`, que es la ruta que usan Docker Compose y Maven.
- **Verificación realizada** — Ejecuté `docker compose up --build -d --wait` y comprobé con `docker compose ps` que los cinco contenedores estaban saludables. Validé `api/openapi.yaml` con Redocly CLI 1.34.5. El Gateway devolvió `201 Created` con JWT para el turno `101` y `401 Unauthorized` con `CREDENCIAL_INVALIDA` al enviar la solicitud sin JWT.
- **Resultados** — Publiqué las cuatro capturas en `evidencias/ejecución/`. Incluyen usuario, máquina, fecha y hora de la ejecución.
- **Commits publicados**
  - [98a2f70](https://github.com/NixonPiguave/TA-PFC-E2/commit/98a2f70) — Incorporé el código y la configuración de Inspecciones.
  - [a3d652c](https://github.com/NixonPiguave/TA-PFC-E2/commit/a3d652c) — Incorporé inicialmente el código y los datos de Turnos y Pagos.
  - [5e1b78f](https://github.com/NixonPiguave/TA-PFC-E2/commit/5e1b78f) — Retiré la carpeta `src/turnos-pago/`.
  - [d10a69a](https://github.com/NixonPiguave/TA-PFC-E2/commit/d10a69a) — Incorporé Turnos y Pagos en `src/turnos-pagos/`.
  - [4a3b0c9](https://github.com/NixonPiguave/TA-PFC-E2/commit/4a3b0c9) — Publiqué las evidencias de ejecución de la prueba de concepto.
- **Dependencias** — Incorporar al README los pasos de reproducción y cotejar con Nixon las respuestas observadas y el contrato OpenAPI para cerrar la sección 10 del informe.

## 2026-12-04 — Documentación y verificación del despliegue — Arquitecto

Kevin García

- **Aporte:** incorporé al [README](https://github.com/NixonPiguave/TA-PFC-E2/commit/c083e07) los pasos de ejecución y completé las [secciones de contenerización y resiliencia](https://github.com/NixonPiguave/TA-PFC-E2/commit/ae98cb0). Actualicé los ADR de separación de servicios, comunicación y despliegue.
- **Verificación:** con Docker Compose, los cinco contenedores quedaron saludables. Redocly validó OpenAPI. El Gateway devolvió HTTP 201 con JWT y HTTP 401 sin JWT. Al repetir la solicitud autenticada con la misma clave, devolvió HTTP 200 con los mismos identificadores.
- **Pendiente:** revisar con Nixon la recuperación tras una caída de Turnos y Pagos.

## 2026-12-04 — Recuperación y persistencia — Arquitecto

Kevin García

- **Verificación:** con apoyo de Codex, comprobé la caída de Turnos y Pagos y la recuperación con la misma clave. La solicitud fallida devolvió HTTP 504. Tras recuperar el servicio, el cuarto intento devolvió HTTP 201 y la repetición devolvió HTTP 200 con los mismos identificadores.
- **Persistencia:** comparé diez inspecciones y sus diez autorizaciones antes y después de reiniciar los servicios y sus bases. Los registros coincidieron.
- **Aislamiento:** los microservicios y sus bases carecen de puertos publicados. Comprobé el rechazo de conexiones a 8081 y 8082 desde el anfitrión.
- **Resultados:** evidencias/kevin/pruebas-2026-12-04.json.


## 2026-12-04 — Sesión de trabajo individual — Responsable de Calidad
Nixon Antonio Piguave Montaño

- **Participación:** trabajo individual del responsable de Calidad.
- **Qué hice:** contrasté las evidencias de integración de Desarrollo y Arquitectura con el contrato OpenAPI y documenté sus resultados. Completé las cuatro referencias nuevas de E2, para un total de doce. Ejecuté personalmente las pruebas del Gateway y las consultas finales de las bases de datos, conservé las capturas y respuestas originales e incorporé al informe mis resultados y aportes. Fundamenté la probabilidad de los siete riesgos de E2 mediante sus desencadenantes, controles y evidencias; incorporé una escala común y la tabla de justificaciones al informe.
- **Decisiones:** mantuve diferenciadas las pruebas ejecutadas por mis compañeros y las que realicé personalmente. Dejé la ampliación de la matriz de trazabilidad para cuando Arquitectura y Desarrollo publiquen el diseño de los servicios y las rutas correspondientes. Valoré como bajos R-E2-01, R-E2-03 y R-E2-06 bajo las condiciones comprobadas, y mantuve los otros cuatro en nivel medio. Traté las probabilidades como estimaciones cualitativas del riesgo residual.
- **Verificación realizada:** comprobé los cinco contenedores saludables y validé OpenAPI sin errores. Ejecuté ocho solicitudes HTTP: inicio con JWT (201), rechazo sin JWT (401), repetición con la misma clave (200), pago pendiente (409), solicitud inválida (400), turno inexistente (404), turno no habilitado (409) y cuerpo excesivo (413). Las consultas finales mostraron una inspección y una autorización para el turno 101, sin registros adicionales. Contrasté las respuestas guardadas con OpenAPI mediante el verificador de evidencias, con ocho casos conformes. Contrasté las justificaciones con Compose, los esquemas SQL, el Gateway y las evidencias conservadas. Compilé el informe actualizado sin advertencias ni referencias indefinidas y revisé visualmente las páginas modificadas.
- **Resultados:** publiqué las evidencias originales, las respuestas HTTP, las consultas finales y el verificador de archivos. Actualicé el plan, los riesgos, la prueba de concepto y el índice de evidencias. Revisé las referencias, compilé y revisé el PDF e incorporé mi aporte y mi declaración de uso de IA en sus secciones correspondientes. Actualicé la observación de probabilidades en el registro de cambios a «Aplicada en E2» y publiqué el PDF actualizado de 80 páginas.
- **Problemas y resolución:** comprobé que repetir la solicitud con la misma clave conserva los identificadores sin duplicar registros y que los rechazos ensayados no agregan inspecciones ni autorizaciones. Contrasté los archivos de integración con la versión publicada para conservar los aportes del equipo.
- **Commits publicados:**
  - [30e3485](https://github.com/NixonPiguave/TA-PFC-E2/commit/30e3485f90b520e43bf72ccc5f1af60c35b49614) — Agrego las evidencias de integración y completo las referencias de E2
  - [73729e3](https://github.com/NixonPiguave/TA-PFC-E2/commit/73729e303454e5281736019a470db71b403859b0) — Registro mis pruebas manuales del Gateway y verifico sus resultados
  - [4617531](https://github.com/NixonPiguave/TA-PFC-E2/commit/4617531ad412a8aa159ec9b5bc53bd42b8b9f83c) — Justifico la probabilidad de los riesgos de calidad
- **Dependencias:** completar la trazabilidad con el diseño que publique el equipo.

## 2026-12-04 — Sesión de trabajo individual — Responsable de Documentación
Allison Michelle Mera Jumbo
- **Participación:** Trabajo individual de la responsable de Documentación.
- **Qué hice:** Revisé la calificación de la Entrega 1 y apliqué sus observaciones en el documento acumulativo. Corregí el nombre de la facultad en la portada, aclaré en el contexto de E1 que la entrevista se hizo el semestre anterior y que no se conserva un acta, y corregí mi fila de la declaración de IA de E1. Agregué como trabajo relacionado el artículo de Tapak et al. (2023), sobre el sistema de revisión técnica de Eslovaquia. En el registro de cambios agregué la tabla con cada observación del docente, su estado y la acción o la razón. También completé mi fila en la tabla de aportes y mi declaración de uso de IA de E2.
- **Decisiones:** Con el acuerdo del equipo, dejé la entrevista como antecedente sin acta en lugar de quitarla, porque sí se realizó pero no hay documento que la respalde. Busqué un trabajo relacionado que fuera un sistema real de revisión técnica, como pidió el docente, y que además sirviera como referencia nueva.
- **Resultados:** `referencias.bib` con 13 entradas; registro de cambios con las seis observaciones del docente sobre E1; informe compilado con 81 páginas.
- **Verificación realizada:** Con apoyo de Claude busqué el artículo de Tapak y comprobé su DOI y sus datos en Crossref. Compilé con pdfLaTeX → Biber → pdfLaTeX (tres pasadas) y revisé que no hubiera errores ni referencias sin resolver.
- **Problemas y resolución:** Antes de subir mis cambios, Nixon había agregado otra referencia al `.bib`. Para no borrarla, descarté mi copia local del `.bib`, hice `git pull` y agregué la referencia de Tapak al final del archivo actualizado. También subí el párrafo de Tapak antes de reescribirlo, así que lo corregí en un commit aparte.
- **Commits publicados:**
  - [`ea1bf7f`](https://github.com/NixonPiguave/TA-PFC-E2/commit/ea1bf7f) — Corregí el nombre de la facultad en la portada y aclaré el origen de la entrevista de E1
  - [`cd67d78`](https://github.com/NixonPiguave/TA-PFC-E2/commit/cd67d78) — Agregué a Tapak et al. como trabajo relacionado
  - [`e38cbe8`](https://github.com/NixonPiguave/TA-PFC-E2/commit/e38cbe8) — Registré las observaciones del docente sobre E1 en el registro de cambios
  - [`d1a4e6f`](https://github.com/NixonPiguave/TA-PFC-E2/commit/d1a4e6f) — Redacción del párrafo del trabajo de Tapak
  - [`8307648`](https://github.com/NixonPiguave/TA-PFC-E2/commit/8307648) — Completé mi fila en la tabla de aportes
  - [`3d69fa6`](https://github.com/NixonPiguave/TA-PFC-E2/commit/3d69fa6) — Agregué mi declaración de uso de IA en la Entrega 2
- **Dependencias:** Fotografías de la sesión de diseño, video de la entrega, enlace del video en el README, filas de Kevin y Diego en la tabla de aportes y PDF de una página para el SGA.

## 2026-12-05 — Sesión de trabajo individual — Responsable de Calidad
Nixon Antonio Piguave Montaño

- **Participación:** trabajo individual del responsable de Calidad.
- **Qué hice:** actualicé la revisión del contrato OpenAPI y contrasté los permisos acordados por Arquitectura y Desarrollo. Ajusté el plan de verificación, los riesgos relacionados, el índice de evidencias y mi fila de aportes. Conservé los registros anteriores con sus fechas.
- **Decisiones:** distinguí la autenticación implementada del control por rol y la identidad del consumidor descritos en el diseño. Incorporé Inspector RTV y el rechazo 403 previsto a sus criterios de verificación. Conservé la matriz de trazabilidad en su estado actual.
- **Verificación realizada:** validé cuatro operaciones, treinta respuestas, 36 referencias locales y 39 ejemplos sin errores. Comprobé los seis ejemplos completos de éxito y la igualdad de cada par 200/201. Volví a contrastar las ocho respuestas originales del 4 de diciembre con el contrato actualizado: ocho casos conformes. Esta sesión corresponde a revisión estática y contraste de archivos conservados.
- **Resultados:** registré la revisión en `evidencias/calidad/2026-12-05/`, actualicé el informe y publiqué el PDF compilado y revisado. Los cambios conservaron el código de los servicios, el contrato y los aportes de mis compañeros. Preparé el guion y la selección de secciones y capturas para explicar mi parte en el video.
- **Problemas y resolución:** di por resuelta C-E2-02 al comprobar los seis ejemplos completos de éxito. Documenté por separado el acuerdo de permisos, su correspondencia con el contrato y la correlación de errores, manteniendo el alcance de cada comprobación.
- **Commits publicados:**
  - [333a91b](https://github.com/NixonPiguave/TA-PFC-E2/commit/333a91b316e99601f7b4a5b1a936fc79567860f0) — Actualizo la revisión de Calidad del contrato y los permisos acordados
- **Issues y tablero:** [issue #11](https://github.com/NixonPiguave/TA-PFC-E2/issues/11), asignado a mi usuario y cerrado como completado por la revisión realizada; incorporado en **Done** al [tablero RTV](https://github.com/users/NixonPiguave/projects/1).


## 2026-12-05 — Sesión de trabajo individual y sesión de diseño del equipo — Responsable de Documentación
Allison Michelle Mera Jumbo
- **Participación:** Trabajo individual de la responsable de Documentación y sesión de diseño por Discord con el equipo (21:57).
- **Qué hice:** Agregué a la sección de evidencias las cuatro capturas de ejecución como figuras del informe, porque estaban en el repositorio pero no aparecían en el PDF. Actualicé el README con la nueva estructura de `docs/`, la lista completa de paquetes y la pasada adicional de pdfLaTeX, y agregué `target/` al `.gitignore`. Uní los videos de los cuatro integrantes en el orden Arquitectura, Desarrollo, Calidad y Documentación, lo subí a YouTube y agregué su enlace en el README. Preparé y subí al SGA el PDF de una página con los datos del equipo y la URL del repositorio. Después de la sesión de diseño, agregué a la sección de evidencias las capturas de la sesión y el bosquejo a mano de Kevin.
- **Decisiones:** Copié las capturas a `docs/figuras/evidencias/` para no depender de la carpeta `evidencias/ejecución/`, cuyo nombre tiene tilde y puede fallar al compilar en Windows. En el texto de la sesión indiqué que dos integrantes participaron con la cámara apagada.
- **Resultados:** Informe de 87 páginas con las evidencias de ejecución y de la sesión de diseño; README con el enlace del video; PDF del SGA de una página, con la facultad corregida y la URL en una sola línea.
- **Verificación realizada:** Compilé con pdfLaTeX → Biber → pdfLaTeX (tres pasadas) sin errores ni referencias sin resolver. Comprobé que el video se abre sin iniciar sesión.
- **Problemas y resolución:** Al subir el enlace del video, `git pull --rebase` no me dejaba continuar por cambios sin guardar en el PDF compilado; los descarté y volví a sincronizar.
- **Commits publicados:**
  - [`3b3de45`](https://github.com/NixonPiguave/TA-PFC-E2/commit/3b3de45) — Capturas de ejecución como figuras en la sección de evidencias
  - [`86be425`](https://github.com/NixonPiguave/TA-PFC-E2/commit/86be425) — Actualización del README
  - [`0c8bcc0`](https://github.com/NixonPiguave/TA-PFC-E2/commit/0c8bcc0) — `target/` en el `.gitignore` y ajuste del README
  - [`31c24d1`](https://github.com/NixonPiguave/TA-PFC-E2/commit/31c24d1) — Enlace del video en el README
  - [`87fdb93`](https://github.com/NixonPiguave/TA-PFC-E2/commit/87fdb93) — Capturas de la sesión de diseño y bosquejo de Kevin en evidencias
