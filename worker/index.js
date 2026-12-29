const REPO = 'https://github.com/giddyargusfish/epg-guide/releases/latest/download/';
const FILES = new Set(['guide.xml.gz', 'guide.xml']);
export default {
  async fetch(req) {
    const path = new URL(req.url).pathname.replace(/^\/+/, '');
    if (path === '') {
      return new Response('EPG guide from iptv-org/epg, refreshed daily.\n/guide.xml.gz\n/guide.xml\n', { headers: { 'content-type': 'text/plain' } });
    }
    if (!FILES.has(path)) return new Response('Not found', { status: 404 });
    const up = await fetch(REPO + path, { headers: { 'user-agent': 'epg-guide-worker' } });
    if (!up.ok) return new Response('Guide not ready yet (upstream ' + up.status + ')', { status: 503 });
    const h = new Headers({
      'content-type': path.endsWith('.gz') ? 'application/gzip' : 'application/xml; charset=utf-8',
      'cache-control': 'public, max-age=3600',
    });
    for (const k of ['content-length', 'last-modified', 'etag']) if (up.headers.get(k)) h.set(k, up.headers.get(k));
    return new Response(up.body, { status: 200, headers: h, encodeBody: 'manual' });
  },
};
