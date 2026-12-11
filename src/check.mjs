// Automated check of the DVŽ site in headless Chrome over CDP (the Chrome CLI screenshot hangs on this box).
// Serves the site under a GitHub-Pages-like subpath (/pogled-v-odlomek/) from localhost only, then for
// phone 390x844 and PC 1440x900, light and dark, walks all passages by clicking the real controls.
// usage: node src/check.mjs            -> shots/check/*.jpg + CHECK_REPORT.md
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const SITE = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const SHOTS = path.join(SITE, "shots", "check");
fs.mkdirSync(SHOTS, { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms));
// undici (fetch) sometimes throws an internal assertion when a polled socket closes during startup: ignore that one
process.on("uncaughtException", e => { if (e && e.code === "ERR_ASSERTION" && String(e.stack).includes("undici")) return; console.error(e); process.exit(1); });

// ---- static server at a subpath (localhost only) ----
const root = fs.mkdtempSync("/tmp/dvzserve-");
fs.symlinkSync(SITE, path.join(root, "pogled-v-odlomek"));
const HPORT = 8700 + Math.floor(Math.random() * 200);
const server = spawn("python3", ["-m", "http.server", String(HPORT), "--bind", "127.0.0.1", "--directory", root], { stdio: "ignore" });
const BASE = `http://127.0.0.1:${HPORT}/pogled-v-odlomek/`;

// ---- chrome ----
const CPORT = 9300 + Math.floor(Math.random() * 400);
const prof = fs.mkdtempSync("/tmp/dvzcdp-");
const chrome = spawn("google-chrome", ["--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--mute-audio",
  `--remote-debugging-port=${CPORT}`, `--user-data-dir=${prof}`, "about:blank"], { stdio: "ignore" });
