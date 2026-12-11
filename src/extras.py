# !!! WARNING (11 Dec 2026, interface batch): do NOT run this build on the current site.
# index.html in this folder was edited directly (panel resize, note-only footer, chapters/list bands,
# selector "DVŽ 2 - 5", draggable timer under the panel, help button, idle fade, mobile centre-lock/pan/
# tap-to-fullscreen, secondary Prošnja, pillar hint, finger-only touch rules). A rebuild regenerates
# index.html from template_v3.html and would UNDO all of those changes. Update index.html by hand instead.
# Patches applied by build.py after the v3 template + DVŽ navigation (exec'd with build.py's globals: s, rep).
# 1) phone "fit faces" framing  2) timer never on faces  3) grace + method panel  4) onboarding tour
# 5) colloquy line when the timer ends  6) accessibility  7) favicon, sceneBg

# ---------- 1. phone framing: when the faces are wider than the phone crop, zoom out so all faces fit ----------
rep('''  function frame(px, py) {
    var iw = scene.naturalWidth || 1280, ih = scene.naturalHeight || 720;''', '''  var fitBox = null;   /* phone "fit faces" mode: the image is drawn smaller than the screen (set in layout) */
  function frame(px, py) {
    if (fitBox) return fitBox;
    var iw = scene.naturalWidth || 1280, ih = scene.naturalHeight || 720;''')
rep('''    var px = 0.5, py = 0.5;
    if (M && phone) {''', '''    var px = 0.5, py = 0.5;
    fitBox = null; scene.classList.remove('fit');
    scene.style.left = scene.style.top = scene.style.width = scene.style.height = '';
    if (M && phone && M.faces) {
      /* all faces must stay on screen: if the faces box is wider than the cover crop, draw the picture smaller
         (full faces box + a little air), centred on the faces, over a soft blurred copy of itself */
      var iw0 = scene.naturalWidth || 1280, ih0 = scene.naturalHeight || 720, vw0 = window.innerWidth, vh0 = window.innerHeight;
      var cover = Math.max(vw0 / iw0, vh0 / ih0), need = (M.faces.w + 8) / 100;
      if (need * iw0 * cover > vw0) {
        var sc = Math.max(vw0 / iw0, vw0 / (need * iw0)), dw0 = iw0 * sc, dh0 = ih0 * sc;
        var fcx = (M.faces.x + M.faces.w / 2) / 100, ox0 = Math.min(0, Math.max(vw0 - dw0, vw0 / 2 - fcx * dw0));
        var navTop = POGLED.bottomReserve ? vh0 - POGLED.bottomReserve() : vh0 - 60;
        var oy0 = Math.max(58, Math.min(vh0 * 0.16, navTop - dh0 - 150));
        var tmr = document.getElementById('timer');   /* open timer: leave room for it above the faces */
        if (tmr && !tmr.classList.contains('hidden') && !tmr.classList.contains('joined')) oy0 = Math.max(oy0, 58 + tmr.offsetHeight + 20 - M.faces.y / 100 * dh0);
        fitBox = { vw: vw0, vh: vh0, dw: dw0, dh: dh0, ox: ox0, oy: oy0 };
        scene.classList.add('fit');
        scene.style.left = ox0 + 'px'; scene.style.top = oy0 + 'px'; scene.style.width = dw0 + 'px'; scene.style.height = dh0 + 'px';
      }
    }
    if (M && phone && !fitBox) {''')

# ---------- 2. timer: more candidate spots, and never on a face (least-overlap fallback) ----------
rep('''        if (!tp && placed) tp = { l: f.vw - m - tw, t: Math.max(m, placed.t - m - th) };       /* last resort */''',
'''        if (placed) cands.push({ l: f.vw - m - tw, t: placed.b + m, r: f.vw - m, b: placed.b + m + th });   /* just below the passage */
        cands.push({ l: m, t: m, r: m + tw, b: m + th }, { l: f.vw - m - tw, t: f.vh * 0.5 - th / 2, r: f.vw - m, b: f.vh * 0.5 + th / 2 });
        var topIcons = phone ? 58 : 0;   /* phone: icons sit top right */
        cands = cands.map(function (c) { return c.t < topIcons ? { l: c.l, t: topIcons, r: c.r, b: topIcons + th } : c; });
        for (var j2 = 0; j2 < cands.length && !tp; j2++) if (ok(cands[j2])) tp = cands[j2];
        if (!tp) {   /* last resort: the on-screen spot that covers the least face, never the passage */
          var faceR = toView(f, M.faces || M.subject), best = null, bestA = 1e9;
          for (var y3 = topIcons + m; y3 + th <= f.vh - m; y3 += 12) for (var side = 0; side < 2; side++) {
            var x4 = side ? f.vw - m - tw : m, c3 = { l: x4, t: y3, r: x4 + tw, b: y3 + th };
            if (placed && hit(c3, placed)) continue; if (POGLED.navRect && hit(c3, POGLED.navRect())) continue;
            var ia = Math.max(0, Math.min(c3.r, faceR.r) - Math.max(c3.l, faceR.l)) * Math.max(0, Math.min(c3.b, faceR.b) - Math.max(c3.t, faceR.t));
            if (ia < bestA) { bestA = ia; best = c3; }
          }
          tp = best || { l: f.vw - m - tw, t: Math.max(m, (placed ? placed.t : f.vh) - m - th) };
        }''')

