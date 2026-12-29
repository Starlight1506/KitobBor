// ===== 3D KUTUBXONA SIMULATORI (mustaqil, index.htmlga tegmaydi) =====
(function () {
  if (window.__KB3D__) return; window.__KB3D__ = true;

  var S = { scene:null, cam:null, ren:null, player:null, books:[], keys:{},
            hover:null, tip:null, ready:false, t:0, moving:false };

  function g(id){ return document.getElementById(id); }
  function T(){ return (typeof THREE!=='undefined'); }
  function tr(k,f){ try{ return (window.translations && window.translations[window.currentLang] && window.translations[window.currentLang][k]) || f; }catch(e){ return f; } }

  // --- Spayn (kitob orqasi) teksturasi ---
  function spine(book){
    var cv=document.createElement('canvas'); cv.width=128; cv.height=512;
    var x=cv.getContext('2d');
    var gold=(book.id||0)%2===0;
    x.fillStyle=gold?'#16304b':'#0f2236'; x.fillRect(0,0,128,512);
    x.strokeStyle='#c9a85b'; x.lineWidth=5; x.strokeRect(9,9,110,494);
    x.save(); x.translate(64,256); x.rotate(-Math.PI/2);
    x.fillStyle='#f5f1e7'; x.font='bold 22px Georgia'; x.textAlign='center'; x.textBaseline='middle';
    x.fillText((book.title||'').slice(0,22),0,-26);
    x.fillStyle='#c9a85b'; x.font='15px sans-serif';
    x.fillText((book.author||'').slice(0,16),0,30);
    x.restore();
    var t=new THREE.CanvasTexture(cv); t.anisotropy=4; return t;
  }

  // --- Procedural "talaba" (referencedagi navy+gold uniforma) ---
  function buildStudent(){
    var grp=new THREE.Group();
    var navy=new THREE.MeshStandardMaterial({color:0x16304b,roughness:0.6});
    var gold=new THREE.MeshStandardMaterial({color:0xc9a85b,roughness:0.4,metalness:0.3});
    var skin=new THREE.MeshStandardMaterial({color:0xe8b89a,roughness:0.7});
    var hair=new THREE.MeshStandardMaterial({color:0x1a1a1a,roughness:0.8});
    var pant=new THREE.MeshStandardMaterial({color:0x2b2b33,roughness:0.8});
    var shoe=new THREE.MeshStandardMaterial({color:0x6b4a2f,roughness:0.7});
    var torso=new THREE.Mesh(new THREE.BoxGeometry(0.55,0.7,0.32),navy); torso.position.y=1.15; grp.add(torso);
    var trim=new THREE.Mesh(new THREE.BoxGeometry(0.56,0.06,0.33),gold); trim.position.y=0.82; grp.add(trim);
    var head=new THREE.Mesh(new THREE.SphereGeometry(0.22,16,16),skin); head.position.y=1.72; grp.add(head);
    var hr=new THREE.Mesh(new THREE.SphereGeometry(0.235,16,16),hair); hr.position.set(0,1.78,-0.04); grp.add(hr);
    var armL=new THREE.Mesh(new THREE.BoxGeometry(0.13,0.6,0.13),navy); armL.position.set(-0.36,1.1,0); grp.add(armL);
    var armR=armL.clone(); armR.position.x=0.36; grp.add(armR);
    var book=new THREE.Mesh(new THREE.BoxGeometry(0.18,0.26,0.05),new THREE.MeshStandardMaterial({color:0xb85450,roughness:0.6}));
    book.position.set(-0.36,0.95,0.12); grp.add(book);
    var legL=new THREE.Mesh(new THREE.BoxGeometry(0.18,0.6,0.18),pant); legL.position.set(-0.14,0.45,0); grp.add(legL);
    var legR=legL.clone(); legR.position.x=0.14; grp.add(legR);
    var shL=new THREE.Mesh(new THREE.BoxGeometry(0.2,0.1,0.28),shoe); shL.position.set(-0.14,0.06,0.04); grp.add(shL);
    var shR=shL.clone(); shR.position.x=0.14; grp.add(shR);
    grp.traverse(function(o){ if(o.isMesh){o.castShadow=true;} });
    grp.userData={armL:armL,armR:armR,legL:legL,legR:legR};
    return grp;
  }

  function init(){
    var stage=g('kb3d-stage'); if(!stage) return;
    if(!T()){ var sec=g('kb3d-section'); if(sec) sec.style.display='none'; return; }
    if(!window.state || !window.state.books || window.state.books.length===0){ setTimeout(init,800); return; }
    if(S.ready) return; S.ready=true;

    var W=stage.clientWidth||900, H=stage.clientHeight||520;
    S.scene=new THREE.Scene();
    S.scene.background=new THREE.Color(0x0b3028);
    S.scene.fog=new THREE.Fog(0x0b3028,12,46);
    S.cam=new THREE.PerspectiveCamera(60,W/H,0.1,120);
    S.ren=new THREE.WebGLRenderer({antialias:true});
    S.ren.setSize(W,H); S.ren.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
    S.ren.shadowMap.enabled=true;
    stage.appendChild(S.ren.domElement);

    // Yorug'lik (referencedagi iliq shamlar)
    S.scene.add(new THREE.AmbientLight(0xfff2dd,0.9));
    var dl=new THREE.DirectionalLight(0xffd9a0,0.6); dl.position.set(4,8,6); S.scene.add(dl);
    for(var i=0;i<5;i++){ var p=new THREE.PointLight(0xffb45e,60,18); p.position.set(0,5,-4-i*5); S.scene.add(p); }

    // Pol + shift + orqa devor
    var floor=new THREE.Mesh(new THREE.PlaneGeometry(10,60),new THREE.MeshStandardMaterial({color:0x5a3a22,roughness:0.85}));
    floor.rotation.x=-Math.PI/2; floor.receiveShadow=true; S.scene.add(floor);
    var ceil=new THREE.Mesh(new THREE.PlaneGeometry(10,60),new THREE.MeshStandardMaterial({color:0x081f1a}));
    ceil.rotation.x=Math.PI/2; ceil.position.y=6; S.scene.add(ceil);
    var back=new THREE.Mesh(new THREE.PlaneGeometry(10,6),new THREE.MeshStandardMaterial({color:0x0b3028}));
    back.position.set(0,3,-30); S.scene.add(back);

    // Javonlar + kitoblar (ALIFBO tartibida)
    var wood=new THREE.MeshStandardMaterial({color:0x7a4f28,roughness:0.72});
    var sorted=window.state.books.slice().sort(function(a,b){return (a.title||'').localeCompare(b.title||'');});
    function shelf(x){
      var grp=new THREE.Group();
      var frame=new THREE.Mesh(new THREE.BoxGeometry(0.25,5,26),wood); frame.position.set(0,2.5,-13); grp.add(frame);
      for(var r=0;r<4;r++){ var pl=new THREE.Mesh(new THREE.BoxGeometry(0.7,0.08,26),wood); pl.position.set(x>0?-0.35:0.35,0.6+r*1.1,-13); grp.add(pl); }
      grp.position.x=x; S.scene.add(grp); return grp;
    }
    var left=shelf(-3.4), right=shelf(3.4);
    var perRow=8, rows=4, zStart=2, zStep=1.4;
    var idx=0;
    function place(side){
      for(var r=0;r<rows;r++) for(var c=0;c<perRow;c++){
        if(idx>=sorted.length) return;
        var b=sorted[idx++];
        var bm=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.95,0.32),new THREE.MeshStandardMaterial({map:spine(b),roughness:0.6}));
        bm.position.set(side>0?-0.45:0.45, 0.6+r*1.1+0.5, zStart-c*zStep-r*0.0);
        bm.position.z = zStart - c*zStep; // bir qator bo'ylab
        bm.userData={bookId:b.id,title:b.title};
        side.add(bm); S.books.push(bm);
      }
    }
    // chap: A..M, o'ng: N..Z
    var mid=Math.ceil(sorted.length/2);
    var saved=idx; idx=0;
    (function(){ var lim=mid; for(var r=0;r<rows;r++) for(var c=0;c<perRow;c++){ if(idx>=lim) return; var b=sorted[idx++]; var bm=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.95,0.32),new THREE.MeshStandardMaterial({map:spine(b),roughness:0.6})); bm.position.set(-0.45,0.6+r*1.1+0.5,zStart-c*zStep); bm.userData={bookId:b.id,title:b.title}; left.add(bm); S.books.push(bm);} })();
    (function(){ for(var r=0;r<rows;r++) for(var c=0;c<perRow;c++){ if(idx>=sorted.length) return; var b=sorted[idx++]; var bm=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.95,0.32),new THREE.MeshStandardMaterial({map:spine(b),roughness:0.6})); bm.position.set(0.45,0.6+r*1.1+0.5,zStart-c*zStep); bm.userData={bookId:b.id,title:b.title}; right.add(bm); S.books.push(bm);} })();

    // Bola
    S.player=buildStudent(); S.player.position.set(0,0,6); S.scene.add(S.player);

    // Tooltip
    S.tip=document.createElement('div');
    S.tip.style.cssText='position:absolute;pointer-events:none;z-index:20;transform:translate(-50%,-130%);background:rgba(8,31,26,.92);border:1px solid rgba(201,168,91,.6);color:#f5f1e7;padding:7px 13px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap;opacity:0;transition:opacity .2s;backdrop-filter:blur(6px)';
    stage.appendChild(S.tip);

    // Hover + click
    var ray=new THREE.Raycaster(), ptr=new THREE.Vector2();
    stage.addEventListener('mousemove',function(e){
      var r=stage.getBoundingClientRect();
      ptr.x=((e.clientX-r.left)/r.width)*2-1; ptr.y=-((e.clientY-r.top)/r.height)*2+1;
      ray.setFromCamera(ptr,S.cam);
      var hit=ray.intersectObjects(S.books)[0];
      if(hit){
        if(S.hover!==hit.object){ if(S.hover)S.hover.scale.set(1,1,1); S.hover=hit.object; S.hover.scale.set(1.2,1.2,1.2); }
        S.tip.innerHTML='📖 '+(hit.object.userData.title||'').slice(0,26)+' <span style="color:#c9a85b">→ ochish</span>';
        S.tip.style.left=(e.clientX-r.left)+'px'; S.tip.style.top=(e.clientY-r.top)+'px'; S.tip.style.opacity='1';
        stage.style.cursor='pointer';
      } else { if(S.hover){S.hover.scale.set(1,1,1);S.hover=null;} S.tip.style.opacity='0'; stage.style.cursor='grab'; }
    });
    stage.addEventListener('click',function(){ if(S.hover && window.openBookDetailById) window.openBookDetailById(S.hover.userData.bookId); });

    // Harakat (WASD / strelka) — ORQAGA ham ishlaydi
    window.addEventListener('keydown',function(e){ S.keys[e.key.toLowerCase()]=true; if(['w','a','s','d','arrowup','arrowdown','arrowleft','arrowright'].indexOf(e.key.toLowerCase())>=0)e.preventDefault(); });
    window.addEventListener('keyup',function(e){ S.keys[e.key.toLowerCase()]=false; });

    function loop(){
      requestAnimationFrame(loop);
      var sp=0.12, dx=0, dz=0;
      if(S.keys['w']||S.keys['arrowup']) dz-=sp;
      if(S.keys['s']||S.keys['arrowdown']) dz+=sp;
      if(S.keys['a']||S.keys['arrowleft']) dx-=sp;
      if(S.keys['d']||S.keys['arrowright']) dx+=sp;
      S.moving=(dx!==0||dz!==0);
      var nx=S.player.position.x+dx, nz=S.player.position.z+dz;
      if(nx>-2.6&&nx<2.6) S.player.position.x=nx;       // kenglik chegarasi
      if(nz>-26&&nz<8) S.player.position.z=nz;          // ORQAGA erkin (8 dan -26 gacha)
      // Yurish animatsiyasi
      if(S.moving){ S.t+=0.25; var u=S.player.userData; u.legL.rotation.x=Math.sin(S.t)*0.5; u.legR.rotation.x=-Math.sin(S.t)*0.5; u.armL.rotation.x=-Math.sin(S.t)*0.4; u.armR.rotation.x=Math.sin(S.t)*0.4; }
      // Kamera bolani orqadan kuzatadi
      S.cam.position.set(S.player.position.x, 2.6, S.player.position.z+5);
      S.cam.lookAt(S.player.position.x, 1.4, S.player.position.z-1);
      S.ren.render(S.scene,S.cam);
    }
    loop();

    window.addEventListener('resize',function(){ var w=stage.clientWidth,h=stage.clientHeight; S.cam.aspect=w/h; S.cam.updateProjectionMatrix(); S.ren.setSize(w,h); });
  }

  if(document.readyState!=='loading') init(); else document.addEventListener('DOMContentLoaded',init);
})();
