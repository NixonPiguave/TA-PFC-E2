# RTV — Proyecto Fin de Curso · Entrega 2

Sistema distribuido para el Centro de Revisión Técnica Vehicular del Municipio de Valencia (CRTVMV), desarrollado en la asignatura Aplicaciones Distribuidas de la Universidad Técnica Estatal de Quevedo.

El proyecto organiza la atención vehicular en torno a las inspecciones y la gestión de turnos y pagos. La segunda entrega aborda la arquitectura de microservicios, el contrato del API REST, el API Gateway, la seguridad, la contenerización y su verificación mediante una prueba de concepto.

- **Periodo académico:** SPA 2026–2027.
- **Fecha de entrega:** 5 de diciembre de 2026.
- **Repositorio:** [TA-PFC-E2](https://github.com/NixonPiguave/TA-PFC-E2).

## Equipo

| Integrante | Rol |
|---|---|
| Kevin Garcia | Arquitecto |
| Diego Giraldo | Líder de Desarrollo |
| Nixon Piguave | Responsable de Calidad |
| Allison Mera Jumbo | Responsable de Documentación |

## Organización del repositorio

```text
src/
  inspecciones/       Servicio de Inspecciones
  turnos-pagos/       Servicio de Turnos y Pagos
gateway/              API Gateway
api/                  Contrato OpenAPI
docs/
  informe.tex         Archivo principal del informe
  informe.pdf         Informe compilado
  referencias.bib     Fuentes bibliográficas
  secciones/          Secciones de la Entrega 2, una por responsable
    e1/               Contenido de la Entrega 1 (Parte I del documento acumulativo)
  calidad/            Trazabilidad y verificación
  adr/                Decisiones de arquitectura
  diagramas/          Diagramas y archivos editables
  figuras/            Figuras del documento (e1/ y evidencias/)
evidencias/           Fotografías, capturas y registros de ejecución
```

Los archivos `.gitkeep` permiten conservar en Git las carpetas que todavía no contienen archivos. El registro de sesiones, decisiones y contribuciones se mantiene en `BITACORA.md`.

## Compilar el informe

Se necesita una distribución LaTeX, como MiKTeX o TeX Live, con pdfLaTeX, Biber y los paquetes del preámbulo: inputenc, fontenc, babel con español, lmodern, microtype, geometry, setspace, fancyhdr, array, booktabs, xltabular, tabularx, multirow, float, caption, enumitem, tocloft, xcolor, listings, graphicx, hyperref, url, csquotes y biblatex con estilo IEEE. MiKTeX instala automáticamente los paquetes que falten durante la primera compilación.

Desde la raíz del repositorio:

```powershell
cd docs
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
biber informe
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
```

El documento es extenso, por lo que se ejecuta una pasada adicional de pdfLaTeX para que el índice y las referencias cruzadas queden resueltos.

El resultado es `docs/informe.pdf`. Deben conservarse `docs/referencias.bib` y los archivos incluidos mediante `\input`, en particular `docs/calidad/matriz-trazabilidad-e2.tex`. Los auxiliares de compilación están excluidos mediante `.gitignore`.

Las citas y la lista de referencias se generan desde `referencias.bib` con el formato IEEE de `biblatex`.

## Ejecutar el sistema

Se necesita Docker Desktop con contenedores Linux, Docker Compose v2, PowerShell y el puerto local `8080` libre. Para validar OpenAPI con Redocly se necesita Node.js con npm.

### Levantar los servicios

Desde la raíz de un clon del repositorio, ejecuta estos bloques en la misma ventana de PowerShell. El archivo `.env` se genera una sola vez, contiene valores locales de prueba y se conserva fuera de Git.

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Get-Content .env.example | ForEach-Object {
        if ($_ -match '^([A-Z_]+)=$') {
            "$($Matches[1])=$([guid]::NewGuid().ToString('N'))$([guid]::NewGuid().ToString('N'))"
        }
    } | Set-Content -Encoding ascii .env
}

$proyecto = "rtv-e2-$(Get-Date -Format 'yyyyMMddHHmmss')"
docker compose -p $proyecto config --quiet
docker compose -p $proyecto up --build -d --wait
docker compose -p $proyecto ps
```

Deben aparecer cinco contenedores saludables: Gateway, Inspecciones, Turnos y Pagos, y sus dos bases PostgreSQL.

### Validar OpenAPI

```powershell
npx.cmd --yes @redocly/cli@1.34.5 lint api/openapi.yaml --extends minimal
```

### Probar el inicio de una inspección

Con volúmenes nuevos, el turno de prueba `101` permite iniciar una inspección. La llamada con JWT debe devolver `201 Created` y el estado `INICIADA`. La llamada sin JWT debe devolver `401 Unauthorized` y el código `CREDENCIAL_INVALIDA`.

```powershell
$url = 'http://127.0.0.1:8080/api/v1/inspecciones'
$token = (docker compose -p $proyecto exec -T gateway node token.mjs).Trim()

'{"turnoId":101}' | curl.exe -sS -i $url `
    -H "Authorization: Bearer $token" `
    -H 'Content-Type: application/json' `
    -H 'Idempotency-Key: evidencia-con-jwt-101' `
    --data-binary '@-'

'{"turnoId":102}' | curl.exe -sS -i $url `
    -H 'Content-Type: application/json' `
    -H 'Idempotency-Key: evidencia-sin-jwt-102' `
    --data-binary '@-'

Remove-Variable token
docker compose -p $proyecto down
```

El comando `down` conserva los volúmenes. Las capturas del 4 de diciembre están en [evidencias de ejecución](evidencias/ejecuci%C3%B3n/).

## Presentación

Video de la entrega (presentación de cada integrante y demostración de la prueba de concepto desde `docker compose up`): [https://youtu.be/8NhCJUOofnQ](https://youtu.be/8NhCJUOofnQ)

## Verificación de Calidad del contrato

El verificador revisa el contrato OpenAPI 3.0 y sus ejemplos explícitos sin arrancar servicios. Desde la raíz del repositorio, con Python 3.10 o posterior en PowerShell:

```powershell
python -m venv .venv-calidad
.\.venv-calidad\Scripts\python.exe -m pip install -r pruebas/requirements-calidad.txt
.\.venv-calidad\Scripts\python.exe pruebas/verificar_contrato.py --spec api/openapi.yaml --salida .local/calidad
```

El resultado se guarda en `.local/calidad/contrato.json`. El archivo conserva fecha, entorno, versiones, huellas de los archivos y resultados. Las evidencias publicadas se mantienen separadas de las nuevas ejecuciones locales.

El código de salida 1 identifica errores de estructura, ejemplos inválidos o una revisión que no pudo completarse. Sin esos errores se devuelve 0, manteniendo visibles las observaciones. Al añadir `--estricto`, se devuelve 2 si quedan observaciones documentales. Un resultado válido del contrato no demuestra que los servicios respondan conforme a él.

### Contrastar las evidencias de ejecución

Las respuestas HTTP y consultas originales de la sesión de Calidad están en `evidencias/calidad/2026-12-04/respuestas/`. Con las mismas dependencias Python, este comando contrasta estados, códigos, esquemas, repetición y conteos guardados:

```powershell
.\.venv-calidad\Scripts\python.exe pruebas/verificar_evidencias.py --entrada evidencias/calidad/2026-12-04/respuestas --salida .local/validacion-respuestas.json
```
El lector no envía solicitudes ni levanta servicios. Su salida se limita a los archivos conservados y los criterios descritos en el informe; devuelve 1 cuando detecta un incumplimiento.