# ---------- CSS ----------
EXTRA_CSS = r'''
  /* ===== dvz_site extras: phone fit mode, grace, method panel, tour, a11y ===== */
  #sceneBg { position: fixed; inset: -40px; width: calc(100vw + 80px); height: calc(100dvh + 80px); object-fit: cover; filter: blur(22px) saturate(.9) brightness(.82); pointer-events: none; }
  #scene.fit { inset: auto; object-fit: fill; border-radius: 0; box-shadow: 0 10px 40px rgba(0,0,0,.35); }
  #passage .grace { margin: -.1em 0 .7em; font-size: .86em; line-height: 1.4; color: var(--ink); }
  #passage .grace b { font-weight: 500; font-variant: small-caps; letter-spacing: .05em; color: var(--ink-soft); margin-right: .3em; }
  #passage .grace span + span::before { content: " "; }
  #passage .place { margin: -.2em 0 .5em; font-size: .82em; color: var(--ink-soft); font-style: italic; }
  #passage .place b { font-weight: 500; font-style: normal; font-variant: small-caps; letter-spacing: .05em; }
  #passage .src { margin-top: 1em; font-size: .72em; color: var(--ink-soft); }
  #method { position: fixed; z-index: 46; left: 50%; top: 50%; transform: translate(-50%, -50%); width: min(560px, calc(100vw - 24px)); max-height: min(82dvh, 720px);
    overflow-y: auto; padding: 18px 22px 20px; font-size: 16px; line-height: 1.5; }
  #method[hidden] { display: none; }
  #method h2 { margin: 0 0 .2em; font-weight: 500; font-size: 1.3em; }
  #method .by { margin: 0 0 1em; font-size: .85em; color: var(--ink-soft); font-style: italic; }
  #method h3 { margin: 1em 0 .2em; font-size: 1em; font-weight: 600; font-variant: small-caps; letter-spacing: .05em; }
  #method p { margin: 0 0 .5em; }
  #method ul { margin: .2em 0 .6em 1.1em; padding: 0; }
  #method .row2 { display: flex; gap: 8px; flex-wrap: wrap; justify-content: flex-end; margin-top: 14px; }
  .pill { appearance: none; border: 1px solid var(--edge); background: var(--parchment-strong); color: var(--ink); font-family: var(--serif); font-size: 16px;
    min-height: 44px; padding: 0 16px; border-radius: 22px; cursor: pointer; }
  .pill.primary { background: rgba(201,150,70,.9); color: #2a1c0e; border-color: rgba(120,84,40,.5); }
  /* onboarding tour */
  #tourShade { position: fixed; inset: 0; z-index: 60; pointer-events: auto; }
  #tourShade[hidden], #tour[hidden] { display: none; }
  #tourRing { position: fixed; z-index: 61; border-radius: 14px; box-shadow: 0 0 0 3px rgba(240,190,100,.95), 0 0 0 9999px rgba(15,10,5,.55); transition: all .35s ease; pointer-events: none; }
  #tour { position: fixed; z-index: 62; width: min(340px, calc(100vw - 24px)); padding: 14px 16px 12px; font-size: 17px; line-height: 1.45; }
  #tour h3 { margin: 0 0 .3em; font-size: 1.1em; font-weight: 600; }
  #tour p { margin: 0 0 .6em; }
  #tour .tbar { display: flex; align-items: center; gap: 8px; justify-content: flex-end; }
  #tour .count { margin-right: auto; font-size: 14px; color: var(--ink-soft); }
  body.touring #icons { opacity: 1 !important; pointer-events: auto; }
  /* accessibility */
  button:focus-visible, [tabindex]:focus-visible { outline: 3px solid rgba(240,180,80,.95); outline-offset: 2px; }
  #icons:focus-within { opacity: 1; pointer-events: auto; }
  .sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
  @media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition-duration: .01ms !important; animation-duration: .01ms !important; } }
  @media (max-width: 700px), (pointer: coarse) and (max-width: 1024px) and (orientation: portrait) {
    #passage .grace { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; cursor: pointer; }
    #passage .grace.open { display: block; }
    #icons button { width: 40px; height: 40px; }
  }
'''
rep('</style>\n</head>', EXTRA_CSS + '</style>\n<link rel="icon" href="favicon.svg" type="image/svg+xml">\n</head>')

