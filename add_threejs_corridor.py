from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. Three.js CDN =====
if "three.min.js" not in c:
    c = c.replace('<script src="https://unpkg.com/html5-qrcode"></script>',
        '<script src="https://unpkg.com/html5-qrcode"></script>\n<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>', 1)
    done.append("✓ Three.js CDN qo'shildi")

# ===== 2. CSS =====
if "kb3d-stage" not in c.split('</style>')[0]:
    css = '''
/* ===== 3D KORIDOR (Three.js) ===== */
.kb3d-section { background: linear-gradient(180deg,#081f1a 0%, #0b3028 100%); padding: 44px 0 52px; border-top: 1px solid rgba(201,168,91,0.25); }
.kb3d-stage { position: relative; height: 520px; border-radius: 24px; overflow: hidden; cursor: grab; border: 1px solid rgba(201,168,91,0.35); box-shadow: 0 30px 60px -20px rgba(0,0,0,0.6); }
.kb3d-stage:active { cursor: grabbing; }
.kb3d-stage canvas { display:block; }
.kb3d-tip { position:absolute; pointer-events:none; z-index:20; transform: translate(-50%,-130%); background: rgba(8,31,26,0.92); border: 1px solid rgba(201,168,91,0.6); color:#f5f1e7; padding: 8px 14px; border-radius: 999px; font-size: 12px; font-weight: 700; white-space: nowrap; opacity: 0; transition: opacity .2s; backdrop-filter: blur(6px); }
.kb3d-tip.show { opacity: 1; }
.kb3d-tip .kb3d-go { color:#c9a85b; margin-left: 6px; }
.kb3d-badge { position:absolute; top:14px; left:50%; transform:translateX(-50%); z-index:15; display:flex; align-items:center; gap:8px; background: rgba(8,31,26,0.85); border:1px solid rgba(201,168,91,0.5); color:#f5f1e7; font-size:12px; font-weight:700; padding: 8px 18px; border-radius:999px; backdrop-filter: blur(8px); pointer-events:none; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("✓ CSS qo'shildi")

# ===== 3. HTML (hero'dan keyin) =====
if 'id="kb3d-stage"' not in c:
    hs = c.find('<section id="hero-section"')
    i, depth, he = hs, 0, None
    while i < len(c):
        if c.startswith('<section', i): depth += 1; i += 8
        elif c.startswith('</section>', i):
            depth -= 1
            if depth == 0: he = i + 10; break
            i += 10
        else: i += 1
    html = '''
<!-- ===== 3D KORIDOR (Three.js) ===== -->
<section class="kb3d-section" id="kb3d-section">
<div class="max-w-[1380px] mx-auto px-4 sm:px-6 lg:px-8">
  <div class="mb-6">
    <h2 class="font-extrabold text-2xl sm:text-3xl text-[#f5f1e7] tracking-tight">🏛️ 3D Kutubxona Zaliga Kirish</h2>
    <p class="text-sm text-[#c9a85b] mt-1.5">Javonlar orasidan suring — kitobni bosing, ma'lumoti ochiladi</p>
  </div>
  <div class="kb3d-stage" id="kb3d-stage">
    <div class="kb3d-badge">📖 KitobBor — Onlayn Kitob Javoni</div>
    <div class="kb3d-tip" id="kb3d-tip"></div>
  </div>
</div>
</section>'''
    c = c[:he] + html + c[he:]
    done.append("✓ HTML bo'lim qo'shildi")

# ===== 4. JS =====
if "function initCorridor3D" not in c:
    js = '''
