"""Revisa el OpenAPI y sus ejemplos sin realizar solicitudes a los servicios."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import getpass
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import socket
import sys

try:
    import yaml
    from openapi_schema_validator import OAS30Validator
    from openapi_spec_validator import OpenAPIV30SpecValidator
except ImportError as error:
    raise SystemExit(
        "Instala las dependencias con: python -m pip install "
        "-r pruebas/requirements-calidad.txt"
    ) from error

HTTP_METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}


class UniqueSafeLoader(yaml.SafeLoader):
    """Evita que una clave YAML repetida oculte otra definición."""


def construct_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise ValueError(f"Clave YAML repetida: {key!r}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueSafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping
)


def walk(value, pointer=""):
    if isinstance(value, dict):
        yield pointer or "/", value
        for key, child in value.items():
            token = str(key).replace("~", "~0").replace("/", "~1")
            yield from walk(child, f"{pointer}/{token}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, f"{pointer}/{index}")


def target(document, reference):
    if not reference.startswith("#/"):
        raise ValueError(f"Referencia externa fuera del alcance: {reference}")
    value = document
    for token in reference[2:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def expand(value, document, chain=()):
    if isinstance(value, dict):
        if "$ref" in value:
            reference = value["$ref"]
            if reference in chain:
                raise ValueError(f"Referencia cíclica no expandible: {reference}")
            return expand(target(document, reference), document, (*chain, reference))
        return {key: expand(child, document, chain) for key, child in value.items()}
    if isinstance(value, list):
        return [expand(child, document, chain) for child in value]
    return value


def example_errors(example, schema, document):
    resolved = expand(schema, document)
    validator = OAS30Validator(resolved, format_checker=OAS30Validator.FORMAT_CHECKER)
    return [
        {"ruta_dato": "/".join(map(str, error.path)), "detalle": error.message}
        for error in validator.iter_errors(example)
    ]


def operations(document):
    result = []
    for path, item in document.get("paths", {}).items():
        for method, operation in item.items():
            if method.lower() in HTTP_METHODS:
                result.append((path, method.lower(), item, operation))
    return result


def inspect_document(document):
    references = []
    for pointer, node in walk(document):
        if "$ref" in node:
            target(document, node["$ref"])
            references.append({"ubicacion": pointer, "referencia": node["$ref"]})

    structural_errors = [
        {"ubicacion": "/".join(map(str, error.path)), "detalle": error.message}
        for error in OpenAPIV30SpecValidator(document).iter_errors()
    ]
    examples = []
    for pointer, node in walk(document):
        if "example" in node:
            if "schema" in node:
                schema = node["schema"]
                kind = "parametro" if "in" in node else "mensaje"
            elif any(key in node for key in ("type", "$ref", "allOf", "oneOf", "anyOf")):
                schema = {key: child for key, child in node.items() if key != "example"}
                kind = "campo"
            else:
                continue
            examples.append({
                "ubicacion": f"{pointer}/example",
                "tipo": kind,
                "errores": example_errors(node["example"], schema, document),
            })
        if "schema" in node and isinstance(node.get("examples"), dict):
            for name, example in node["examples"].items():
                example = expand(example, document)
                if "value" in example:
                    examples.append({
                        "ubicacion": f"{pointer}/examples/{name}/value",
                        "tipo": "parametro" if "in" in node else "mensaje",
                        "errores": example_errors(example["value"], node["schema"], document),
                    })

    inventory = []
    missing_success_examples = []
    missing_error_correlation = []
    for path, method, item, operation in operations(document):
        responses = operation.get("responses", {})
        inventory.append({
            "ruta": path,
            "metodo": method.upper(),
            "operationId": operation.get("operationId"),
            "seguridad": operation.get("security", document.get("security", [])),
            "servidores": operation.get("servers", item.get("servers", document.get("servers", []))),
            "respuestas": list(responses),
        })
        for status, response in responses.items():
            response = expand(response, document)
            if method == "post" and str(status).startswith("2"):
                for media_type, media in response.get("content", {}).items():
                    if "example" not in media and not media.get("examples"):
                        missing_success_examples.append({
                            "ruta": path, "metodo": method.upper(),
                            "http": str(status), "medio": media_type,
                        })
            if str(status).isdigit() and int(status) >= 400:
                headers = {key.lower() for key in response.get("headers", {})}
                if "x-request-id" not in headers:
                    missing_error_correlation.append({"ruta": path, "http": str(status)})

    observations = []
    public = document.get("paths", {}).get("/api/v1/inspecciones", {}).get("post")
    if public is not None and "403" not in public.get("responses", {}):
        observations.append({
            "id": "C-E2-01", "tipo": "coherencia_con_el_plan", "prioridad": "alta",
            "detalle": "La ruta pública no declara 403; VC-E2-05 contempla el rechazo de un JWT válido con rol insuficiente.",
            "ruta": "/api/v1/inspecciones", "pendiente": "Contrastar la respuesta por falta de permiso con la politica de seguridad y reflejar su estado en el contrato.",
        })
    if missing_success_examples:
        observations.append({
            "id": "C-E2-02", "tipo": "documentacion", "prioridad": "media",
            "detalle": "Faltan ejemplos completos de respuesta en el nivel de medio para éxitos POST; los esquemas sí contienen ejemplos de algunos campos.",
            "casos": missing_success_examples,
            "pendiente": "Añadir ejemplos completos acordes a cada respuesta 200/201.",
        })
    internal = document.get("paths", {}).get("/inspecciones", {}).get("post")
    if internal is not None and internal.get("security", document.get("security", [])) == []:
        observations.append({
            "id": "C-E2-03", "tipo": "decision_de_frontera", "prioridad": "alta",
            "detalle": "La operación interna de Inspecciones declara security: []; debe contrastarse con el aislamiento de red y VC-E2-13.",
            "pendiente": "Contrastar la identidad del consumidor y el aislamiento con la politica de acceso interno; probar llamadas permitidas y alternativas sin asumir una vulnerabilidad demostrada.",
        })
    if missing_error_correlation:
        observations.append({
            "id": "C-E2-04", "tipo": "observabilidad", "prioridad": "media",
            "detalle": "Las respuestas de error no documentan X-Request-Id, aunque las respuestas de éxito lo declaran.",
            "casos": missing_error_correlation,
            "pendiente": "Contrastar por respuesta y servicio el origen y la propagacion del identificador; distinguir la ausencia en el contrato del resultado de ejecucion.",
        })

    invalid_examples = sum(bool(example["errores"]) for example in examples)
    result = {
        "version_openapi": document.get("openapi"),
        "errores_estructurales": structural_errors,
        "referencias_locales_revisadas": len(references),
        "operaciones": inventory,
        "ejemplos": examples,
        "resumen": {
            "operaciones": len(inventory),
            "respuestas_documentadas": sum(len(item["respuestas"]) for item in inventory),
            "ejemplos_validados": len(examples),
            "ejemplos_invalidos": invalid_examples,
            "ejemplos_por_tipo": dict(Counter(example["tipo"] for example in examples)),
            "respuestas_post_sin_ejemplo_completo": len(missing_success_examples),
            "respuestas_error_sin_header_correlacion": len(missing_error_correlation),
            "observaciones_documentales": len(observations),
        },
        "observaciones": observations,
        "alcance": "Revisión estática del contrato y sus ejemplos; no se ejecutaron servicios ni solicitudes HTTP.",
    }
    result["estado"] = "INVALIDO" if structural_errors or invalid_examples else "VALIDO_CON_OBSERVACIONES" if observations else "VALIDO"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, default=Path("api/openapi.yaml"))
    parser.add_argument("--salida", type=Path, default=Path(".local/calidad"))
    parser.add_argument("--estricto", action="store_true", help="Devuelve 2 si quedan observaciones documentales.")
    args = parser.parse_args()
    raw = args.spec.read_bytes()
    metadata = {
        "fecha_local": datetime.now(timezone(timedelta(hours=-5))).isoformat(timespec="seconds"),
        "zona_horaria": "America/Guayaquil (UTC-5)",
        "equipo": socket.gethostname(), "usuario": getpass.getuser(),
        "sistema": platform.platform(), "python": platform.python_version(),
        "archivo": args.spec.as_posix(),
        "sha256_especificacion": hashlib.sha256(raw).hexdigest(),
        "sha256_verificador": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "herramientas": {package: version(package) for package in ("openapi-spec-validator", "openapi-schema-validator", "PyYAML")},
    }
    try:
        document = yaml.load(raw.decode("utf-8-sig"), Loader=UniqueSafeLoader)
        result = inspect_document(document)
    except Exception as error:
        result = {"estado": "ERROR_DE_REVISION", "error": f"{type(error).__name__}: {error}"}
    result = {"entorno": metadata, **result}
    args.salida.mkdir(parents=True, exist_ok=True)
    destination = args.salida / "contrato.json"
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Estado: {result['estado']}")
    if "resumen" in result:
        for name, value in result["resumen"].items():
            print(f"{name}: {value}")
    print(f"Resultado: {destination.as_posix()}")
    if result["estado"] in {"INVALIDO", "ERROR_DE_REVISION"}:
        return 1
    return 2 if args.estricto and result.get("observaciones") else 0


if __name__ == "__main__":
    sys.exit(main())
