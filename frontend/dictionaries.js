/* ===== LUG'ATLAR MODULI (Admin Panel) ===== */
(function() {
  if (window.__DICT__) return;
  window.__DICT__ = true;

  const NAVY = '#0F172A', GOLD = '#A8863D';
  let currentTab = 'udk';
  let currentData = [];
  let searchQuery = '';

  const css = document.createElement('style');
  css.textContent = `
    .dct-wrap { display: grid; grid-template-columns: 240px 1fr; gap: 20px; }
    @media(max-width: 900px) { .dct-wrap { grid-template-columns: 1fr; } }
    .dct-side { background: ${NAVY}; border: 1px solid rgba(168,134,61,.3); border-radius: 18px; padding: 14px; height: fit-content; position: sticky; top: 90px; }
    .dct-side h4 { color: ${GOLD}; font-size: 11px; letter-spacing: .12em; text-transform: uppercase; margin: 4px 0 12px; font-weight: 800; }
    .dct-tab { display: flex; align-items: center; justify-content: space-between; width: 100%; padding: 11px 13px; border-radius: 12px; border: none; background: transparent; color: #cbd5e1; font-weight: 600; font-size: 13px; cursor: pointer; margin-bottom: 3px; transition: all .2s; text-align: left; }
    .dct-tab:hover { background: rgba(168,134,61,.14); color: #fff; }
    .dct-tab.on { background: linear-gradient(135deg, ${GOLD}, #8a6d2f); color: #0F172A; font-weight: 800; }
    .dct-badge { background: rgba(255,255,255,.14); border-radius: 999px; padding: 2px 9px; font-size: 11px; font-weight: 800; }
    .dct-tab.on .dct-badge { background: rgba(15,23,42,.25); }
    .dct-main { background: #fff; border: 1px solid #e2e8f0; border-radius: 20px; padding: 22px; min-height: 420px; }
    .dct-add { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 14px; }
    .dct-add input { padding: 10px 14px; border: 1.5px solid #e2e8f0; border-radius: 12px; font-size: 13px; outline: none; }
    .dct-add input:focus { border-color: ${GOLD}; }
    .dct-add button { padding: 10px 20px; border-radius: 999px; border: none; background: ${GOLD}; color: #fff; font-weight: 800; cursor: pointer; font-size: 13px; }
    .dct-add button:hover { background: #8a6d2f; }
    .dct-row { display: flex; align-items: center; gap: 12px; padding: 11px 12px; border-bottom: 1px solid #f1f5f9; border-radius: 10px; transition: background .15s; }
    .dct-row:hover { background: #f8fafc; }
    .dct-code { font-family: ui-monospace, monospace; font-weight: 800; font-size: 12px; background: ${NAVY}; color: ${GOLD}; padding: 4px 10px; border-radius: 8px; white-space: nowrap; }
    .dct-code.res { background: #94a3b8; color: #fff; }
    .dct-name { flex: 1; font-size: 13px; color: #16304b; font-weight: 600; }
    .dct-name small { display: block; color: #94a3b8; font-weight: 400; font-size: 11px; }
    .dct-act { border: none; background: transparent; cursor: pointer; font-size: 15px; padding: 4px 7px; border-radius: 8px; }
    .dct-act:hover { background: #eef2f6; }
    .dct-res-pill { font-size: 10px; font-weight: 800; background: #fef3c7; color: #92400e; padding: 3px 8px; border-radius: 999px; }
  `;
  document.head.appendChild(css);

  async function api(path, opts = {}) {
    opts.headers = Object.assign({
      'Content-Type': 'application/json',
      'Authorization': 'Bearer ' + (state.token || '')
    }, opts.headers || {});
    const resp = await fetch(API_BASE + '/dictionaries/' + path, opts);
    if (!resp.ok) {
      const err = await resp.json().catch(() => ({ detail: resp.status }));
      throw new Error(err.detail || resp.status);
    }
    if (resp.status === 204) return {};
    return resp.json();
  }

  function esc(s) { return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }

  const TABS = [
    { k: 'udk', l: '📚 UDK' },
    { k: 'faculties', l: '🏛️ Fakultetlar' },
    { k: 'directions', l: '🎓 Yo\'nalishlar' },
    { k: 'languages', l: '🌐 Tillar' },
    { k: 'nationalities', l: '👥 Millatlar' },
    { k: 'age_groups', l: '🎂 Yosh guruhlari' }
  ];

  function mount() {
    const menu = document.querySelector('#view-admin .kb-side-menu');
    if (menu) {
      const li = document.createElement('li');
      li.innerHTML = '<button type="button" onclick="DICT.open()"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25"/></svg>Lug\'atlar (UDK)</button>';
      menu.appendChild(li);
    }
  }

  function openDictionaries() {
    let sec = document.getElementById('view-dictionaries');
    if (!sec) {
      sec = document.createElement('section');
      sec.id = 'view-dictionaries';
      sec.className = 'hidden flex-1 max-w-[1380px] w-full mx-auto px-4 sm:px-6 lg:px-8 py-8';
      sec.innerHTML = '<div class="dct-wrap"><aside class="dct-side" id="dct-side"><h4>Lug\'atlar</h4></aside><div class="dct-main" id="dct-main"></div></div>';
      const adm = document.getElementById('view-admin');
      (adm && adm.parentNode ? adm.parentNode : document.body).insertBefore(sec, adm ? adm.nextSibling : null);
    }
    ['view-home', 'hero-section', 'view-catalog', 'view-cabinet', 'view-admin', 'view-3d'].forEach(id => {
      const e = document.getElementById(id);
      if (e) e.classList.add('hidden');
    });
    sec.classList.remove('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' });
    renderSide();
    loadCounts();
    loadTab();
  }

  function renderSide() {
    const el = document.getElementById('dct-side');
    el.innerHTML = '<h4>Lug\'atlar</h4>' + TABS.map(t =>
      '<button class="dct-tab ' + (currentTab === t.k ? 'on' : '') + '" onclick="DICT.switchTab(\'' + t.k + '\')">' + t.l + ' <span class="dct-badge" id="dct-c-' + t.k + '">…</span></button>'
    ).join('');
  }

  async function loadCounts() {
    try {
      const c = await api('counts');
      for (const k in c) {
        const b = document.getElementById('dct-c-' + k);
        if (b) b.textContent = c[k];
      }
    } catch (e) { console.error('Counts error:', e); }
  }

  async function loadTab() {
    const path = currentTab === 'udk'
      ? 'udk?search=' + encodeURIComponent(searchQuery)
      : currentTab + '?search=' + encodeURIComponent(searchQuery);
    try {
      currentData = await api(path);
      renderMain();
    } catch (e) {
      document.getElementById('dct-main').innerHTML = '<p style="color:#dc2626">⚠ ' + esc(e.message) + '</p>';
    }
  }

  function renderMain() {
    const m = document.getElementById('dct-main');
    const tab = TABS.find(t => t.k === currentTab);
    const isUdk = currentTab === 'udk';

    let addHtml = '<div class="dct-add">';
    if (isUdk || currentTab === 'faculties' || currentTab === 'directions') {
      addHtml += '<input id="dct-code" placeholder="Raqam / Kod (masalan: 004, =512.133)" style="width:200px">';
    }
    addHtml += '<input id="dct-name-in" placeholder="Yangi ' + tab.l + ' nomi..." style="flex:1;min-width:200px">';
    addHtml += '<button onclick="DICT.add()">+ Qo\'shish</button></div>';

    let rowsHtml = '';
    if (currentData.length === 0) {
      rowsHtml = '<p style="color:#94a3b8;font-size:13px;padding:20px;text-align:center">Ma\'lumot yo\'q. Yuqoridan qo\'shing.</p>';
    } else {
      rowsHtml = currentData.map(r => {
        const code = r.code || '';
        const name = r.name_uz_cyrl || r.name || '';
        const latn = r.name_uz_latn || '';
        const isRes = r.is_reserved;
        const resPill = isRes ? '<span class="dct-res-pill">REZERV</span>' : '';
        const acts = isRes ? '' : '<button class="dct-act" onclick="DICT.edit(' + r.id + ')" title="Tahrirlash">✏️</button><button class="dct-act" onclick="DICT.del(' + r.id + ',\'' + esc(name) + '\')" title="O\'chirish">🗑️</button>';
        return '<div class="dct-row"><span class="dct-code ' + (isRes ? 'res' : '') + '">[' + esc(code) + ']</span><div class="dct-name">' + esc(name) + (latn && latn !== name ? '<small>' + esc(latn) + '</small>' : '') + resPill + '</div>' + acts + '</div>';
      }).join('');
    }

    m.innerHTML = '<h3 style="font-weight:800;color:#16304b;margin-bottom:14px">' + tab.l + '</h3>' + addHtml + '<input placeholder="🔍 Kod yoki nom bo\'yicha qidirish..." oninput="DICT.search(this.value)" style="width:100%;padding:11px 16px;border:1.5px solid #e2e8f0;border-radius:14px;margin-bottom:12px;outline:none;font-size:13px"><div>' + rowsHtml + '</div>';
  }

  window.DICT = {
    open: openDictionaries,
    switchTab: (t) => { currentTab = t; searchQuery = ''; renderSide(); loadTab(); },
    search: (v) => { searchQuery = v; loadTab(); },
    async add() {
      const codeEl = document.getElementById('dct-code');
      const nameEl = document.getElementById('dct-name-in');
      const name = nameEl.value.trim();
      if (!name) { alert('Nomni kiriting'); return; }
      try {
        if (currentTab === 'udk') {
          const code = codeEl.value.trim();
          if (!code) { alert('Kodni kiriting'); return; }
          await api('udk', { method: 'POST', body: JSON.stringify({ code, name_uz_cyrl: name, name_uz_latn: name }) });
          alert('✓ \'' + code + '\' qo\'shildi');
        } else {
          const body = { name };
          if (currentTab === 'faculties' || currentTab === 'directions') body.code = codeEl.value.trim();
          await api(currentTab, { method: 'POST', body: JSON.stringify(body) });
          alert('✓ Qo\'shildi');
        }
        nameEl.value = '';
        if (codeEl) codeEl.value = '';
        loadTab();
        loadCounts();
      } catch (e) { alert('🚫 ' + e.message); }
    },
    edit(id) {
      const r = currentData.find(x => x.id === id);
      if (!r) return;
      const nm = prompt('Yangi nom:', r.name_uz_cyrl || r.name);
      if (!nm) return;
      api(currentTab === 'udk' ? 'udk/' + id : currentTab + '/' + id, {
        method: 'PUT',
        body: JSON.stringify(currentTab === 'udk' ? { code: r.code, name_uz_cyrl: nm, name_uz_latn: nm } : { name: nm })
      }).then(() => { alert('✓ Saqlandi'); loadTab(); }).catch(e => alert('🚫 ' + e.message));
    },
    del(id, label) {
      if (!confirm('O\'chirilsinmi?\n' + label)) return;
      api((currentTab === 'udk' ? 'udk/' : currentTab + '/') + id, { method: 'DELETE' })
        .then(() => { alert('✓ O\'chirildi'); loadTab(); loadCounts(); })
        .catch(e => alert('🚫 ' + e.message));
    }
  };

  if (document.readyState !== 'loading') mount();
  else document.addEventListener('DOMContentLoaded', mount);
})();