# ---------- HTML: blurred backdrop, method button, method panel, tour ----------
rep('<img id="scene" src="" alt="">', '<img id="sceneBg" src="" alt="" aria-hidden="true">\n<img id="scene" src="" alt="">')
rep('  <button id="toggleTheme"', '''  <button id="openMethod" type="button" aria-label="Potek molitve" title="Potek molitve" aria-haspopup="dialog">
    <svg viewBox="0 0 24 24"><path d="M4 5.5C6.5 4.5 9.5 4.5 12 6c2.5-1.5 5.5-1.5 8-.5V19c-2.5-1-5.5-1-8 .5-2.5-1.5-5.5-1.5-8-.5z"/><path d="M12 6v13.5"/></svg>
  </button>
  <button id="toggleTheme"''')
METHOD_HTML = '''
<!-- Potek molitve: p. Janez Poljanšek, DVŽ 2 - 3 (12. 11. 2026), verbatim -->
<div id="method" class="frost" hidden role="dialog" aria-modal="true" aria-labelledby="methodTitle" tabindex="-1">
  <h2 id="methodTitle">Kontemplacija v duhovnih vajah</h2>
  <p class="by">p. Janez Poljanšek, DVŽ 2 - 3 (12. 11. 2026)</p>
  <h3>(A) Priprava</h3>
  <p>Čas in kraj molitve, telesna drža pri molitvi, „udomačevanje“ odlomka SP, priprava (zapis in gojitev) glavne prošnje/želje v molitvi.</p>
  <h3>(B) Molitev (kontemplacija)</h3>
  <p><b>Vstop:</b> V zavedanju, s kom se bomo srečali in družili. Tu smo, ker nas je Jezus povabil, da bi bili z njim. Priporočimo se Svetemu Duhu za pravi namen (Dv 46). S pomočjo domišljije kratko poglejmo kraj dogodka.</p>
  <p><b>Glavna prošnja/želja:</b> Ta naj se ujema z odlomkom SP ter z željo po notranjem „čutenju in okušanju“. Kaj želim v tem času molitve?</p>
  <p><b>Središče molitve:</b> Gledam osebe, ki so v odlomku, poslušam, kaj govorijo, opazujem, kaj delajo (pri ponavljanju lahko vključim tudi notranji čut okusa, voha in dotika). Pomembno: Glejmo tudi sebe, kako smo navzoči v dogodku, kot udeleženci. Oba z Jezusom sva tam. Oba se zavedava navzočnosti drug drugega. Jezus se zaveda in veseli moje navzočnosti tudi takrat, ko se posveča drugim ljudem v prizoru. Bodimo svobodni, da spontano kaj storimo v odnosu z Jezusom (kakšno gesto, vprašanje). Zavedajmo se, kaj se dogaja v nas, ko molimo, kaj odmeva, kaj se prebuja …</p>
  <p><b>Pogovor:</b> Izrazim Bogu, kar me je nagovorilo, z zahvalo, prošnjo, češčenjem ... Končam z očenašem.</p>
  <h3>(C) Refleksija molitve</h3>
  <p>Refleksija je pomembna, ker nikoli ne izčrpamo izkustva medtem, ko se to še dogaja. Bistveno je vrniti se v izkustvo in ga izraziti. Če tega ne zmoremo ali ne storimo, se bo večina izkustva izgubila:</p>
  <ul>
    <li>Ali mi je bil čas, kraj molitve in telesna drža v pomoč? Je potrebno kaj spremeniti?</li>
    <li>Kaj se je zgodilo v mojem srcu? Katera Božja beseda je odmevala v meni, kakšne duhovne vzgibe je bilo zaznati? Želje, odpor, veselje, hvaležnost, skesanost, tolažba, potrtost, strah, dvom ...</li>
    <li>Morebitne skušnjave, raztresenosti …</li>
  </ul>
  <p>Refleksijo kratko zapišem v svoj duhovni dnevnik. Refleksija posameznih molitev je glavna tema pogovora s tistim, ki daje duhovne vaje (oz. z duhovnim spremljevalcem/ko).</p>
  <h3>Ponavljanje odlomka</h3>
  <p>Pri ponavljanju je pomembno, da se ustavim tam, kjer sem v prejšnji vaji čutil/a večje duhovno okušanje (tolažbo, potrtost ali kakšen drug duhovni vzgib, npr. veselje, hvaležnost, upanje, odpor, strah, dvom in podobno). Ker „duše ne nasiti in ne zadovolji obilnost znanja, temveč notranje čutenje in okušanje stvari“ (Dv 2), je ponavljanje najboljše sredstvo poglabljanja tega čutenja in okušanja.</p>
  <div class="row2"><button class="pill" id="replayTour" type="button">Kako deluje stran</button><button class="pill primary" id="closeMethod" type="button">Zapri</button></div>
</div>

<!-- onboarding tour (first visit only; replay from "Potek molitve") -->
<div id="tourShade" hidden></div>
<div id="tourRing" hidden></div>
<div id="tour" class="frost" hidden role="dialog" aria-modal="true" aria-labelledby="tourTitle" aria-describedby="tourText">
  <h3 id="tourTitle"></h3>
  <p id="tourText"></p>
  <div class="tbar"><span class="count" id="tourCount"></span><button class="pill" id="tourSkip" type="button">Preskoči</button><button class="pill primary" id="tourNext" type="button">Naprej</button></div>
</div>
'''
rep('<!-- Small muted icons', METHOD_HTML + '\n<!-- Small muted icons')

