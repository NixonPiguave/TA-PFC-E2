import { createServer } from 'node:http';
import { verify } from './token.mjs';

const target = process.env.INSPECCIONES_URL ?? 'http://127.0.0.1:8082';
let windowEnds = 0;
let requests = 0;
const send = (res, status, codigo) => res.writeHead(status, {
  'content-type': 'application/json',
}).end(JSON.stringify({ codigo }));

createServer(async (req, res) => {
  if (req.method === 'GET' && req.url === '/salud') return send(res, 200, 'OK');
  if (req.method !== 'POST' || req.url !== '/api/v1/inspecciones') {
    return send(res, 404, 'RUTA_INEXISTENTE');
  }
  const now = Date.now();
  if (now >= windowEnds) {
    windowEnds = now + 60_000;
    requests = 0;
  }
  if (++requests > 60) {
    res.setHeader('retry-after', Math.ceil((windowEnds - now) / 1000));
    return send(res, 429, 'LIMITE_SOLICITUDES');
  }

  const token = /^Bearer (\S+)$/i.exec(req.headers.authorization ?? '')?.[1];
  if (!token || !verify(token)) {
    res.setHeader('www-authenticate', 'Bearer');
    return send(res, 401, 'CREDENCIAL_INVALIDA');
  }

  const chunks = [];
  let bytes = 0;
  const headers = {};
  for (const name of ['content-type', 'idempotency-key']) {
    if (req.headers[name]) headers[name] = req.headers[name];
  }
  try {
    for await (const chunk of req.iterator({ destroyOnReturn: false })) {
      bytes += chunk.length;
      if (bytes > 16_384) {
        req.resume();
        return send(res, 413, 'CUERPO_DEMASIADO_GRANDE');
      }
      chunks.push(chunk);
    }
  } catch {
    return send(res, 400, 'SOLICITUD_INVALIDA');
  }

  const signal = AbortSignal.timeout(5000);
  try {
    const upstream = await fetch(new URL('/inspecciones', target), {
      method: 'POST',
      headers,
      body: Buffer.concat(chunks),
      redirect: 'error',
      signal,
    });
    const body = Buffer.from(await upstream.arrayBuffer());
    for (const name of ['content-type', 'x-request-id']) {
      const value = upstream.headers.get(name);
      if (value) res.setHeader(name, value);
    }
    return res.writeHead(upstream.status).end(body);
  } catch {
    return signal.aborted
      ? send(res, 504, 'INSPECCIONES_TIEMPO_AGOTADO')
      : send(res, 503, 'INSPECCIONES_NO_DISPONIBLE');
  }
}).listen(Number(process.env.PORT ?? 8080), '0.0.0.0');