const killer = setTimeout(() => { console.log("GLOBAL TIMEOUT"); cleanup(3); }, 12 * 60 * 1000);
function cleanup(code) { try { chrome.kill("SIGKILL"); } catch {} try { server.kill(); } catch {} try { fs.rmSync(prof, { recursive: true, force: true }); fs.rmSync(root, { recursive: true, force: true }); } catch {} clearTimeout(killer); process.exit(code); }
let ver;
for (let i = 0; i < 80; i++) { try { ver = await (await fetch(`http://127.0.0.1:${CPORT}/json/version`)).json(); break; } catch {} await sleep(200); }
for (let i = 0; i < 40; i++) { try { const r = await fetch(BASE); if (r.ok) break; } catch {} await sleep(200); }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => (ws.onopen = r));
let mid = 0; const pending = new Map(); const listeners = [];
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } else if (d.method) listeners.forEach(f => f(d)); };
const send = (method, params = {}, sessionId) => new Promise(r => { const i = ++mid; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const results = []; // {vp, theme, id, checks:{name:bool}, notes:[]}
const globalChecks = [];
function gcheck(name, ok, note = "") { globalChecks.push({ name, ok: !!ok, note }); console.log((ok ? "PASS " : "FAIL ") + name + (note ? " — " + note : "")); }

async function newPage(vp) {
  const { result: { browserContextId } } = await send("Target.createBrowserContext");
  const { result: { targetId } } = await send("Target.createTarget", { url: "about:blank", browserContextId });
  const { result: { sessionId } } = await send("Target.attachToTarget", { targetId, flatten: true });
  const s = (m, p) => send(m, p, sessionId);
  const errors = [], bad = [];
  listeners.push(d => {
    if (d.sessionId !== sessionId) return;
    if (d.method === "Runtime.exceptionThrown") errors.push("exception: " + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text));
    if (d.method === "Runtime.consoleAPICalled" && (d.params.type === "error" || d.params.type === "assert")) errors.push("console.error: " + d.params.args.map(a => a.value ?? a.description).join(" "));
    if (d.method === "Log.entryAdded" && d.params.entry.level === "error") errors.push("log: " + d.params.entry.text + " " + (d.params.entry.url || ""));
    if (d.method === "Network.responseReceived" && d.params.response.status >= 400) bad.push(d.params.response.status + " " + d.params.response.url);
    if (d.method === "Network.loadingFailed" && !d.params.canceled) bad.push("failed " + d.params.errorText);
  });
  await s("Runtime.enable"); await s("Log.enable"); await s("Network.enable"); await s("Page.enable");
  const mob = vp.mobile;
  await s("Emulation.setDeviceMetricsOverride", { width: vp.w, height: vp.h, deviceScaleFactor: 1, mobile: mob });
  if (mob) await s("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  const ev = async js => { const r = await s("Runtime.evaluate", { expression: js, returnByValue: true, awaitPromise: true }); if (r.result?.exceptionDetails) throw new Error("eval: " + JSON.stringify(r.result.exceptionDetails).slice(0, 300)); return r.result?.result?.value; };
  const scheme = v => s("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: v }] });
  const nav = async url => { await s("Page.navigate", { url: "about:blank" }); await sleep(150); await s("Page.navigate", { url }); await waitFor("document.readyState==='complete' && window.POGLED && POGLED.current", 8000); await sleep(400); };
  const waitFor = async (js, ms = 6000) => { const t = Date.now(); while (Date.now() - t < ms) { try { if (await ev(js)) return true; } catch {} await sleep(100); } return false; };
  const click = async sel => {
    const p = await ev(`(()=>{const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return null; if(e.closest("#list,#chips")) e.scrollIntoView({block:"nearest",inline:"center"}); const b=e.getBoundingClientRect(); if(!b.width) return null; return [b.left+b.width/2,b.top+b.height/2];})()`);
    if (!p) return false;
    if (mob) { await s("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: p[0], y: p[1] }] }); await s("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); }
    else for (const type of ["mouseMoved", "mousePressed", "mouseReleased"]) await s("Input.dispatchMouseEvent", { type, x: p[0], y: p[1], button: "left", clickCount: 1 });
    await sleep(250); return true;
  };
  const shot = async file => { const r = await s("Page.captureScreenshot", { format: "jpeg", quality: 72 }); fs.writeFileSync(path.join(SHOTS, file), Buffer.from(r.result.data, "base64")); };
  const close = async () => { await send("Target.closeTarget", { targetId }); await send("Target.disposeBrowserContext", { browserContextId }); };
  return { s, ev, scheme, nav, waitFor, click, shot, close, errors, bad };
}

// geometry probe, computed independently of the app's layout engine
const PROBE = `(()=>{
  const sc=document.getElementById('scene'), id=POGLED.IMAGE_ID, M=(POGLED.MANIFEST||{})[id];
  const R=e=>{ if(!e) return null; const cs=getComputedStyle(e); if(e.hidden||cs.display==='none'||cs.visibility==='hidden'||+cs.opacity<0.05) return null; const b=e.getBoundingClientRect(); if(!b.width||!b.height) return null; return {l:b.left,t:b.top,r:b.right,b:b.bottom}; };
  const b=sc.getBoundingClientRect(), cs=getComputedStyle(sc), iw=sc.naturalWidth, ih=sc.naturalHeight;
  let f;
  if (cs.objectFit==='cover') { const s=Math.max(b.width/iw,b.height/ih), dw=iw*s, dh=ih*s; const op=cs.objectPosition.split(' ').map(v=>parseFloat(v)/100);
    f={ox:b.left+(b.width-dw)*op[0], oy:b.top+(b.height-dh)*op[1], dw, dh}; }
  else f={ox:b.left, oy:b.top, dw:b.width, dh:b.height};
  const box=z=>z&&({l:f.ox+z.x/100*f.dw, t:f.oy+z.y/100*f.dh, r:f.ox+(z.x+z.w)/100*f.dw, b:f.oy+(z.y+z.h)/100*f.dh});
  const vw=innerWidth, vh=innerHeight;
  const P=POGLED.current, txt=document.getElementById('passageText');
  return { id, vw, vh, imgOk: sc.complete && iw>0 && (sc.currentSrc||'').indexOf(P.img)>=0, src: sc.currentSrc,
    title: (txt.querySelector('h2')||{}).textContent||'', textLen: txt.textContent.length, ref: document.getElementById('refLabel').textContent,
    face: box(M&&M.faces), subject: box(M&&M.subject),
    panel: R(document.getElementById('passage')), timer: R(document.getElementById('timer')), nav: R(document.getElementById('nav')),
    icons: document.body.classList.contains('show-icons')||matchMedia('(max-width: 700px)').matches ? R(document.getElementById('icons')) : null,
    tour: R(document.getElementById('tour')), time: document.getElementById('timeDisplay').textContent,
    chipActive: (document.querySelector('#chips [aria-current="true"]')||{}).textContent||'', theme: document.documentElement.dataset.theme,
    hScroll: document.documentElement.scrollWidth > vw + 1 };
})()`;
const area = r => r ? Math.max(0, r.r - r.l) * Math.max(0, r.b - r.t) : 0;
const inter = (a, b) => (a && b) ? area({ l: Math.max(a.l, b.l), t: Math.max(a.t, b.t), r: Math.min(a.r, b.r), b: Math.min(a.b, b.b) }) : 0;
const clipV = (r, g) => ({ l: Math.max(0, r.l), t: Math.max(0, r.t), r: Math.min(g.vw, r.r), b: Math.min(g.vh, r.b) });

const VPS = [{ name: "phone", w: 390, h: 844, mobile: true }, { name: "pc", w: 1440, h: 900, mobile: false }];
const THEMES = ["light", "dark"];
const DATA = JSON.parse(fs.readFileSync(path.join(SITE, "data.js"), "utf8").replace(/^[\s\S]*?window\.DVZ = /, "").replace(/;\s*$/, ""));
const ORDER = DATA.sessions.flatMap((s, si) => s.passages.map((id, pi) => ({ id, si, pi })));

// ---- static checks ----
{
  const html = fs.readFileSync(path.join(SITE, "index.html"), "utf8");
  const abs = [...html.matchAll(/(?:src|href)=["'](\/[^"'/][^"']*)["']|url\((['"]?)\/[^/)]/g)].map(m => m[0]);
  gcheck("no root-absolute paths in index.html (Pages subpath safe)", abs.length === 0, abs.join(", "));
  const ext = [...html.matchAll(/(?:src|href)=["'](https?:\/\/[^"']+)["']/g)].map(m => m[1]);
  gcheck("no external resources (works offline, no tracking)", ext.length === 0, ext.join(", "));
  const missing = Object.values(DATA.passages).filter(p => p.img && !fs.existsSync(path.join(SITE, p.img))).map(p => p.img);
  gcheck("all image files referenced by data.js exist", missing.length === 0, missing.join(", "));
  gcheck("19 passages in data.js", ORDER.length === 19, String(ORDER.length));
  gcheck(".nojekyll present (Pages serves files as-is)", fs.existsSync(path.join(SITE, ".nojekyll")));
}