# ---------- 5. timer end: the colloquy line from DVŽ 2 - 3, always shown ----------
rep("    if (!shown) endMsg.textContent = 'Čas molitve je potekel. Ostani še trenutek v tišini.';",
    "    endMsg.textContent = 'Čas molitve je potekel. Pogovor: Izrazim Bogu, kar me je nagovorilo, z zahvalo, prošnjo, češčenjem ... Končam z očenašem.';")

# ---------- navigation patches: grace line, sceneBg, tabs a11y ----------
rep("""    document.getElementById('passageText').innerHTML = '<h2>' + esc(P.title) + '</h2>' + (P.note ? '<p class="note">' + esc(P.note) + '</p>' : '') + P.html;""",
"""    var gr = (P.grace && P.grace.length) ? '<p class="grace" title="Prošnja za milost (p. Janez, ' + esc(s.label) + ')"><b>Prošnja za milost:</b>' + P.grace.map(function (g) { return '<span>' + esc(g) + '</span>'; }).join('') + '</p>' : '';
    var pl = P.place ? '<p class="place"><b>Kraj:</b> ' + esc(P.place) + '</p>' : '';
    document.getElementById('passageText').innerHTML = '<h2>' + esc(P.title) + '</h2>' + pl + gr + (P.note ? '<p class="note">' + esc(P.note) + '</p>' : '') + P.html
      + '<p class="src">' + esc(s.label + ' · ' + s.date) + ' · SSP</p>';
    var gEl = document.querySelector('#passageText .grace'); if (gEl) gEl.addEventListener('click', function () { gEl.classList.toggle('open'); });""")
rep("""    if (P.img) { scene.style.visibility = ''; if (scene.getAttribute('src') !== P.img) scene.src = P.img; scene.alt = P.alt; }""",
"""    var bg = document.getElementById('sceneBg'); if (bg && P.img && bg.getAttribute('src') !== P.img) bg.src = P.img;
    if (P.img) { scene.style.visibility = ''; if (scene.getAttribute('src') !== P.img) scene.src = P.img; scene.alt = P.alt; }""")
rep("""      b.textContent = D.passages[pid].ref; b.setAttribute('aria-current', k === pi ? 'true' : 'false');""",
"""      b.textContent = D.passages[pid].ref; b.setAttribute('aria-current', k === pi ? 'true' : 'false'); b.setAttribute('aria-selected', k === pi ? 'true' : 'false');
      b.setAttribute('aria-label', (k + 1) + '. odlomek od ' + s.passages.length + ': ' + D.passages[pid].ref + ', ' + D.passages[pid].title);""")
