// ===== 3D KUTUBXONA SIMULATORI (v4 — qahramon buriladi + mobil joystick) =====
(function () {
  if (window.__KB3D__) return; window.__KB3D__ = true;

  var S = { scene:null, cam:null, ren:null, player:null, books:[], keys:{},
            hover:null, tip:null, ready:false, t:0, moving:false,
            yaw:0, pitch:0, drag:false, lx:0, ly:0,
            joy:null, joyActive:false, joyId:null, joyDx:0, joyDy:0 };

  function g(id){ return document.getElementById(id); }
  function T(){ return (typeof THREE!=='undefined'); }

  // --- Spayn teksturasi ---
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

  // --- Qahramon (navy+gold uniforma) ---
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
    grp.userData={armL:armL,armR:armR,legL:legL,legR:legR};
    return grp;
  }

  // --- Virtual Joystick (mobil uchun) ---
  function buildJoystick(stage){
    var wrap=document.createElement('div');
    wrap.style.cssText='position:absolute;left:16px;bottom:16px;width:110px;height:110px;border-radius:50%;background:rgba(255,255,255,0.12);border:2px solid rgba(201,168,91,0.5);z-index:30;touch-action:none;';
    var stick=document.createElement('div');
    stick.style.cssText='position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(201,168,91,0.8);border:2px solid #fff;transition:transform 0.05s;';
    wrap.appendChild(stick);
    stage.appendChild(wrap);

    function onStart(e){
      e.preventDefault();
      S.joyActive=true; S.joyId=e.touches?e.touches[0].identifier:null;
    }
    function onMove(e){
      if(!S.joyActive) return;
      e.preventDefault();
      var touch=null;
      if(e.touches){ for(var i=0;i<e.touches.length;i++){ if(e.touches[i].identifier===S.joyId){ touch=e.touches[i]; break; } } }
      else touch=e;
      if(!touch) return;
      var r=wrap.getBoundingClientRect();
      var cx=r.left+r.width/2, cy=r.top+r.height/2;
      var dx=touch.clientX-cx, dy=touch.clientY-cy;
      var dist=Math.sqrt(dx*dx+dy*dy), max=r.width/2-22;
      if(dist>max){ dx=dx/dist*max; dy=dy/dist*max; }
      stick.style.transform='translate('+(dx)+'px,'+(dy)+'px)';
      S.joyDx=dx/max; S.joyDy=dy/max;
    }
    function onEnd(e){
      S.joyActive=false; S.joyId=null;
      stick.style.transform='translate(0,0)';
      S.joyDx=0; S.joyDy=0;
    }
    wrap.addEventListener('touchstart',onStart,{passive:false});
    wrap.addEventListener('touchmove',onMove,{passive:false});
    wrap.addEventListener('touchend',onEnd);
    wrap.addEventListener('touchcancel',onEnd);
    // Mouse fallback (desktop test)
    var md=false;
    wrap.addEventListener('mousedown',function(e){ md=true; onStart(e); });
    window.addEventListener('mousemove',function(e){ if(md) onMove(e); });
    window.addEventListener('mouseup',function(){ if(md){ md=false; onEnd(); } });
    return wrap;
  }

  // --- Qarashni boshqarish (sichqoncha/drag) ---
  function setupLookControls(stage){
    // Desktop: sichqoncha drag bilan qaraydi
    stage.addEventListener('mousedown',function(e){
      if(e.target.closest && e.target.closest('[data-joy]')) return;
      S.drag=true; S.lx=e.clientX; S.ly=e.clientY;
    });
    window.addEventListener('mousemove',function(e){
      if(!S.drag) return;
      var dx=e.clientX-S.lx, dy=e.clientY-S.ly;
      S.lx=e.clientX; S.ly=e.clientY;
      S.yaw-=dx*0.004;
      S.pitch-=dy*0.004;
      S.pitch=Math.max(-0.6,Math.min(0.6,S.pitch));
    });
    window.addEventListener('mouseup',function(){ S.drag=false; });

    // Mobil: o'ng tomonda drag bilan qaraydi
    var touchId=null, tx=0, ty=0;
    stage.addEventListener('touchstart',function(e){
      for(var i=0;i<e.changedTouches.length;i++){
        var t=e.changedTouches[i];
        if(t.clientX>stage.clientWidth/2){
          touchId=t.identifier; tx=t.clientX; ty=t.clientY; break;
        }
      }
    });
    stage.addEventListener('touchmove',function(e){
      if(touchId===null) return;
      for(var i=0;i<e.changedTouches.length;i++){
        var t=e.changedTouches[i];
        if(t.identifier===touchId){
          var dx=t.clientX-tx, dy=t.clientY-ty;
          tx=t.clientX; ty=t.clientY;
          S.yaw-=dx*0.005;
          S.pitch-=dy*0.005;
          S.pitch=Math.max(-0.6,Math.min(0.6,S.pitch));
        }
      }
    });
    stage.addEventListener('touchend',function(e){
      for(var i=0;i<e.changedTouches.length;i++){
        if(e.changedTouches[i].identifier===touchId) touchId=null;
      }
    });
  }

  function init(){
    var stage=g('kb3d-stage'); if(!stage) return;
    if(!T()){ stage.innerHTML='<div style="padding:40px;text-align:center;color:#f5f1e7">WebGL qo\'llab-quvvatlanmaydi</div>'; return; }
    if(!window.state || !window.state.books || window.state.books.length===0){ setTimeout(init,800); return; }
    if(S.ready) return; S.ready=true;

    var W=stage.clientWidth||900, H=stage.clientHeight||520;
    S.scene=new THREE.Scene();
    S.scene.background=new THREE.Color(0x0b3028);
    S.scene.fog=new THREE.Fog(0x0b3028,14,50);
    S.cam=new THREE.PerspectiveCamera(65,W/H,0.1,120);
    S.ren=new THREE.WebGLRenderer({antialias:true});
    S.ren.setSize(W,H); S.ren.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
    stage.appendChild(S.ren.domElement);

    // Yorug'lik
    S.scene.add(new THREE.AmbientLight(0xfff2dd,0.9));
    var dl=new THREE.DirectionalLight(0xffd9a0,0.6); dl.position.set(4,8,6); S.scene.add(dl);
    for(var i=0;i<5;i++){ var p=new THREE.PointLight(0xffb45e,50,16); p.position.set(0,5,-3-i*5); S.scene.add(p); }

    // Pol / shift / orqa devor
    var floor=new THREE.Mesh(new THREE.PlaneGeometry(10,60),new THREE.MeshStandardMaterial({color:0x5a3a22,roughness:0.85}));
    floor.rotation.x=-Math.PI/2; S.scene.add(floor);
    var ceil=new THREE.Mesh(new THREE.PlaneGeometry(10,60),new THREE.MeshStandardMaterial({color:0x081f1a}));
    ceil.rotation.x=Math.PI/2; ceil.position.y=6; S.scene.add(ceil);
    var back=new THREE.Mesh(new THREE.PlaneGeometry(10,6),new THREE.MeshStandardMaterial({color:0x0b3028}));
    back.position.set(0,3,-26); S.scene.add(back);

    // Javonlar
    var wood=new THREE.MeshStandardMaterial({color:0x7a4f28,roughness:0.72});
    var woodDark=new THREE.MeshStandardMaterial({color:0x5d3a1e,roughness:0.9});
    function buildShelf(side){
      var grp=new THREE.Group();
      var cx=side*3.4;
      var bp=new THREE.Mesh(new THREE.BoxGeometry(0.15,5,24),woodDark);
      bp.position.set(cx+side*0.55,2.5,-12); grp.add(bp);
      var sp1=new THREE.Mesh(new THREE.BoxGeometry(1.15,5,0.12),wood); sp1.position.set(cx,2.5,0); grp.add(sp1);
      var sp2=sp1.clone(); sp2.position.z=-24; grp.add(sp2);
      for(var r=0;r<4;r++){
        var pl=new THREE.Mesh(new THREE.BoxGeometry(1.1,0.08,24),wood);
        pl.position.set(cx,0.7+r*1.15,-12); grp.add(pl);
      }
      S.scene.add(grp);
      return {grp:grp, cx:cx};
    }
    var left=buildShelf(-1), right=buildShelf(1);

    // Kitoblar — ALIFBO TARTIBIDA
    var sorted=window.state.books.slice().sort(function(a,b){return (a.title||'').localeCompare(b.title||'');});
    var perRow=12, rows=4, z0=-1.5, zStep=0.75;
    var idx=0;
    function placeBooks(sh){
      for(var r=0;r<rows;r++){
        var plankY=0.7+r*1.15;
        for(var c=0;c<perRow;c++){
          if(idx>=sorted.length) return;
          var b=sorted[idx++];
          var bm=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.92,0.6),
            new THREE.MeshStandardMaterial({map:spine(b),roughness:0.6}));
          bm.position.set(sh.cx+sh.cx/Math.abs(sh.cx)*(-0.15), plankY+0.5, z0-c*zStep);
          bm.userData={bookId:b.id,title:b.title};
          S.scene.add(bm); S.books.push(bm);
        }
      }
    }
    placeBooks(left); placeBooks(right);

    // Qahramon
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
    stage.addEventListener('click',function(e){
      if(S.drag) return;
      if(S.hover && window.openBookDetailById) window.openBookDetailById(S.hover.userData.bookId);
    });

    // Klaviatura
    window.addEventListener('keydown',function(e){ S.keys[e.key.toLowerCase()]=true; if(['w','a','s','d','arrowup','arrowdown','arrowleft','arrowright'].indexOf(e.key.toLowerCase())>=0) e.preventDefault(); });
    window.addEventListener('keyup',function(e){ S.keys[e.key.toLowerCase()]=false; });

    // Qarash boshqaruvi
    setupLookControls(stage);

    // Virtual joystick (mobil)
    S.joy=buildJoystick(stage);
    S.joy.setAttribute('data-joy','1');

    // Yopish tugmasi
    var closeBtn=document.createElement('button');
    closeBtn.innerHTML='✕ Yopish';
    closeBtn.style.cssText='position:absolute;top:12px;right:12px;z-index:30;padding:8px 16px;border-radius:999px;background:rgba(201,168,91,0.9);color:#0f172a;font-weight:700;font-size:13px;border:none;cursor:pointer;';
    closeBtn.onclick=function(){ if(window.switchView) window.switchView('home'); };
    stage.appendChild(closeBtn);

    // Yordam matni
    var help=document.createElement('div');
    help.innerHTML='🖱️ Sichqoncha: qaraydi | WASD: yuradi | 📱 Chap: joystick | O\'ng: suring';
    help.style.cssText='position:absolute;bottom:12px;left:50%;transform:translateX(-50%);z-index:30;padding:6px 14px;border-radius:999px;background:rgba(8,31,26,0.85);color:#f5f1e7;font-size:11px;border:1px solid rgba(201,168,91,0.4);pointer-events:none;white-space:nowrap;';
    stage.appendChild(help);

    // Loop
    function loop(){
      requestAnimationFrame(loop);
      var sp=0.12, dx=0, dz=0;
      // Klaviatura
      if(S.keys['w']||S.keys['arrowup']) dz-=sp;
      if(S.keys['s']||S.keys['arrowdown']) dz+=sp;
      if(S.keys['a']||S.keys['arrowleft']) dx-=sp;
      if(S.keys['d']||S.keys['arrowright']) dx+=sp;
      // Joystick
      if(S.joyActive){
        dx+=S.joyDx*sp;
        dz+=S.joyDy*sp;
      }
      S.moving=(Math.abs(dx)>0.001||Math.abs(dz)>0.001);

      // Harakatni kamera yo'nalishiga nisbatan
      var sinY=Math.sin(S.yaw), cosY=Math.cos(S.yaw);
      var worldDx=dx*cosY - dz*sinY;
      var worldDz=dx*sinY + dz*cosY;

      var nx=S.player.position.x+worldDx, nz=S.player.position.z+worldDz;
      if(nx>-2.6&&nx<2.6) S.player.position.x=nx;
      if(nz>-24&&nz<8) S.player.position.z=nz;

      // Yurish animatsiyasi
      if(S.moving){
        S.t+=0.25;
        var u=S.player.userData;
        u.legL.rotation.x=Math.sin(S.t)*0.5;
        u.legR.rotation.x=-Math.sin(S.t)*0.5;
        u.armL.rotation.x=-Math.sin(S.t)*0.4;
        u.armR.rotation.x=Math.sin(S.t)*0.4;
        // Qahramon kamera yo'nalishiga qaraydi
        S.player.rotation.y=S.yaw;
      }

      // Kamera: qahramonni orqadan kuzatadi + pitch/yaw bilan qaraydi
      var camDist=5, camHeight=2.6;
      S.cam.position.x=S.player.position.x - Math.sin(S.yaw)*camDist*Math.cos(S.pitch);
      S.cam.position.y=S.player.position.y + camHeight + Math.sin(S.pitch)*camDist*0.5;
      S.cam.position.z=S.player.position.z - Math.cos(S.yaw)*camDist*Math.cos(S.pitch);
      S.cam.lookAt(
        S.player.position.x + Math.sin(S.yaw)*2,
        S.player.position.y + 1.4 + Math.sin(S.pitch)*1.5,
        S.player.position.z + Math.cos(S.yaw)*2
      );

      S.ren.render(S.scene,S.cam);
    }
    loop();

    window.addEventListener('resize',function(){ var w=stage.clientWidth,h=stage.clientHeight; S.cam.aspect=w/h; S.cam.updateProjectionMatrix(); S.ren.setSize(w,h); });
  }

  // View '3d' ga o'tganda ishga tushirish
  window.addEventListener('kb3d-open', init);
})();