for (const vp of VPS) {
  // ---- theme memory + onboarding tour (once per viewport) ----
  {
    const pg = await newPage(vp);
    await pg.scheme("dark"); await pg.nav(BASE);
    const t1 = await pg.ev("document.documentElement.dataset.theme");
    gcheck(`${vp.name}: first visit follows the device (OS dark -> dark)`, t1 === "dark", t1);
    const tourShown = await pg.waitFor("(()=>{const t=document.getElementById('tour');return t&&!t.hidden})()", 3000);
    gcheck(`${vp.name}: onboarding tour opens on the first visit`, tourShown);
    if (tourShown) {
      let steps = 0;
      for (let i = 0; i < 12; i++) { const vis = await pg.ev("(()=>{const t=document.getElementById('tour');return t&&!t.hidden})()"); if (!vis) break; await pg.shot(`tour_${vp.name}_${i + 1}.jpg`); await pg.click("#tourNext"); await sleep(350); steps++; }
      gcheck(`${vp.name}: tour steps through to the end with Naprej`, steps >= 4 && !(await pg.ev("(()=>{const t=document.getElementById('tour');return t&&!t.hidden})()")), steps + " steps");
    }
    if (!vp.mobile) { await pg.s("Input.dispatchMouseEvent", { type: "mouseMoved", x: 30, y: vp.h - 30 }); await sleep(300); }
    await pg.click("#toggleTheme");
    const t2 = await pg.ev("document.documentElement.dataset.theme");
    await pg.scheme("dark"); await pg.nav(BASE); await sleep(300);
    const t3 = await pg.ev("document.documentElement.dataset.theme");
    const tourAgain = await pg.ev("(()=>{const t=document.getElementById('tour');return !!(t&&!t.hidden)})()");
    gcheck(`${vp.name}: theme choice survives a reload (OS dark, chose light)`, t2 === "light" && t3 === "light", `after toggle ${t2}, after reload ${t3}`);
    gcheck(`${vp.name}: tour does not reopen after it was seen`, !tourAgain);
    if (!vp.mobile) { await pg.s("Input.dispatchMouseEvent", { type: "mouseMoved", x: 30, y: vp.h - 30 }); await sleep(300); }
    await pg.click("#openMethod"); await sleep(300);
    const mOpen = await pg.ev("!document.getElementById('method').hidden");
    await pg.shot(`method_${vp.name}.jpg`);
    await pg.click("#closeMethod"); await sleep(200);
    gcheck(`${vp.name}: "Potek molitve" panel opens and closes`, mOpen && await pg.ev("document.getElementById('method').hidden"));
    gcheck(`${vp.name}: newest gradivo opens by default`, (await pg.ev("POGLED.IMAGE_ID")) === DATA.sessions.at(-1).passages[0]);
    gcheck(`${vp.name}: no console errors / bad requests (theme+tour run)`, pg.errors.length + pg.bad.length === 0, [...pg.errors, ...pg.bad].join(" | "));
    await pg.close();
  }
  for (const theme of THEMES) {
    const pg = await newPage(vp);
    await pg.scheme(theme === "dark" ? "light" : "dark");          // saved choice must beat the device
    await pg.nav(BASE + "#" + ORDER[0].id);
    await pg.ev(`localStorage.setItem('pogled.theme','${theme}'); localStorage.setItem('pogled.tourSeen','1'); true`);
    await pg.nav(BASE + "#" + ORDER[0].id);
    // open the timer and start it
    if (!vp.mobile) { await pg.s("Input.dispatchMouseEvent", { type: "mouseMoved", x: 30, y: vp.h - 30 }); await sleep(250); }
    else { await pg.click("#scene"); }
    await pg.click("#toggleTimer"); await sleep(300);
    await pg.click("#start"); await sleep(1300);
    const t0 = await pg.ev("document.getElementById('timeDisplay').textContent");
    for (let k = 0; k < ORDER.length; k++) {
      const o = ORDER[k];
      let how = "start";
      if (k > 0) {
        const prev = ORDER[k - 1];
        if (prev.si === o.si) { how = "chip"; await pg.click(`#chips .chip:nth-child(${o.pi + 1})`); }
        else { how = "next gradivo"; await pg.click("#nextS"); }
      }
      await pg.waitFor(`POGLED.IMAGE_ID===${JSON.stringify(o.id)} && document.getElementById('scene').complete`, 6000);
      await sleep(900);   // layout + fades
      const g = await pg.ev(PROBE);
      const c = {}, notes = [];
      c.switch = g.id === o.id; if (!c.switch) notes.push(`switch via ${how} landed on ${g.id}`);
      c.image = g.imgOk; if (!c.image) notes.push("image not loaded: " + g.src);
      c.text = g.textLen > 80 && g.title.length > 2 && g.ref.length > 2;
      c.theme = g.theme === theme;
      c.noHScroll = !g.hScroll;
      const fv = g.face ? area(clipV(g.face, g)) / area(g.face) : 1;
      c.faceVisible = fv >= 0.9; if (!c.faceVisible) notes.push(`face box only ${(fv * 100).toFixed(0)}% on screen`);
      const cov = (n, r) => { const a = inter(g.face, r); if (a > 2) notes.push(`${n} covers ${(100 * a / area(g.face)).toFixed(0)}% of the face box`); return a <= 2; };
      c.panelClear = cov("panel", g.panel); c.timerClear = cov("timer", g.timer); c.navClear = cov("nav", g.nav);
      c.iconsClear = cov("icons", g.icons);
      c.panelTimerApart = inter(g.panel, g.timer) <= 2; if (!c.panelTimerApart) notes.push("panel and timer overlap");
      c.timerControlsApart = inter(g.timer, g.icons) <= 2 && inter(g.timer, g.nav) <= 2 && inter(g.panel, g.nav) <= 2; if (!c.timerControlsApart) notes.push("timer or panel overlaps the icons / navigation");
      c.timerVisible = !!g.timer && g.timer.t >= 0 && g.timer.b <= g.vh + 1 && g.timer.l >= 0 && g.timer.r <= g.vw + 1;
      const subjCov = g.subject && g.panel ? inter(g.subject, g.panel) / area(clipV(g.subject, g)) : 0;
      if (subjCov > 0.05) notes.push(`(info) panel overlaps ${(subjCov * 100).toFixed(0)}% of the subject box`);
      c.noErrors = pg.errors.length === 0 && pg.bad.length === 0; if (!c.noErrors) notes.push([...pg.errors, ...pg.bad].join(" | "));
      pg.errors.length = 0; pg.bad.length = 0;
      const file = `${vp.name}_${theme}_${String(k + 1).padStart(2, "0")}_${o.id}.jpg`;
      await pg.shot(file);
      results.push({ vp: vp.name, theme, id: o.id, how, checks: c, notes, file, time: g.time });
      console.log(`${vp.name} ${theme} ${o.id}: ${Object.values(c).every(Boolean) ? "ok" : "FAIL " + Object.entries(c).filter(e => !e[1]).map(e => e[0]).join(",")} ${notes.join("; ")}`);
    }
    const t1 = await pg.ev("document.getElementById('timeDisplay').textContent");
    const toSec = t => { const [m, s] = t.split(":").map(Number); return m * 60 + s; };
    gcheck(`${vp.name} ${theme}: timer keeps running across all 19 switches`, toSec(t1) < toSec(t0) && toSec(t0) < 1800, `${t0} -> ${t1}`);
    // list dialog opens and jumps
    await pg.click("#openList"); await sleep(400);
    const listOpen = await pg.ev("!document.getElementById('list').hidden");
    if (theme === "light") await pg.shot(`${vp.name}_${theme}_list.jpg`);
    await pg.click('#list button[data-s="0"][data-p="0"]'); await sleep(600);
    gcheck(`${vp.name} ${theme}: list opens and jumps to a passage`, listOpen && (await pg.ev("POGLED.IMAGE_ID")) === ORDER[0].id);
    // reload keeps the theme
    await pg.nav(BASE);
    gcheck(`${vp.name} ${theme}: theme still ${theme} after reload`, (await pg.ev("document.documentElement.dataset.theme")) === theme);
    await pg.close();
  }
}

