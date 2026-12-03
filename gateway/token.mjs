import { createHmac, timingSafeEqual } from 'node:crypto';
import { pathToFileURL } from 'node:url';

const key = process.env.RTV_JWT_KEY;
if (!key || Buffer.byteLength(key) < 32) throw new Error('RTV_JWT_KEY requiere al menos 32 bytes');

const issuer = 'rtv-demo';
const audience = 'rtv-gateway';
const encode = value => Buffer.from(JSON.stringify(value)).toString('base64url');
const sign = value => createHmac('sha256', key).update(value).digest();

export function verify(token) {
  try {
    const parts = token.split('.');
    if (parts.length !== 3 || parts.some(part => !/^[\w-]+$/.test(part))) return false;
    const [header, payload, signature] = parts;
    const expected = sign(header + '.' + payload);
    const received = Buffer.from(signature, 'base64url');
    if (received.length !== expected.length || !timingSafeEqual(received, expected)) return false;
    const decode = part => JSON.parse(Buffer.from(part, 'base64url').toString('utf8'));
    const claims = decode(payload);
    return decode(header).alg === 'HS256' && claims.iss === issuer && claims.aud === audience
      && typeof claims.sub === 'string' && claims.sub.length > 0
      && Number.isSafeInteger(claims.exp) && claims.exp > Math.floor(Date.now() / 1000);
  } catch {
    return false;
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const exp = Math.floor(Date.now() / 1000) + 300;
  const value = encode({ alg: 'HS256', typ: 'JWT' }) + '.'
    + encode({ iss: issuer, aud: audience, sub: 'operador-demo', exp });
  console.log(value + '.' + sign(value).toString('base64url'));
}