rep("""    if (on) { var c = list.querySelector('[aria-current="true"]'); if (c) c.scrollIntoView({ block: 'center' }); }""",
"""    if (on) { var c = list.querySelector('[aria-current="true"]'); if (c) { c.scrollIntoView({ block: 'center' }); try { c.focus({ preventScroll: true }); } catch (e) {} } }
    else if (document.activeElement && list.contains(document.activeElement)) openList.focus();""")

# ---------- 3+4. method panel + onboarding tour script ----------
TOUR_JS = r'''
<script>
/* ===== method panel ("Potek molitve") + onboarding tour (dvz_site extras) ===== */
(function () {
  var method = document.getElementById('method'), openM = document.getElementById('openMethod'), lastFocus = null;
  function setMethod(on) {
    method.hidden = !on; openM.setAttribute('aria-expanded', on ? 'true' : 'false');
    if (on) { lastFocus = document.activeElement; method.scrollTop = 0; method.focus(); } else if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  openM.addEventListener('click', function (e) { e.stopPropagation(); setMethod(method.hidden); });
  document.getElementById('closeMethod').addEventListener('click', function () { setMethod(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !method.hidden) setMethod(false); });
  document.addEventListener('pointerdown', function (e) { if (!method.hidden && !method.contains(e.target) && !openM.contains(e.target)) setMethod(false); });

  var phone = window.matchMedia('(max-width: 700px), (pointer: coarse) and (max-width: 1024px) and (orientation: portrait)').matches;
  var STEPS = [
    { sel: null, t: 'Dobrodošli', x: 'Pogled v odlomek: ena slika in besedilo za vsak odlomek iz gradiva DVŽ. Kratek sprehod po gumbih, potem stran ne bo več spraševala.' },
    { sel: '#passage', t: 'Odlomek', x: 'Besedilo odlomka s prošnjo za milost. Ploščo lahko premaknete; tap na sklic (npr. Lk 1,46–56) jo zloži.' },
    { sel: '#passage .tools', t: 'Velikost črk', x: 'A− in A+ pomanjšata ali povečata besedilo. Stran si izbiro zapomni.' },
    { sel: '#chips', t: 'Odlomki tega gradiva', x: 'Med odlomki istega gradiva preklopite tukaj. Za ponavljanje se lahko vedno vrnete na prejšnji odlomek.' + (phone ? ' Sliko lahko tudi podrsate levo ali desno.' : ' Puščici ← → na tipkovnici delujeta tudi.') },
    { sel: '#nav .row', t: 'Gradiva', x: 'Puščici preklopita na starejše ali novejše gradivo, datum odpre seznam vseh odlomkov. Stran se vedno odpre na najnovejšem gradivu.' },
    { sel: '#toggleTimer', t: 'Čas molitve', x: 'Ura odpre merilnik časa molitve (privzeto 30 minut). Teče naprej, tudi ko zamenjate odlomek.' },
    { sel: '#openMethod', t: 'Potek molitve', x: 'Tu je potek kontemplacije iz gradiva p. Janeza: priprava, vstop, prošnja, središče, pogovor, refleksija in ponavljanje.' },
    { sel: '#toggleTheme', t: 'Svetlo ali temno', x: 'Preklop med svetlimi in temnimi ploščami. Stran si izbiro zapomni.' }
  ];
  var KEY = 'pogled.tourSeen', i = 0;
  var shade = document.getElementById('tourShade'), ring = document.getElementById('tourRing'), box = document.getElementById('tour');
  var tt = document.getElementById('tourTitle'), tx = document.getElementById('tourText'), tc = document.getElementById('tourCount');
  var next = document.getElementById('tourNext'), skip = document.getElementById('tourSkip');
  function place() {
    var st = STEPS[i], el = st.sel && document.querySelector(st.sel), vw = window.innerWidth, vh = window.innerHeight;
    var bw = box.offsetWidth, bh = box.offsetHeight, m = 12;
    if (!el || !el.getBoundingClientRect().width) {
      ring.style.left = (vw / 2) + 'px'; ring.style.top = (vh / 2) + 'px'; ring.style.width = ring.style.height = '0px';
      box.style.left = ((vw - bw) / 2) + 'px'; box.style.top = ((vh - bh) / 2) + 'px'; return;
    }
    var r = el.getBoundingClientRect(), pad = 6;
    var rt = Math.max(2, r.top - pad), rb = Math.min(vh - 2, r.bottom + pad);
    ring.style.left = (r.left - pad) + 'px'; ring.style.top = rt + 'px'; ring.style.width = (r.width + 2 * pad) + 'px'; ring.style.height = (rb - rt) + 'px';
    var x = Math.min(vw - bw - m, Math.max(m, r.left + r.width / 2 - bw / 2)), y;
    if (rb + m + bh <= vh - m) y = rb + m; else if (rt - m - bh >= m) y = rt - m - bh; else y = Math.max(m, (vh - bh) / 2);
    if (y < rb && y + bh > rt && r.height > vh * 0.3) {   /* tall target (passage panel): put the card beside or over its lower part */
      if (r.right + m + bw <= vw - m) x = r.right + m; else if (r.left - m - bw >= m) x = r.left - m - bw; else y = vh - bh - m - 110;
    }
    box.style.left = x + 'px'; box.style.top = y + 'px';
  }
  function show() {
    var st = STEPS[i];
    tt.textContent = st.t; tx.textContent = st.x; tc.textContent = (i + 1) + ' / ' + STEPS.length;
    next.textContent = i === STEPS.length - 1 ? 'Začnimo' : 'Naprej';
    skip.hidden = i === STEPS.length - 1;
    requestAnimationFrame(place);
  }
  function start() {
    i = 0; document.body.classList.add('touring', 'show-icons');
    var p = document.getElementById('passage'); if (p.classList.contains('hidden')) document.getElementById('togglePassage').click();
    shade.hidden = ring.hidden = box.hidden = false; show(); next.focus();
  }
  function end() {
    shade.hidden = ring.hidden = box.hidden = true; document.body.classList.remove('touring', 'show-icons');
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
  }
  next.addEventListener('click', function () { if (i < STEPS.length - 1) { i++; show(); } else end(); });
  skip.addEventListener('click', end);
  document.addEventListener('keydown', function (e) { if (!box.hidden && e.key === 'Escape') end(); }, true);
  window.addEventListener('resize', function () { if (!box.hidden) place(); });
  document.getElementById('replayTour').addEventListener('click', function () { setMethod(false); setTimeout(start, 150); });
  POGLED.startTour = start;
  /* the timer changes width when it starts (Pavza appears): re-place it so it never grows over a face or the icons */
  if (window.ResizeObserver) { var lastW = 0; new ResizeObserver(function () { var t = document.getElementById('timer'); if (t.offsetWidth !== lastW) { lastW = t.offsetWidth; if (POGLED.layout) POGLED.layout(); } }).observe(document.getElementById('timer')); }
  var seen = null; try { seen = localStorage.getItem(KEY); } catch (e) {}
  if (!seen) setTimeout(start, 900);
})();
</script>
'''
rep('</body>\n</html>', TOUR_JS + '</body>\n</html>')

