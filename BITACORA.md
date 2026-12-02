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
