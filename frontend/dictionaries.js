/* ===== LUG'ATLAR MODULI (admin) — self-contained ===== */
(function(){
  if (window.__DICT__) return; window.__DICT__ = true;
  var NAVY="#0F172A", GOLD="#A8863D";
  var D = { tab:"udk", q:"", rows:[], open:{} };

  var css = document.createElement("style");
  css.textContent = `
  .dct-wrap{display:grid;grid-template-columns:260px 1fr;gap:20px}
  @media(max-width:900px){.dct-wrap{grid-template-columns:1fr}}
  .dct-side{background:${NAVY};border:1px solid rgba(168,134,61,.3);border-radius:18px;padding:14px;height:fit-content;position:sticky;top:90px}
  .dct-side h4{color:${GOLD};font-size:11px;letter-spacing:.12em;text-transform:uppercase;margin:4px 0 12px;font-weight:800}
  .dct-tab{display:flex;align-items:center;justify-content:space-between;width:100%;padding:11px 13px;border-radius:12px;border:none;background:transparent;color:#cbd5e1;font-weight:600;font-size:13px;cursor:pointer;margin-bottom:3px;transition:all .2s}
  .dct-tab:hover{background:rgba(168,134,61,.14);color:#fff}
  .dct-tab.on{background:linear-gradient(135deg,${GOLD},#8a6d2f);color:#0F172A;font-weight:800}
  .dct-badge{background:rgba(255,255,255,.14);border-radius:999px;padding:2px 9px;font-size:11px;font-weight:800}
  .dct-tab.on .dct-badge{background:rgba(15,23,42,.25)}
  .dct-main{background:#fff;border:1px solid #e2e8f0;border-radius:20px;padding:22px;min-height:420px}
  .dct-add{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px}
  .dct-add input,.dct-add select{padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:12px;font-size:13px;outline:none}
  .dct-add input:focus{border-color:${GOLD}}
  .dct-add button{padding:10px 20px;border-radius:999px;border:none;background:${GOLD};color:#fff;font-weight:800;cursor:pointer;font-size:13px}
  .dct-add button:hover{background:#8a6d2f}
  .dct-row{display:flex;align-items:center;gap:12px;padding:11px 12px;border-bottom:1px solid #f1f5f9;border-radius:10px;transition:background .15s}
  .dct-row:hover{background:#f8fafc}
  .dct-code{font-family:ui-monospace,monospace;font-weight:800;font-size:12px;background:${NAVY};color:${GOLD};padding:4px 10px;border-radius:8px;white-space:nowrap}
  .dct-code.res{background:#94a3b8;color:#fff}
  .dct-name{flex:1;font-size:13px;color:#16304b;font-weight:600}
  .dct-name small{display:block;color:#94a3b8;font-weight:400;font-size:11px}
  .dct-act{border:none;background:transparent;cursor:pointer;font-size:15px;padding:4px 7px;border-radius:8px}
  .dct-act:hover{background:#eef2f6}
  .dct-exp{cursor:pointer;color:${GOLD};font-weight:800;font-size:12px;border:none;background:transparent}
  .dct-kid{margin-left:26px;border-left:2px solid rgba(168,134,61,.25);padding-left:8px}
  .dct-res-pill{font-size:10px;font-weight:800;background:#fef3c7;color:#92400e;padding:3px 8px;border-radius:999px}
  .dct-confirm{position:fixed;inset:0;background:rgba(15,23,42,.6);z-index:9999;display:flex;align-items:center;justify-content:center}
  .dct-confirm>div{background:#fff;border-radius:20px;padding:26px;max-width:380px;text-align:center}
  `;
  document.head.appendChild(css);

  function api(path, opts){
    opts = opts || {};
    opts.headers = Object.assign({"Content-Type":"application/json","Authorization":"Bearer "+(state.token||"")}, opts.headers||{});
    return fetch(API_BASE + "/dictionaries/" + path, opts).then(r => r.status===204 ? {} : r.json().then(j => { if(!r.ok) throw new Error(j.detail||r.status); return j; }));
  }
  function esc(s){ return String(s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;"); }

  var TABS = [
    {k:"udk", l:"📚 UDK"}, {k:"faculties", l:"🏛️ Fakultetlar"}, {k:"directions", l:"🎓 Yo'nalishlar"},
    {k:"languages", l:"🌐 Tillar"}, {k:"nationalities", l:"👥 Millatlar"}, {k:"age_groups", l:"🎂 Yosh guruhlari"}
  ];

  function ensureSection(){
    if (document.getElementById("view-dictionaries")) return;
    var sec = document.createElement("section");
    sec.id = "view-dictionaries"; sec.className = "hidden flex-1 max-w-[1380px] w-full mx-auto px-4 sm:px-6 lg:px-8 py-8";
    sec.innerHTML = '<div class="dct-wrap"><aside class="dct-side" id="dct-side"><h4>Lug\'atlar</h4></aside><div class="dct-main" id="dct-main"></div></div>';
    var adm = document.getElementById("view-admin");
    (adm && adm.parentNode ? adm.parentNode : document.body).insertBefore(sec, adm ? adm.nextSibling : null);
  }

  function side(){
    var el = document.getElementById("dct-side");
    el.innerHTML = '<h4>Lug\'atlar</h4>' + TABS.map(function(t){
      return '<button class="dct-tab '+(D.tab===t.k?"on":"")+'" onclick="DICT.openTab(\''+t.k+'\')">'+t.l+' <span class="dct-badge" id="dct-c-'+t.k+'">…</span></button>';
    }).join("");
  }

  function loadCounts(){ api("counts").then(function(c){
    for (var k in c){ var b=document.getElementById("dct-c-"+k); if(b) b.textContent=c[k]; }
  }).catch(function(){}); }

  window.DICT = {
    openTab: function(t){ D.tab=t; D.q=""; side(); render(); },
    search: function(v){ D.q=v; render(); },
    toggle: function(code){ D.open[code]=!D.open[code]; render(); },
    add: function(){
      var codeEl=document.getElementById("dct-code"), nameEl=document.getElementById("dct-name-in"), parEl=document.getElementById("dct-parent");
      var name=nameEl.value.trim(); if(!name){ showToast("Nomni kiriting","error"); return; }
      if (D.tab==="udk"){
        var code=(codeEl.value.trim()); if(!code){ showToast("Kodni kiriting","error"); return; }
        api("udk",{method:"POST",body:JSON.stringify({code:code,name_uz_cyrl:name,name_uz_latn:name,parent_code:parEl&&parEl.value?parEl.value:null})})
          .then(function(){ showToast("✓ '"+code+"' qo'shildi","success"); nameEl.value=""; codeEl.value=""; load(); loadCounts(); })
          .catch(function(e){ showToast(e.message,"error"); });
      } else {
        var body={name:name};
        if (D.tab==="faculties"||D.tab==="directions") body.code=codeEl.value.trim();
        if (D.tab==="directions") body.faculty_id=parseInt(parEl.value)||null;
        if (D.tab==="languages"||D.tab==="nationalities"||D.tab==="age_groups") body.udk_code=parEl&&parEl.value?parEl.value:null;
        api(D.tab,{method:"POST",body:JSON.stringify(body)})
          .then(function(){ showToast("✓ Qo'shildi","success"); nameEl.value=""; load(); loadCounts(); })
          .catch(function(e){ showToast(e.message,"error"); });
      }
    },
    edit: function(id){
      var r = D.rows.find(function(x){return x.id===id;}); if(!r) return;
      var nm = prompt("Yangi nom:", r.name_uz_cyrl||r.name); if(!nm) return;
      if (D.tab==="udk") api("udk/"+id,{method:"PUT",body:JSON.stringify({code:r.code,name_uz_cyrl:nm,name_uz_latn:nm,parent_code:r.parent_code})})
        .then(function(){ showToast("✓ Saqlandi","success"); load(); });
      else api(D.tab+"/"+id,{method:"PUT",body:JSON.stringify({name:nm,code:r.code,udk_code:r.udk_code,faculty_id:r.faculty_id,min_age:r.min_age,max_age:r.max_age})})
        .then(function(){ showToast("✓ Saqlandi","success"); load(); });
    },
    del: function(id, label){
      var ov=document.createElement("div"); ov.className="dct-confirm";
      ov.innerHTML='<div><p style="font-weight:800;color:#16304b;margin-bottom:14px">O\'chirilsinmi?<br><span style="font-weight:400;font-size:13px;color:#64748b">'+esc(label)+'</span></p><button class="dct-act" style="background:#e2e8f0" onclick="this.closest(\'.dct-confirm\').remove()">Bekor</button> <button class="dct-act" style="background:#dc2626;color:#fff" id="dct-yes">✓ O\'chirish</button></div>';
      document.body.appendChild(ov);
      ov.querySelector("#dct-yes").onclick=function(){ ov.remove();
        api((D.tab==="udk"?"udk/":D.tab+"/")+id,{method:"DELETE"}).then(function(){ showToast("✓ O'chirildi","success"); load(); loadCounts(); })
        .catch(function(e){ showToast("🚫 "+e.message,"error"); });
      };
    }
  };

  function load(){
    var path = D.tab==="udk" ? ("udk?search="+encodeURIComponent(D.q)) : (D.tab+"?search="+encodeURIComponent(D.q));
    api(path).then(function(rows){ D.rows=rows; paint(); }).catch(function(e){
      document.getElementById("dct-main").innerHTML='<p style="color:#dc2626">⚠ '+esc(e.message)+'</p>';
    });
  }

  function addPanel(){
    var isUdk=D.tab==="udk";
    var sel="";
    if (isUdk) sel='<select id="dct-parent"><option value="">Ota-sinf (ixtiyoriy)</option>'+D.rows.filter(function(r){return /^[0-9]$/.test(r.code)&&!r.is_reserved;}).map(function(r){return '<option value="'+esc(r.code)+'">['+esc(r.code)+'] '+esc(r.name_uz_latn||r.name_uz_cyrl)+'</option>';}).join("")+'</select>';
    if (D.tab==="languages"||D.tab==="nationalities"||D.tab==="age_groups") sel='<select id="dct-parent"><option value="">UDK kod (ixtiyoriy)</option>'+D.udkAux.map(function(r){return '<option value="'+esc(r.code)+'">'+esc(r.code)+'</option>';}).join("")+'</select>';
    if (D.tab==="directions") sel='<select id="dct-parent"><option value="">Fakultet</option>'+D.facOpts.map(function(f){return '<option value="'+f.id+'">'+esc(f.name)+'</option>';}).join("")+'</select>';
    return '<div class="dct-add">'+
      (isUdk||D.tab==="faculties"||D.tab==="directions"?'<input id="dct-code" placeholder="Raqam / Kod (masalan: 004, =512.133)" style="width:200px">':'')+
      '<input id="dct-name-in" placeholder="Yangi UDK nomi..." style="flex:1;min-width:200px">'+sel+
      '<button onclick="DICT.add()">+ Qo\'shish</button></div>';
  }

  function rowHtml(r, depth){
    var code=r.code||"", nm=r.name_uz_cyrl||r.name||"", latn=r.name_uz_latn||"";
    var isMain=/^[0-9]$/.test(code)&&D.tab==="udk";
    var exp=isMain?'<button class="dct-exp" onclick="DICT.toggle(\''+esc(code)+'\')">'+(D.open[code]?"▾":"▸")+'</button>':"";
    var res=r.is_reserved?'<span class="dct-res-pill">REZERV</span>':"";
    var acts=r.is_reserved?"":'<button class="dct-act" onclick="DICT.edit('+r.id+')" title="Tahrirlash">✏️</button>'+(D.tab==="udk"?"":'<button class="dct-act" onclick="DICT.del('+r.id+',\''+esc(nm)+'\')" title="O\'chirish">🗑️</button>');
    var out='<div class="dct-row" style="padding-left:'+(depth*22+12)+'px"><span class="dct-code '+(r.is_reserved?"res":"")+'">['+esc(code)+']</span>'+exp+'<div class="dct-name">'+esc(nm)+(latn&&latn!==nm?'<small>'+esc(latn)+'</small>':"")+res+'</div>'+acts+'</div>';
    if (D.open[code]) {
      api("udk?parent="+encodeURIComponent(code)).then(function(kids){
        var box=document.getElementById("kids-"+code);
        if(box) box.innerHTML=kids.map(function(k){return rowHtml(k,depth+1);}).join("")||'<div style="padding-left:'+(depth*22+40)+'px;color:#94a3b8;font-size:12px;padding:6px">Ichida sinf yo\'q — parser orqali yuklang</div>';
      });
      out+='<div id="kids-'+esc(code)+'" class="dct-kid"><div style="padding:8px;color:#94a3b8;font-size:12px">Yuklanmoqda…</div></div>';
    }
    return out;
  }

  function paint(){
    var m=document.getElementById("dct-main");
    var label=TABS.find(function(t){return t.k===D.tab;}).l;
    m.innerHTML='<h3 style="font-weight:800;color:#16304b;margin-bottom:14px">'+label+'</h3>'+addPanel()+
      '<input placeholder="🔍 Kod yoki nom bo\'yicha qidirish..." oninput="DICT.search(this.value)" style="width:100%;padding:11px 16px;border:1.5px solid #e2e8f0;border-radius:14px;margin-bottom:12px;outline:none;font-size:13px">'+
      '<div>'+ (D.rows.length?D.rows.map(function(r){return rowHtml(r,0);}).join(""):'<p style="color:#94a3b8;font-size:13px;padding:20px;text-align:center">Ma\'lumot yo\'q. Yuqoridan qo\'shing yoki parser\'ni ishga tushiring.</p>')+'</div>';
    // yordamchi select'lar uchun
    if (D.tab==="languages"||D.tab==="nationalities"||D.tab==="age_groups"){
      api("udk?search=").then(function(){ /* select addPanel ichida — qayta bo'yash shart emas */ });
    }
  }

  function preloadAux(){
    api("udk?limit=2000").then(function(all){ D.udkAux=all.filter(function(r){return /^(=|\(|-|")/.test(r.code);}); });
    api("faculties").then(function(f){ D.facOpts=f; });
  }

  function openDictionaries(){
    ensureSection(); side(); loadCounts(); preloadAux(); load();
    ["view-home","hero-section","view-catalog","view-cabinet","view-admin","view-3d"].forEach(function(id){
      var e=document.getElementById(id); if(e) e.classList.add("hidden");
    });
    document.getElementById("view-dictionaries").classList.remove("hidden");
    window.scrollTo({top:0,behavior:"smooth"});
  }

  function mount(){
    // admin sidebar'ga "Lug'atlar" qo'shish (yoki floating tugma)
    var menu=document.querySelector("#view-admin .kb-side-menu");
    if(menu){
      var li=document.createElement("li");
      li.innerHTML='<button type="button" onclick="DICT.open()"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25"/></svg>Lug\'atlar (UDK)</button>';
      menu.appendChild(li);
    } else {
      var fb=document.createElement("button");
      fb.textContent="📚 Lug'atlar"; fb.style.cssText="position:fixed;bottom:80px;right:16px;z-index:9000;padding:12px 20px;border-radius:999px;background:"+GOLD+";color:#fff;font-weight:800;border:none;cursor:pointer;box-shadow:0 10px 24px -8px rgba(0,0,0,.4)";
      fb.onclick=openDictionaries; document.body.appendChild(fb);
    }
  }
  window.DICT.open = openDictionaries;
  if(document.readyState!=="loading") mount(); else document.addEventListener("DOMContentLoaded", mount);
})();
