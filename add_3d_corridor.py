from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. CSS =====
if "kb3d-scene" not in c:
    css = '''
/* ===== 3D KORIDOR GALEREYASI ===== */
.kb3d-wrap { background: linear-gradient(180deg,#0f2236 0%, #16304b 100%); padding: 40px 0 56px; overflow: hidden; }
.kb3d-scene { perspective: 1100px; perspective-origin: 50% 42%; height: 460px; position: relative; cursor: grab; }
.kb3d-scene:active { cursor: grabbing; }
.kb3d-corridor { position: absolute; inset: 0; transform-style: preserve-3d; will-change: transform; }
.kb3d-shelf { position: absolute; left: -40%; width: 220%; display: flex; gap: 46px; justify-content: center; align-items: center; transform-style: preserve-3d; }
.kb3d-shelf-top { top: 6%; transform: rotateX(14deg); }
.kb3d-shelf-bottom { bottom: 2%; transform: rotateX(-14deg); }
.kb3d-shelf::after { content:''; position:absolute; left:0; right:0; bottom:-14px; height:10px; background: linear-gradient(90deg, transparent, rgba(184,148,68,.55), transparent); border-radius: 50%; filter: blur(3px); }
.kb3d-shelf-top::after { bottom: -18px; }
.kb3d-shelf-bottom::after { top: -18px; bottom: auto; }
.kb3d-book { position: relative; transform-style: preserve-3d; transition: transform .35s cubic-bezier(.22,1,.36,1), filter .3s; cursor: pointer; }
.kb3d-book:hover { transform: translateZ(60px) scale(1.06); z-index: 10; }
.kb3d-book:hover .hardcover-book { box-shadow: 0 30px 50px -12px rgba(0,0,0,.6), 0 0 0 2px rgba(184,148,68,.5); }
.kb3d-book .kb3d-cap { position:absolute; left:50%; transform: translateX(-50%); bottom:-30px; white-space:nowrap; font-size:10px; font-weight:700; color:#d4b46a; opacity:0; transition:opacity .3s; }
.kb3d-book:hover .kb3d-cap { opacity:1; }
.kb3d-fade-l, .kb3d-fade-r { position:absolute; top:0; bottom:0; width:14%; z-index:5; pointer-events:none; }
.kb3d-fade-l { left:0; background: linear-gradient(90deg,#0f2236, transparent); }
.kb3d-fade-r { right:0; background: linear-gradient(-90deg,#0f2236, transparent); }
.kb3d-hint { text-align:center; color:rgba(245,241,231,.55); font-size:12px; margin-top:10px; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("CSS 3D koridor qo'shildi")
else:
    done.append("CSS allaqachon bor")

# ===== 2. HTML bo'lim (hero'dan keyin) =====
if 'id="kb3d-scene"' not in c:
    hs = c.find('<section id="hero-section"')
    if hs != -1:
        # hero section tugashini topish
        i, depth, he = hs, 0, None
        while i < len(c):
            if c.startswith('<section', i): depth += 1; i += 8
            elif c.startswith('</section>', i):
                depth -= 1
                if depth == 0: he = i + 10; break
                i += 10
            else: i += 1
        html = '''
<!-- ===== 3D KORIDOR GALEREYASI ===== -->
<section class="kb3d-wrap">
  <div class="max-w-[1380px] mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-end justify-between mb-2">
      <div>
        <h2 class="font-extrabold text-2xl sm:text-3xl text-white tracking-tight">🏛️ Kutubxona zaliga kiring</h2>
        <p class="text-sm text-slate-300 mt-2">Javonlar orasidan suring — yoqqan kitobni bosing, ma'lumoti chiqadi</p>
      </div>
    </div>
  </div>
  <div class="kb3d-scene" id="kb3d-scene">
    <div class="kb3d-corridor" id="kb3d-corridor">
      <div class="kb3d-shelf kb3d-shelf-top" id="kb3d-shelf-top"></div>
      <div class="kb3d-shelf kb3d-shelf-bottom" id="kb3d-shelf-bottom"></div>
    </div>
    <div class="kb3d-fade-l"></div>
    <div class="kb3d-fade-r"></div>
  </div>
  <p class="kb3d-hint">← sichqoncha bilan suring →</p>
</section>'''
        if he:
            c = c[:he] + html + c[he:]
            done.append("HTML 3D bo'lim qo'shildi")
    else:
        done.append("WARN: hero topilmadi")
else:
    done.append("HTML allaqachon bor")

# ===== 3. JS render + harakat =====
if "function render3DGallery" not in c:
    js = '''
// ===== 3D KORIDOR =====
let kb3dPos = 0, kb3dDir = 1, kb3dAnim = null, kb3dDragging = false, kb3dLastX = 0, kb3dVel = 0;

