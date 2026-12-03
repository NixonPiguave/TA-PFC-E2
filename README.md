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
  calidad/            Trazabilidad y verificación
  adr/                Decisiones de arquitectura
  diagramas/          Diagramas y archivos editables
  figuras/            Figuras del documento
evidencias/           Fotografías, capturas y registros de ejecución
```

Los archivos `.gitkeep` permiten conservar en Git las carpetas que todavía no contienen archivos. El registro de sesiones, decisiones y contribuciones se mantiene en `BITACORA.md`.

## Compilar el informe

Se necesita una distribución LaTeX, como MiKTeX o TeX Live, con pdfLaTeX, Biber y los paquetes del preámbulo: inputenc, fontenc, babel con español, lmodern, microtype, geometry, setspace, fancyhdr, array, booktabs, xltabular, hyperref, url, csquotes y biblatex con estilo IEEE.

Desde la raíz del repositorio:

```powershell
cd docs
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
biber informe
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
pdflatex -interaction=nonstopmode -halt-on-error informe.tex
```

El resultado es `docs/informe.pdf`. Deben conservarse `docs/referencias.bib` y los archivos incluidos mediante `\input`, en particular `docs/calidad/matriz-trazabilidad-e2.tex`. Los auxiliares de compilación están excluidos mediante `.gitignore`.

Las citas y la lista de referencias se generan desde `referencias.bib` con el formato IEEE de `biblatex`.

## Ejecutar el sistema

Las instrucciones de arranque, variables de entorno, datos de prueba y comprobación de servicios se documentarán al incorporar la configuración de Docker Compose.

## Presentación

El enlace al video de la entrega se incorporará después de grabar la presentación del equipo y la demostración de la prueba de concepto.


## Verificación de Calidad del contrato

El verificador revisa el contrato OpenAPI 3.0 y sus ejemplos explícitos sin arrancar servicios. Desde la raíz del repositorio, con Python 3.10 o posterior en PowerShell:

```powershell
python -m venv .venv-calidad
.\.venv-calidad\Scripts\python.exe -m pip install -r pruebas/requirements-calidad.txt
.\.venv-calidad\Scripts\python.exe pruebas/verificar_contrato.py --spec api/openapi.yaml --salida .local/calidad
```

El resultado se guarda en `.local/calidad/contrato.json`. El archivo conserva fecha, entorno, versiones, huellas de los archivos y resultados. Las evidencias publicadas se mantienen separadas de las nuevas ejecuciones locales.

El código de salida 1 identifica errores de estructura, ejemplos inválidos o una revisión que no pudo completarse. Sin esos errores se devuelve 0, manteniendo visibles las observaciones. Al añadir `--estricto`, se devuelve 2 si quedan observaciones documentales. Un resultado válido del contrato no demuestra que los servicios respondan conforme a él.
