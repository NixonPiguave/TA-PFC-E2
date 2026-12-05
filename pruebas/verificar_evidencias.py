"""Contrasta archivos de la ejecución manual con OpenAPI; no envía solicitudes HTTP."""

from __future__ import annotations
import argparse
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import re
import uuid

import yaml
from verificar_contrato import UniqueSafeLoader, example_errors

CASOS = [
    ('03-con-jwt', 201, None),
    ('04-sin-jwt', 401, 'CREDENCIAL_INVALIDA'),
    ('05-repeticion', 200, None),
    ('06-pago-pendiente', 409, 'PAGO_NO_CONFIRMADO'),
    ('08-solicitud-invalida', 400, 'SOLICITUD_INVALIDA'),
    ('09-turno-inexistente', 404, 'TURNO_INEXISTENTE'),
    ('10-turno-no-habilitado', 409, 'TURNO_NO_HABILITADO'),
    ('11-cuerpo-excesivo', 413, 'CUERPO_DEMASIADO_GRANDE'),
]


def leer(path):
    raw = path.read_bytes()
    encoding = 'utf-16' if raw.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig'
    return raw.decode(encoding)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--entrada', type=Path, required=True)
    parser.add_argument('--spec', type=Path, default=Path('api/openapi.yaml'))
    parser.add_argument('--salida', type=Path, required=True)
    args = parser.parse_args()
    spec = yaml.load(leer(args.spec), Loader=UniqueSafeLoader)
    contexto = json.loads(leer(args.entrada / 'contexto.json'))
    schemas = spec['paths']['/api/v1/inspecciones']['post']['responses']
    respuestas = []
    cuerpos = {}
    errores = []
    fuentes = [args.entrada / 'contexto.json']
    for name, expected_status, expected_code in CASOS:
        result = {'caso': name, 'http_esperado': expected_status, 'codigo_esperado': expected_code}
        try:
            headers_path = args.entrada / (name + '-cabeceras.txt')
            body_path = args.entrada / (name + '.json')
            headers_text = leer(headers_path)
            status = int(re.search(r'^HTTP/\S+\s+(\d{3})', headers_text, re.M).group(1))
            headers = {key.lower(): value.strip() for key, value in re.findall(r'^([^:\r\n]+):\s*([^\r\n]*)', headers_text, re.M)}
            body = json.loads(leer(body_path))
            cuerpos[name] = body
            schema = schemas[str(status)]['content']['application/json']['schema']
            faults = example_errors(body, schema, spec)
            if status != expected_status:
                faults.append({'detalle': f'HTTP observado {status}; esperado {expected_status}'})
            if expected_code and body.get('codigo') != expected_code:
                faults.append({'detalle': 'El código de negocio no coincide con el esperado.'})
            if headers.get('content-type', '').split(';')[0].lower() != 'application/json':
                faults.append({'detalle': 'Content-Type diferente de application/json.'})
            if name in {'03-con-jwt', '05-repeticion'}:
                if body.get('turnoId') != 101 or body.get('estado') != 'INICIADA':
                    faults.append({'detalle': 'Turno o estado de la inspección inesperado.'})
                try:
                    uuid.UUID(headers.get('x-request-id', ''))
                except ValueError:
                    faults.append({'detalle': 'X-Request-Id de éxito no es un UUID válido.'})
            if name == '04-sin-jwt' and headers.get('www-authenticate', '').lower() != 'bearer':
                faults.append({'detalle': 'WWW-Authenticate no indica Bearer.'})
            observed_at = parsedate_to_datetime(headers['date']).astimezone(timezone(timedelta(hours=-5))).isoformat()
            result.update({'http_observado': status, 'codigo_observado': body.get('codigo'), 'fecha_cabecera_en_ecuador': observed_at, 'errores': faults, 'conforme_al_criterio': not faults})
            fuentes += [headers_path, body_path]
            errores += [{'caso': name, **fault} for fault in faults]
        except (OSError, ValueError, KeyError, AttributeError) as error:
            result.update({'conforme_al_criterio': False, 'error': str(error)})
            errores.append({'caso': name, 'detalle': str(error)})
        respuestas.append(result)
    same = cuerpos.get('03-con-jwt') == cuerpos.get('05-repeticion') and '03-con-jwt' in cuerpos
    if not same:
        errores.append({'detalle': 'El inicio y la repetición no conservan el mismo recurso.'})
    registros = {}
    for filename in ['12-inspecciones-finales.txt', '12-autorizaciones-finales.txt']:
        try:
            path = args.entrada / filename
            rows = [line.strip() for line in leer(path).splitlines() if line.strip()]
            ok = rows == ['101|1']
            registros[filename] = {'filas_observadas': rows, 'un_registro_101_sin_registros_para_rechazos': ok}
            fuentes.append(path)
            if not ok:
                errores.append({'archivo': filename, 'detalle': 'El conjunto final no contiene exclusivamente 101|1.'})
        except OSError as error:
            registros[filename] = {'error': str(error)}
            errores.append({'archivo': filename, 'detalle': str(error)})
    result = {
        'tipo': 'CONTRASTE_DE_ARCHIVOS_DE_EJECUCION_MANUAL',
        'fecha_verificacion': datetime.now(timezone(timedelta(hours=-5))).isoformat(timespec='seconds'),
        'contexto_original': contexto,
        'herramientas': {name: version(name) for name in ['openapi-spec-validator', 'openapi-schema-validator', 'PyYAML']},
        'sha256_openapi': hashlib.sha256(args.spec.read_bytes()).hexdigest(),
        'sha256_verificador': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'fuentes_sha256': {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in fuentes},
        'respuestas': respuestas,
        'inicio_y_repeticion_identicos': same,
        'registros_finales': registros,
        'resumen': {'respuestas_revisadas': len(respuestas), 'respuestas_conformes': sum(row['conforme_al_criterio'] for row in respuestas), 'errores': len(errores)},
        'errores': errores,
        'alcance': 'Contraste de archivos producidos por la ejecución manual: estados, cuerpos, cabeceras y consultas finales conservadas. No ejecuta servicios, no mide rendimiento ni aprueba casos distintos de los registrados.',
    }
    args.salida.parent.mkdir(parents=True, exist_ok=True)
    args.salida.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result['resumen'], ensure_ascii=False))
    return 1 if errores else 0


if __name__ == '__main__':
    raise SystemExit(main())
