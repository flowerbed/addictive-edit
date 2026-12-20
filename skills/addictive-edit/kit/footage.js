// Frame-accurate presenter layers. kind: 'plate' (full shot), 'cut' (presenter + mic, transparent background).
// await footage.frame(kind, sourceSeconds) -> ImageBitmap 1920x1080.  Same source second on both kinds = perfectly aligned.
window.footage = (() => {
  const cache = new Map(), FPS = 25;
  async function frame(kind, s) {
    const n = Math.max(0, Math.min((window.TAKE_FRAMES || 1e9) - 1, Math.round(s * FPS)));
    const k = kind + n; if (cache.has(k)) return cache.get(k);
    const url = `/footage/${kind}/${kind === 'cut' ? 'c' : 'p'}${String(n).padStart(5, '0')}.${kind === 'cut' ? 'webp' : 'jpg'}`;
    const r = await fetch(url); if (!r.ok) throw new Error('missing ' + url);
    const b = await createImageBitmap(await r.blob()); cache.set(k, b);
    if (cache.size > 14) { const f = cache.keys().next().value; cache.get(f).close(); cache.delete(f); }
    return b;
  }
  return { frame, FPS };
})();
