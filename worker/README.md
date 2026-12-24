# HLS proxy (optional)

Some channels are only served over plain `http`, which browsers block on an https site.
This small Cloudflare Worker fetches them for the app. Nazara TV works without it; it only adds
those http-only streams as a last fallback.

## Set it up (about 5 minutes, free)

1. Create a free account at https://dash.cloudflare.com and open **Workers & Pages → Create → Worker**.
2. Name it `nazara-proxy`, choose **Deploy**, then **Edit code**.
3. Replace the code with the contents of `hls-proxy.js` and **Deploy**.
4. Copy the worker address, for example `https://nazara-proxy.yourname.workers.dev`.
5. In `site/index.html` find `var PROXY = "";` and put the address between the quotes, then upload the file to Netlify.

## Good to know

- Only `https://nazara-tv.netlify.app` (and local testing origins) may use it. Change `ALLOWED_ORIGINS` if your site address differs.
- Local and private addresses are blocked, and only GET/HEAD requests are accepted.
- The free plan allows 100,000 requests a day. Every video segment counts as one request, so heavy use can hit the limit.
