// node render_server.mjs PROJECT   Run this in your own terminal, outside the agent's sandbox. The agent writes edits/<demo>/req/<name>.json: {"stills":[0.5,2]} or {"video":"draft"|"final"}.
// Results go to edits/<demo>/out/, with out/<name>.log ending in DONE or ERROR. Pages get no internet access.
import { chromium } from 'playwright'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn, execFileSync } from 'node:child_process';
const ROOT = path.resolve(process.argv[2] || '.'), PORT = +(process.env.PORT || 4177), MAX = 3;
const T = { '.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png','.svg':'image/svg+xml','.css':'text/css','.mp4':'video/mp4','.wav':'audio/wav' };
http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (!f.startsWith(ROOT + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(PORT, '127.0.0.1');
fs.mkdirSync(path.join(ROOT, 'edits'), { recursive: true }); let running = 0; const seen = new Set(), BOOT = Date.now();
async function job(dir, name) {
  running++; const D = path.join(ROOT, 'edits', dir), out = path.join(D, 'out'); fs.mkdirSync(out, { recursive: true });
  const log = path.join(out, name + '.log'); fs.writeFileSync(log, ''); const say = s => fs.appendFileSync(log, s + '\n'); let br;
  try {
    const q = JSON.parse(fs.readFileSync(path.join(D, 'req', name + '.json'))), c = JSON.parse(fs.readFileSync(path.join(D, 'spec.json')));
    const W = c.width || 1920, H = c.height || 1080, fps = 25, scale = q.video === 'draft' ? 0.5 : 1;
    br = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
    const ctx = await br.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: scale }); const pg = await ctx.newPage(); let errs = 0;
    await ctx.route('**', r => r.request().url().startsWith(`http://127.0.0.1:${PORT}/`) || /^(data|blob):/.test(r.request().url()) ? r.continue() : r.abort());
    pg.on('console', m => m.type() === 'error' && errs++ < 12 && say('[page] ' + m.text())); pg.on('pageerror', e => errs++ < 12 && say('[page error] ' + e.message));
    await pg.goto(`http://127.0.0.1:${PORT}/edits/${dir}/index.html`); await pg.waitForFunction(() => window.MG && MG.seek, null, { timeout: 20000 });
    await pg.evaluate(async () => { if (MG.ready) await MG.ready; await document.fonts.ready; });
    const at = async t => { await pg.evaluate(async t => { await MG.seek(t); await new Promise(r => requestAnimationFrame(r)); }, t); };
    if (q.stills) { const fs2 = []; for (const t of q.stills.slice(0, 24)) { await at(t); const f = path.join(out, `still_${t.toFixed(2)}.jpg`); await pg.screenshot({ path: f, type: 'jpeg', quality: 88 }); fs2.push(f); say('wrote ' + path.basename(f)); }
      const tw = W > H ? 640 : 300, cols = Math.min(W > H ? 3 : 6, fs2.length), rows = Math.ceil(fs2.length / cols); const a = []; fs2.forEach(f => a.push('-i', f));
      if (fs2.length > 1) { execFileSync('ffmpeg', ['-v', 'error', '-y', ...a, '-filter_complex', fs2.map((_, i) => `[${i}]scale=${tw}:-2,setsar=1[s${i}]`).join(';') + ';' + fs2.map((_, i) => `[s${i}]`).join('') + `concat=n=${fs2.length}:v=1,tile=${cols}x${rows}`, '-frames:v', '1', path.join(out, name + '_sheet.jpg')]); say('wrote ' + name + '_sheet.jpg'); } }
    if (q.video) { const N = Math.round(c.duration * fps), vf = path.join(out, q.video + '_silent.mp4'); const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', q.video === 'draft' ? '23' : '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2:out_color_matrix=bt709:out_range=tv', '-movflags', '+faststart', vf], { stdio: ['pipe', 'ignore', 'inherit'] }); const done = new Promise(r => ff.on('close', r));
      for (let i = 0; i < N; i++) { await at(i / fps); const b = await pg.screenshot({ type: 'jpeg', quality: 96 }); if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 50 === 0) say(`frame ${i}/${N}`); }
      ff.stdin.end(); const code = await done; if (code) throw new Error('ffmpeg ' + code);
      say(execFileSync('python3', [path.join(import.meta.dirname, 'mix.py'), D, vf, path.join(out, q.video + '.mp4'), ROOT]).toString()); }
    say('DONE');
  } catch (e) { say('ERROR ' + e.message); } finally { if (br) await br.close(); running--; }
}
setInterval(() => { const R = path.join(ROOT, 'edits'); for (const d of fs.readdirSync(R)) { const q = path.join(R, d, 'req'); if (!fs.existsSync(q)) continue; for (const f of fs.readdirSync(q)) { if (!f.endsWith('.json')) continue; const p = path.join(q, f), k = p + fs.statSync(p).mtimeMs; if (seen.has(k) || running >= MAX || Date.now() - fs.statSync(p).mtimeMs < 400) continue; seen.add(k); if (fs.existsSync(path.join(R, d, "out", f.slice(0, -5) + ".log")) && fs.statSync(p).mtimeMs < BOOT) continue; job(d, f.slice(0, -5)); } } }, 500);
console.log('render server on', PORT);
