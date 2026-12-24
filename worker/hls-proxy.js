/**
 * Nazara TV HLS proxy (Cloudflare Worker)
 *
 * Lets the https site play streams that are only served over plain http.
 * Usage from the app: PROXY + "?url=" + encodeURIComponent(streamUrl)
 *
 * Safety: only the origins in ALLOWED_ORIGINS can use it, private/local
 * addresses are blocked, and only GET/HEAD are accepted.
 * Free plan limit: 100,000 requests per day (every HLS segment is a request).
 */
const ALLOWED_ORIGINS = [
  "https://nazara-tv.netlify.app",
  "http://localhost",
  "https://localhost",
  "capacitor://localhost"
];

const PRIVATE = /^(localhost|.*\.local|.*\.internal)$/i;
function isPrivateIp(host) {
  const m = host.match(/^(\d+)\.(\d+)\.(\d+)\.(\d+)$/);
  if (!m) return host.includes(":") || PRIVATE.test(host); // block IPv6 literals and local names
  const a = +m[1], b = +m[2];
  return a === 10 || a === 127 || a === 0 || (a === 169 && b === 254) ||
         (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168) || a >= 224;
}

function cors(origin) {
  return {
    "Access-Control-Allow-Origin": origin,
    "Access-Control-Allow-Methods": "GET, HEAD, OPTIONS",
    "Access-Control-Allow-Headers": "Range, Content-Type",
    "Access-Control-Expose-Headers": "Content-Length, Content-Range, Content-Type",
    "Vary": "Origin"
  };
}

function originAllowed(origin) {
  if (!origin) return false;
  return ALLOWED_ORIGINS.some(o => origin === o || origin.startsWith(o + ":"));
}

export default {
  async fetch(request) {
    const origin = request.headers.get("Origin") || "";
    if (!originAllowed(origin)) return new Response("Forbidden", { status: 403 });
    const headers = cors(origin);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers });
    if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method not allowed", { status: 405, headers });

    const self = new URL(request.url);
    const target = self.searchParams.get("url");
    if (!target) return new Response("Missing url", { status: 400, headers });

    let u;
    try { u = new URL(target); } catch { return new Response("Bad url", { status: 400, headers }); }
    if (!/^https?:$/.test(u.protocol) || isPrivateIp(u.hostname)) return new Response("Blocked", { status: 403, headers });

    let upstream;
    try {
      upstream = await fetch(u.toString(), {
        method: request.method,
        headers: request.headers.get("Range") ? { Range: request.headers.get("Range") } : {},
        signal: AbortSignal.timeout(12000),
        redirect: "follow"
      });
    } catch {
      return new Response("Upstream failed", { status: 502, headers });
    }

    const type = upstream.headers.get("Content-Type") || "";
    const isPlaylist = /mpegurl/i.test(type) || /\.m3u8?(\?|$)/i.test(u.pathname + u.search);
    if (!isPlaylist) {
      const h = new Headers(headers);
      if (type) h.set("Content-Type", type);
      const len = upstream.headers.get("Content-Length"); if (len) h.set("Content-Length", len);
      const rng = upstream.headers.get("Content-Range"); if (rng) h.set("Content-Range", rng);
      return new Response(upstream.body, { status: upstream.status, headers: h });
    }

    // Playlist: send every segment, key and sub-playlist back through this proxy.
    const text = await upstream.text();
    const wrap = (ref) => {
      try { return self.origin + "/?url=" + encodeURIComponent(new URL(ref, u).toString()); } catch { return ref; }
    };
    const out = text.split(/\r?\n/).map(line => {
      if (!line.trim()) return line;
      if (line.startsWith("#")) return line.replace(/URI="([^"]+)"/g, (_, ref) => 'URI="' + wrap(ref) + '"');
      return wrap(line.trim());
    }).join("\n");
    const h = new Headers(headers);
    h.set("Content-Type", "application/vnd.apple.mpegurl");
    h.set("Cache-Control", "no-store");
    return new Response(out, { status: 200, headers: h });
  }
};