// ---- report ----
const names = ["switch", "image", "text", "theme", "noHScroll", "faceVisible", "panelClear", "timerClear", "navClear", "iconsClear", "panelTimerApart", "timerControlsApart", "timerVisible", "noErrors"];
const pf = results.filter(r => Object.values(r.checks).every(Boolean)).length;
const gp = globalChecks.filter(c => c.ok).length;
let md = `# CHECK_REPORT: Pogled v odlomek (DVŽ 2 site)\n\nGenerated ${new Date().toLocaleString("sl-SI", { timeZone: "Europe/Ljubljana" })} (Ljubljana time) by \`node src/check.mjs\`.\n`;
md += `Served from a GitHub-Pages-like subpath: \`${BASE.replace(/:\d+/, ":PORT")}\` (localhost only). Headless Chrome via CDP. Phone = 390×844 (touch, mobile), PC = 1440×900.\n\n`;
md += `## Summary\n- Passage views: **${pf} / ${results.length} pass** (19 passages × phone/PC × light/dark, ${names.length} checks each).\n- Site-wide checks: **${gp} / ${globalChecks.length} pass**.\n\n`;
md += `Checks per view: the passage switch landed on the right passage (via chip / next-gradivo button), image loaded, text rendered, theme applied, no horizontal scroll, face box ≥ 90 % on screen, the passage panel / timer / navigation / icons don't touch the face box (manifest \`faces\`), panel and timer don't overlap each other or the icons / navigation, timer fully on screen, no console errors or failed requests. "(info)" lines are not failures.\n\n`;
md += `## Site-wide checks\n| Result | Check | Note |\n|---|---|---|\n` + globalChecks.map(c => `| ${c.ok ? "PASS" : "**FAIL**"} | ${c.name} | ${c.note.replace(/\|/g, "/")} |`).join("\n") + "\n\n";
md += `## Per passage\n| View | Passage | Result | Notes | Screenshot |\n|---|---|---|---|---|\n`;
md += results.map(r => { const f = Object.entries(r.checks).filter(e => !e[1]).map(e => e[0]); return `| ${r.vp} ${r.theme} | ${r.id} | ${f.length ? "**FAIL** " + f.join(", ") : "PASS"} | ${r.notes.join("; ").replace(/\|/g, "/")} | shots/check/${r.file} |`; }).join("\n") + "\n";
fs.writeFileSync(path.join(SITE, "CHECK_REPORT.md"), md);
console.log(`\nVIEWS ${pf}/${results.length}  GLOBAL ${gp}/${globalChecks.length}`);
cleanup(0);