// ===== 3D KORIDOR (Three.js) =====
const kb3 = { inited:false, meshes:[], raf:null, visible:true, yaw:0, yawT:0, t:0 };
function kb3_spine(book, w, h){
  const cv = document.createElement("canvas"); cv.width=w; cv.height=h;
  const x = cv.getContext("2d");
  const gold = (book.id||0)%2===0;
  x.fillStyle = gold ? "#16304b" : "#0f2236"; x.fillRect(0,0,w,h);
  x.strokeStyle = "#c9a85b"; x.lineWidth = 6; x.strokeRect(10,10,w-20,h-20);
  x.save(); x.translate(w/2, h/2); x.rotate(-Math.PI/2);
  x.fillStyle = "#f5f1e7"; x.font = "bold " + Math.floor(w*0.62) + "px Georgia";
  x.textAlign="center"; x.textBaseline="middle";
  const t = (book.title||"").slice(0,26); x.fillText(t, 0, -w*0.12);
  x.fillStyle = "#c9a85b"; x.font = Math.floor(w*0.4) + "px sans-serif";
  x.fillText((book.author||"").slice(0,20), 0, w*0.22);
  x.restore();
  const tex = new THREE.CanvasTexture(cv); tex.anisotropy = 4; return tex;
}
function initCorridor3D(){
  if (kb3.inited) return;
  const stage = document.getElementById("kb3d-stage");
  if (!stage) return;
  if (typeof THREE === "undefined") { const s=document.getElementById("kb3d-section"); if(s) s.style.display="none"; return; }
  if (!state.books || state.books.length===0) { setTimeout(initCorridor3D, 800); return; }
  kb3.inited = true;
  const W = stage.clientWidth, H = stage.clientHeight;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0b3028);
  scene.fog = new THREE.Fog(0x0b3028, 10, 40);
  const camera = new THREE.PerspectiveCamera(58, W/H, 0.1, 100);
  const renderer = new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(W,H); renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
  stage.appendChild(renderer.domElement);
  scene.add(new THREE.AmbientLight(0xfff2dd, 0.55));
  const L1 = new THREE.PointLight(0xffb45e, 80, 30); L1.position.set(0,4.5,6); scene.add(L1);
  const L2 = new THREE.PointLight(0xffd9a0, 50, 26); L2.position.set(0,4,-4); scene.add(L2);
  const L3 = new THREE.PointLight(0xc9a85b, 30, 22); L3.position.set(0,2.5,-16); scene.add(L3);
  const wood = new THREE.MeshStandardMaterial({color:0x7a4f28, roughness:0.72});
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(24,64), new THREE.MeshStandardMaterial({color:0x6b4a2f, roughness:0.85}));
  floor.rotation.x = -Math.PI/2; scene.add(floor);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(24,64), new THREE.MeshStandardMaterial({color:0x081f1a}));
  ceil.rotation.x = Math.PI/2; ceil.position.y = 6; scene.add(ceil);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(24,6), new THREE.MeshStandardMaterial({color:0x0b3028}));
  wall.position.set(0,3,-22); scene.add(wall);
  function shelf(x, side){
    const g = new THREE.Group(); const rows=4, cols=7, bw=1.05, bh=1.18, bd=0.5;
    for(let r=0;r<=rows;r++){ const b=new THREE.Mesh(new THREE.BoxGeometry(cols*bw+0.4,0.09,bd+0.2),wood); b.position.set(0,r*bh+0.15,0); g.add(b); }
    const sL=new THREE.Mesh(new THREE.BoxGeometry(0.14,rows*bh+0.7,bd+0.25),wood); sL.position.set(-cols*bw/2-0.16,rows*bh/2+0.2,0); g.add(sL);
    const sR=sL.clone(); sR.position.x=cols*bw/2+0.16; g.add(sR);
    const bk=new THREE.Mesh(new THREE.BoxGeometry(cols*bw+0.4,rows*bh+0.7,0.07),new THREE.MeshStandardMaterial({color:0x5d3a1e,roughness:0.9})); bk.position.set(0,rows*bh/2+0.2,-bd/2-0.03); g.add(bk);
    let bi = side>0 ? 0 : 1;
    for(let r=0;r<rows;r++) for(let col=0;col<cols;col++){
      const book = state.books[bi % state.books.length]; bi += 2;
      const h=bh*0.85, w=bw*0.72;
      const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,bd*0.78), new THREE.MeshStandardMaterial({map:kb3_spine(book,128,512), roughness:0.6}));
      m.position.set(-cols*bw/2 + bw*(col+0.5), r*bh + 0.15 + h/2 + 0.05, 0.05);
      m.userData={bookId:book.id, title:book.title};
      g.add(m); kb3.meshes.push(m);
    }
    g.position.set(x, 0, -4); g.rotation.y = side>0 ? -Math.PI/2 : Math.PI/2;
    scene.add(g);
  }
  shelf(3.6, 1); shelf(-3.6, -1);
  const tip = document.getElementById("kb3d-tip");
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2();
  let hovered = null;
  stage.addEventListener("pointermove", e => {
    const r = stage.getBoundingClientRect();
    ptr.x = ((e.clientX-r.left)/r.width)*2-1; ptr.y = -((e.clientY-r.top)/r.height)*2+1;
    ray.setFromCamera(ptr, camera);
    const hit = ray.intersectObjects(kb3.meshes)[0];
    if (hit) {
      if (hovered !== hit.object) {
        if (hovered) hovered.scale.set(1,1,1);
        hovered = hit.object; hovered.scale.set(1.15,1.15,1.15);
      }
      tip.innerHTML = "📖 " + hovered.userData.title.slice(0,28) + '<span class="kb3d-go">Mutolaa qilish →</span>';
      tip.style.left = (e.clientX-r.left)+"px"; tip.style.top = (e.clientY-r.top)+"px";
      tip.classList.add("show");
    } else {
      if (hovered) { hovered.scale.set(1,1,1); hovered=null; }
      tip.classList.remove("show");
    }
  });
  stage.addEventListener("click", () => { if (hovered) openBookDetailById(hovered.userData.bookId); });
  let drag=false, lx=0;
  stage.addEventListener("pointerdown", e => { drag=true; lx=e.clientX; });
  window.addEventListener("pointerup", () => drag=false);
  window.addEventListener("pointermove", e => { if (drag) kb3.yawT += (e.clientX-lx)*0.004; lx=e.clientX; });
  function loop(){
    kb3.raf = requestAnimationFrame(loop);
    if (!kb3.visible) return;
    kb3.t += 0.0035;
    kb3.yaw += (kb3.yawT - kb3.yaw)*0.08;
    const z = 14 - 30*(0.5-0.5*Math.cos(kb3.t));
    camera.position.set(Math.sin(kb3.t*1.7)*0.35, 2.3, z);
    camera.rotation.set(0, kb3.yaw + Math.sin(kb3.t*1.7)*0.02, 0);
    renderer.render(scene, camera);
  }
  loop();
  new IntersectionObserver(es => es.forEach(en => kb3.visible = en.isIntersecting)).observe(stage);
  window.addEventListener("resize", () => {
    const w = stage.clientWidth, h = stage.clientHeight;
    camera.aspect = w/h; camera.updateProjectionMatrix(); renderer.setSize(w,h);
  });
}
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("✓ JS Three.js koridor qo'shildi")

# ===== 5. chaqiruv =====
old = "renderBooks(); initTheme();"
new = "renderBooks(); initTheme(); if (typeof initCorridor3D === 'function') initCorridor3D();"
if old in c and "initCorridor3D();" not in old:
    c = c.replace(old, new, 1)
    done.append("✓ loadBooks: initCorridor3D chaqiruvi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