function render3DGallery() {
  const top = document.getElementById("kb3d-shelf-top");
  const bot = document.getElementById("kb3d-shelf-bottom");
  if (!top || !bot) return;
  const scored = state.books.map(b => Object.assign({}, b, { _s: (b.rating||0)*10 + ((b.active_loans||0)+(b.active_reservations||0))*2 }))
    .sort((a,b) => b._s - a._s).slice(0, 16);
  const half = Math.ceil(scored.length / 2);
  const mk = (b, i) => {
    const z = (i % 4) * 40;
    return `<div class="kb3d-book" style="transform: translateZ(${z}px)" onclick="openBookDetailById(${b.id})">
      <div class="hardcover-book ${i%2? 'gold-variant':''} w-[118px] h-[168px] p-2.5">
        <div class="hardcover-inner-frame h-full rounded flex flex-col items-center justify-center text-center">
          <span class="text-[8px] uppercase tracking-widest text-gold-light font-bold">${escapeHtml((b.category||'').slice(0,10))}</span>
          <span class="font-serif text-[12px] font-bold text-white leading-tight mt-1 px-1 line-clamp-3">${escapeHtml(b.title)}</span>
          <span class="text-[9px] text-slate-300 mt-1.5 truncate max-w-full px-1">${escapeHtml(b.author)}</span>
          <span class="text-[10px] font-mono text-gold-light mt-1">★ ${(b.rating||0).toFixed(1)}</span>
        </div>
      </div>
      <span class="kb3d-cap">${escapeHtml(b.title).slice(0,22)}</span>
    </div>`;
  };
  top.innerHTML = scored.slice(0, half).map(mk).join("");
  bot.innerHTML = scored.slice(half).map(mk).join("");
  start3DAuto();
}

function start3DAuto() {
  if (kb3dAnim) return;
  const corridor = document.getElementById("kb3d-corridor");
  const loop = () => {
    if (!kb3dDragging) {
      kb3dVel *= 0.95;
      kb3dPos += kb3dDir * 0.35 + kb3dVel;
      if (kb3dPos > 600) { kb3dPos = 600; kb3dDir = -1; }
      if (kb3dPos < -600) { kb3dPos = -600; kb3dDir = 1; }
    }
    corridor.style.transform = `translateX(${kb3dPos}px)`;
    kb3dAnim = requestAnimationFrame(loop);
  };
  kb3dAnim = requestAnimationFrame(loop);
}

function init3DDrag() {
  const scene = document.getElementById("kb3d-scene");
  if (!scene || scene.dataset.kb3d) return;
  scene.dataset.kb3d = "1";
  scene.addEventListener("pointerdown", e => { kb3dDragging = true; kb3dLastX = e.clientX; scene.setPointerCapture(e.pointerId); });
  scene.addEventListener("pointermove", e => {
    if (!kb3dDragging) return;
    const dx = e.clientX - kb3dLastX;
    kb3dLastX = e.clientX;
    kb3dPos += dx; kb3dVel = dx * 0.6;
  });
  const stop = () => { kb3dDragging = false; };
  scene.addEventListener("pointerup", stop);
  scene.addEventListener("pointercancel", stop);
  scene.addEventListener("wheel", e => { e.preventDefault(); kb3dPos -= e.deltaY * 0.6; }, { passive: false });
}
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("JS 3D render + drag qo'shildi")
    else:
        done.append("WARN: escapeHtml topilmadi")
else:
    done.append("JS allaqachon bor")

# ===== 4. loadBooks + init chaqiruvi =====
old = "renderBooks(); if (typeof renderDailyRecommendation === 'function') renderDailyRecommendation();"
new = "renderBooks(); if (typeof render3DGallery === 'function') render3DGallery(); if (typeof renderDailyRecommendation === 'function') renderDailyRecommendation();"
if old in c:
    c = c.replace(old, new, 1)
    done.append("loadBooks: render3DGallery chaqiruvi qo'shildi")
elif "render3DGallery()" in c:
    done.append("Chaqiruv allaqachon bor")
else:
    done.append("WARN: loadBooks joyi topilmadi")

# init3DDrag ni DOMContentLoaded ga qo'shamiz
if "init3DDrag()" not in c.split("render3DGallery")[0]:
    dom = c.find("init3DDrag")
    # oddiy: oxirgi init chaqiruvi yoniga
    init_marker = "document.addEventListener('DOMContentLoaded'"
    if init_marker in c:
        idx = c.find(init_marker)
        brace = c.find("{", idx)
        c = c[:brace+1] + "\n  if (typeof init3DDrag === 'function') init3DDrag();" + c[brace+1:]
        done.append("init3DDrag DOMContentLoaded ga qo'shildi")
    else:
        done.append("WARN: DOMContentLoaded topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