# ---------- 1b. cover mode on phones: centre the subject, but slide so the whole faces box stays on screen ----------
rep('''      if (f0.dw > f0.vw + 1) px = Math.min(1, Math.max(0, (f0.dw * cx - f0.vw / 2) / (f0.dw - f0.vw)));''',
'''      if (f0.dw > f0.vw + 1) {
        var ox1 = f0.vw / 2 - f0.dw * cx;                                    /* subject centred */
        if (M.faces) {                                                       /* keep every face inside, 3 % air */
          var fl = f0.dw * (M.faces.x - 3) / 100, fr = f0.dw * (M.faces.x + M.faces.w + 3) / 100;
          ox1 = Math.min(ox1, -fl > 0 ? 0 : -fl); ox1 = Math.max(ox1, f0.vw - fr);
        }
        ox1 = Math.min(0, Math.max(f0.vw - f0.dw, ox1));
        px = -ox1 / (f0.dw - f0.vw);
      }''')

# ---------- 2b. phone: the icon row (top right) is a blocker for the timer too ----------
rep('''var blockers = avoid.slice(); if (POGLED.navRect) blockers.push(POGLED.navRect());''',
'''var blockers = avoid.slice(); if (POGLED.navRect) blockers.push(POGLED.navRect());
      { var ic = document.getElementById('icons').getBoundingClientRect(); if (ic.width) blockers.push({ l: ic.left - 6, t: ic.top - 6, r: ic.right + 6, b: ic.bottom + 6 }); }''')
