// usage: node shot.mjs <out.png> <width> <height> <mobile 0|1> <osScheme light|dark> [opts as k=v ...]
// opts: theme=light|dark (saved choice; omit = first visit), size=14..26, autodark=1 (Chrome forced dark),
//       actions=click:#sel|move:x,y|wait:ms|eval:js separated by ';;'
import { spawn } from "node:child_process";
import fs from "node:fs";
const [out, w, h, mob, scheme, ...rest] = process.argv.slice(2);
const o = Object.fromEntries(rest.map(a => [a.slice(0, a.indexOf("=")), a.slice(a.indexOf("=") + 1)]));
const url = o.url || "file:///workspace/personal/poc_pogled_v3.html";
const port = 9400 + Math.floor(Math.random() * 500);
const prof = fs.mkdtempSync("/tmp/v3cdp-");
const chrome = spawn("google-chrome", ["--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
  `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, `--window-size=${w},${h}`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const killer = setTimeout(() => { console.log("TIMEOUT"); chrome.kill("SIGKILL"); process.exit(2); }, 45000);
let targets;
for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); if (targets.find(t => t.type === "page")) break; } catch {} await sleep(200); }
const page = targets.find(t => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => (ws.onopen = r));
let id = 0; const pending = new Map();
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async js => (await send("Runtime.evaluate", { expression: js, returnByValue: true, awaitPromise: true })).result?.result?.value;
await send("Emulation.setDeviceMetricsOverride", { width: +w, height: +h, deviceScaleFactor: 1, mobile: mob === "1" });
if (mob === "1") await send("Emulation.setTouchEmulationEnabled", { enabled: true });
await send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: scheme }] });
if (o.autodark === "1") await send("Emulation.setAutoDarkModeOverride", { enabled: true });
let pre = "try{localStorage.clear();";
if (o.theme) pre += `localStorage.setItem('pogled.theme','${o.theme}');`;
if (o.size) pre += `localStorage.setItem('pogled.passageSize','${o.size}');`;
pre += "}catch(e){}";
await send("Page.enable");
// seed storage once, on a first load, then reload clean
await send("Page.navigate", { url }); await sleep(1500);
await ev(pre); await send("Page.reload"); await sleep(2500);
for (const a of (o.actions || "").split(";;").filter(Boolean)) {
  const k = a.indexOf(":"), cmd = a.slice(0, k), arg = a.slice(k + 1);
  if (cmd === "wait") await sleep(+arg);
  else if (cmd === "eval") console.log("eval:", JSON.stringify(await ev(arg)));
  else if (cmd === "move") { const [x, y] = arg.split(",").map(Number); await send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); await sleep(300); }
  else if (cmd === "click") {
    const p = await ev(`(()=>{const e=document.querySelector(${JSON.stringify(arg)}); if(!e) return null; const b=e.getBoundingClientRect(); return [b.left+b.width/2,b.top+b.height/2];})()`);
    if (!p) { console.log("click: not found", arg); continue; }
    if (mob === "1") { await send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: p[0], y: p[1] }] }); await send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); }
    else { for (const type of ["mouseMoved", "mousePressed", "mouseReleased"]) await send("Input.dispatchMouseEvent", { type, x: p[0], y: p[1], button: "left", clickCount: 1 }); }
    await sleep(900);
  }
}
console.log(JSON.stringify(await ev(`(()=>{const q=s=>document.querySelector(s), r=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]};
 return {theme:document.documentElement.dataset.theme, cs:getComputedStyle(document.documentElement).colorScheme, meta:q('#metaColorScheme').content,
 osDark:matchMedia('(prefers-color-scheme: dark)').matches, saved:localStorage.getItem('pogled.theme'),
 panelBg:getComputedStyle(q('#passage')).backgroundColor, ref:getComputedStyle(q('#passage .ref')).fontSize, h2:getComputedStyle(q('#passage h2')).fontSize, p:getComputedStyle(q('#passage p')).fontSize,
 passage:r(q('#passage')), timer:r(q('#timer')), timerHidden:q('#timer').classList.contains('hidden'), op:getComputedStyle(q('#scene')).objectPosition}})()`)));
const shot = await send("Page.captureScreenshot", { format: "png" });
fs.writeFileSync(out, Buffer.from(shot.result.data, "base64"));
clearTimeout(killer); ws.close(); chrome.kill(); try { fs.rmSync(prof, { recursive: true, force: true }); } catch {} process.exit(0);
