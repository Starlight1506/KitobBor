from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. CSS qo'shish =====
if "kb-sidebar" not in c.split("</style>")[0]:
    css = '''
/* ===== PREMIUM SIDEBAR PANEL (admin + cabinet) ===== */
.kb-dash{display:grid;grid-template-columns:1fr 300px;gap:24px;align-items:start}
@media(max-width:1024px){.kb-dash{grid-template-columns:1fr}}
.kb-sidebar{position:sticky;top:84px;background:linear-gradient(185deg,#16304b 0%,#0f2236 60%,#0a1828 100%);border:1px solid rgba(201,168,91,.3);border-radius:24px;padding:22px 16px;color:#f1f5f9;box-shadow:0 20px 44px -16px rgba(15,34,54,.5)}
.kb-sidebar-logo{display:flex;flex-direction:column;align-items:center;gap:8px;padding-bottom:16px;border-bottom:1px solid rgba(201,168,91,.2)}
.kb-sidebar-logo img{width:74px;height:74px;border-radius:50%;object-fit:cover;border:2px solid rgba(212,180,106,.6)}
.kb-sidebar-logo span{font-size:10px;font-weight:800;letter-spacing:.18em;color:#d4b46a;text-transform:uppercase}
.kb-sidebar-user{display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.06);border:1px solid rgba(201,168,91,.25);border-radius:16px;padding:12px;margin:16px 0}
.kb-sidebar-user .kb-avatar{width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#b89444,#96762f);color:#0f172a;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:14px;flex-shrink:0}
.kb-sidebar-user b{display:block;font-size:13px;color:#f5f1e7;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kb-sidebar-user small{display:block;font-size:10px;color:#94a3b8;margin-top:2px}
.kb-side-menu{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:4px}
.kb-side-menu li button{width:100%;display:flex;align-items:center;gap:11px;padding:11px 13px;border-radius:12px;background:transparent;border:none;color:#cbd5e1;font-size:13px;font-weight:600;cursor:pointer;transition:all .2s;text-align:left}
.kb-side-menu li button:hover{background:rgba(201,168,91,.14);color:#f5f1e7}
.kb-side-menu li button.active{background:linear-gradient(135deg,rgba(184,148,68,.9),rgba(150,118,47,.9));color:#0f172a;font-weight:800}
.kb-side-menu li button svg{width:18px;height:18px;flex-shrink:0}
.kb-side-logout{margin-top:14px;padding-top:14px;border-top:1px solid rgba(201,168,91,.2)}
.kb-side-logout button{width:100%;display:flex;align-items:center;gap:10px;padding:11px 13px;border-radius:12px;background:rgba(239,68,68,.12);border:1px solid rgba(239,68,68,.3);color:#fda4af;font-size:13px;font-weight:700;cursor:pointer;transition:all .2s}
.kb-side-logout button:hover{background:rgba(239,68,68,.25);color:#fff}
.kb-welcome h2{font-weight:800;font-size:26px;color:#16304b;letter-spacing:-.02em}
.kb-welcome p{font-size:13px;color:#64748b;margin-top:4px}
.kb-kpi-card{background:#fff;border:1px solid #e8edf3;border-radius:20px;padding:20px;position:relative;overflow:hidden;transition:all .3s cubic-bezier(.22,1,.36,1);box-shadow:0 4px 16px -8px rgba(22,48,75,.1)}
.kb-kpi-card:hover{transform:translateY(-5px);box-shadow:0 18px 34px -12px rgba(22,48,75,.2);border-color:rgba(184,148,68,.4)}
.kb-kpi-card .kb-kpi-ic{position:absolute;top:18px;right:18px;width:38px;height:38px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--tint,#eef2f6);color:var(--accent,#16304b)}
.kb-kpi-card .kb-kpi-lb{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#94a3b8}
.kb-kpi-card .kb-kpi-vl{font-size:30px;font-weight:800;color:#16304b;margin:8px 0 4px;line-height:1}
.kb-kpi-card .kb-kpi-ft{font-size:11px;color:#64748b}
.kb-kpi-card .kb-kpi-ft .up{color:#10b981;font-weight:800}
.kb-panel{background:#fff;border:1px solid #e8edf3;border-radius:22px;box-shadow:0 4px 18px -8px rgba(22,48,75,.08);overflow:hidden}
.kb-panel-head{padding:18px 22px;border-bottom:1px solid #eef2f6;font-weight:800;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#16304b}
.kb-term-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:14px 22px;border-bottom:1px solid #f4f7fa}
.kb-term-row:last-child{border-bottom:none}
.kb-term-row b{font-size:13px;color:#16304b;display:block}
.kb-term-row small{font-size:11px;color:#94a3b8}
.kb-pill{font-size:10px;font-weight:800;padding:4px 10px;border-radius:999px;white-space:nowrap}
.kb-pill.ok{background:#ecfdf5;color:#065f46}
.kb-pill.warn{background:#fff7ed;color:#9a3412}
.kb-pill.info{background:#eff6ff;color:#1e40af}
.kb-dot{width:8px;height:8px;border-radius:50%;background:#10b981;box-shadow:0 0 0 3px rgba(16,185,129,.18)}
.kb-donut-wrap{display:flex;align-items:center;gap:18px;padding:20px 22px}
.kb-chart{width:100%;height:90px}
/* admin/cabinet jadval yangi ko'rinishi */
#view-admin table,#view-cabinet table{width:100%;border-collapse:separate;border-spacing:0}
#view-admin thead th,#view-cabinet thead th{background:#f8fafc;font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#64748b;padding:14px 18px;text-align:left;border-bottom:1px solid #e8edf3}
#view-admin tbody td,#view-cabinet tbody td{padding:15px 18px;border-bottom:1px solid #f4f7fa;color:#16304b;font-size:13px}
#view-admin tbody tr:hover,#view-cabinet tbody tr:hover{background:#f9fbfd}
.kb-avatar-sm{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#16304b,#23476d);color:#d4b46a;font-weight:800;font-size:12px;display:inline-flex;align-items:center;justify-content:center;margin-right:10px;vertical-align:middle}
.kb-mini-book{width:34px;height:46px;border-radius:4px;background:linear-gradient(135deg,#16304b,#0f2236);border:1px solid rgba(212,180,106,.5);display:inline-flex;align-items:center;justify-content:center;margin-right:10px;vertical-align:middle;font-size:8px;color:#d4b46a;font-weight:800;padding:2px;text-align:center;overflow:hidden}
[data-theme="dark"] .kb-kpi-card,[data-theme="dark"] .kb-panel{background:#1e293b;border-color:rgba(201,168,91,.22)}
[data-theme="dark"] .kb-kpi-card .kb-kpi-vl,[data-theme="dark"] .kb-panel-head{color:#f1f5f9}
[data-theme="dark"] .kb-welcome h2{color:#f1f5f9}
[data-theme="dark"] #view-admin thead th,[data-theme="dark"] #view-cabinet thead th{background:#0f172a;color:#94a3b8;border-color:rgba(201,168,91,.2)}
[data-theme="dark"] #view-admin tbody td,[data-theme="dark"] #view-cabinet tbody td{color:#e2e8f0;border-color:rgba(201,168,91,.12)}
[data-theme="dark"] #view-admin tbody tr:hover,[data-theme="dark"] #view-cabinet tbody tr:hover{background:rgba(184,148,68,.06)}
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("✓ Premium sidebar CSS qo'shildi")
else:
    done.append("ℹ CSS allaqachon bor")

# ===== 2. view-admin ni almashtirish =====
a_start = c.find('<section id="view-admin"')
if a_start != -1:
    a_end = c.find('</section>', a_start) + len('</section>')
    new_admin = '''<section id="view-admin" class="hidden flex-1 max-w-[1380px] w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">
<div class="kb-dash">
<div class="space-y-6 min-w-0">
<div class="kb-welcome">
<h2>Xush kelibsiz, <span id="admin-welcome-name">Kutubxonachi</span>! (Admin)</h2>
<p>Kitobbor NFC va smart-kutubxona tizimini boshqarish va monitoring paneli</p>
</div>
<div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
<div class="kb-kpi-card" style="--accent:#16304b;--tint:#eef2f6"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19.128a9.38 9.38 0 002.625.372 9.337 9.337 0 004.121-.952 4.125 4.125 0 00-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 018.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0111.964-3.07M12 6.375a3.375 3.375 0 11-6.75 0 3.375 3.375 0 016.75 0zm8.25 2.25a2.625 2.625 0 11-5.25 0 2.625 2.625 0 015.25 0z"/></svg></div><div class="kb-kpi-lb">Jami kitoblar</div><div class="kb-kpi-vl" id="kpi-total">0</div><div class="kb-kpi-ft">Elektron katalog fondi</div></div>
<div class="kb-kpi-card" style="--accent:#10b981;--tint:#ecfdf5"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75L11.25 15 15 9.75M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg></div><div class="kb-kpi-lb">Mavjud</div><div class="kb-kpi-vl" id="kpi-available">0</div><div class="kb-kpi-ft">Bron qilishga tayyor</div></div>
<div class="kb-kpi-card" style="--accent:#b89444;--tint:#f8f3e6"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 11-18 0 9 9 0 0118 0z"/></svg></div><div class="kb-kpi-lb">Bron qilingan</div><div class="kb-kpi-vl" id="kpi-reserved">0</div><div class="kb-kpi-ft">Talabalar qo'lida</div></div>
<div class="kb-kpi-card" style="--accent:#0ea5e9;--tint:#e0f2fe"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.288 15.038a5.25 5.25 0 017.424 0M5.106 11.856c3.807-3.808 9.98-3.808 13.788 0M1.924 8.674c5.565-5.565 14.587-5.565 20.152 0M12.53 18.22l-.53.53-.53-.53a.75.75 0 011.06 0z"/></svg></div><div class="kb-kpi-lb">NFC tasdiqlangan</div><div class="kb-kpi-vl" id="kpi-nfc">0</div><div class="kb-kpi-ft">Kontaktsiz topshirish</div></div>
</div>
<div class="kb-panel">
<div class="kb-panel-head flex items-center justify-between flex-wrap gap-3">So'nggi kitoblar va holat monitoringi
<input type="text" id="admin-search-input" oninput="renderAdminTable()" placeholder="Qidirish..." class="px-4 py-2 rounded-xl border border-slate-200 text-sm text-navy focus:border-gold focus:outline-none w-full sm:w-56"/></div>
<div class="overflow-x-auto"><table class="w-full text-left"><thead><tr><th>Kitob</th><th>Kategoriya</th><th>Joylashuv</th><th>Holat</th><th style="text-align:right">Mavjudlik</th></tr></thead><tbody id="admin-table-body"></tbody></table></div>
</div>
</div>
<aside class="kb-sidebar">
<div class="kb-sidebar-logo"><img src="assets/logo.jpg" alt="KitobBor"/><span>KitobBor · Smart Library</span></div>
<div class="kb-sidebar-user"><div class="kb-avatar">KA</div><div><b>Kutubxonachi Admin</b><small>ID: ADM-2024-001 · TATU</small></div></div>
<ul class="kb-side-menu">
<li><button type="button" class="active" onclick="switchView('admin')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.75 6A2.25 2.25 0 016 3.75h2.25A2.25 2.25 0 0110.5 6v2.25a2.25 2.25 0 01-2.25 2.25H6a2.25 2.25 0 01-2.25-2.25V6zM13.5 6a2.25 2.25 0 012.25-2.25H18A2.25 2.25 0 0120.25 6v2.25A2.25 2.25 0 0118 10.5h-2.25a2.25 2.25 0 01-2.25-2.25V6zM3.75 15.75A2.25 2.25 0 016 13.5h2.25a2.25 2.25 0 012.25 2.25V18a2.25 2.25 0 01-2.25 2.25H6a2.25 2.25 0 01-2.25-2.25v-2.25zM13.5 15.75a2.25 2.25 0 012.25-2.25H18a2.25 2.25 0 012.25 2.25V18A2.25 2.25 0 0118 20.25h-2.25a2.25 2.25 0 01-2.25-2.25v-2.25z"/></svg>Dashboard / Bosh sahifa</button></li>
<li><button type="button" onclick="switchView('catalog')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25"/></svg>Kitoblar fondi (Katalog)</button></li>
<li><button type="button" onclick="openAddBookModal()"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4.5v15m7.5-7.5h-15"/></svg>Yangi kitob qo'shish</button></li>
<li><button type="button" onclick="openNfcModal('pickup')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.288 15.038a5.25 5.25 0 017.424 0M5.106 11.856c3.807-3.808 9.98-3.808 13.788 0M1.924 8.674c5.565-5.565 14.587-5.565 20.152 0M12.53 18.22l-.53.53-.53-.53a.75.75 0 011.06 0z"/></svg>NFC Terminal & Olish</button></li>
<li><button type="button" onclick="showToast('Statistika bo\'limi tez orada','info')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3 13.125C3 12.504 3.504 12 4.125 12h2.25c.621 0 1.125.504 1.125 1.125v6.75C7.5 20.496 6.996 21 6.375 21h-2.25A1.125 1.125 0 013 19.875v-6.75zM9.75 8.625c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125v11.25c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 01-1.125-1.125V8.625zM16.5 4.125c0-.621.504-1.125 1.125-1.125h2.25C20.496 3 21 3.504 21 4.125v15.75c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 01-1.125-1.125V4.125z"/></svg>Statistika va hisobotlar</button></li>
</ul>
<div class="kb-panel" style="margin-top:16px"><div class="kb-panel-head">NFC terminallar holati</div>
<div class="kb-term-row"><div><b>Terminal #1 · Bosh kirish</b><small>412 scan bugun</small></div><div class="flex items-center gap-2"><span class="kb-pill ok">Faol</span><span class="kb-dot"></span></div></div>
<div class="kb-term-row"><div><b>Terminal #2 · Topshirish</b><small>316 scan</small></div><div class="flex items-center gap-2"><span class="kb-pill ok">Faol</span><span class="kb-dot"></span></div></div>
<div class="kb-term-row"><div><b>Terminal #3 · O'quv zali</b><small>240 scan</small></div><div class="flex items-center gap-2"><span class="kb-pill warn">Uyqu</span><span class="kb-dot" style="background:#f59e0b;box-shadow:0 0 0 3px rgba(245,158,11,.18)"></span></div></div>
</div>
<div class="kb-panel" style="margin-top:16px"><div class="kb-panel-head">Kutubxona yuklamasi</div>
<div class="kb-donut-wrap">
<svg width="86" height="86" viewBox="0 0 42 42"><circle cx="21" cy="21" r="15.9" fill="none" stroke="#e8edf3" stroke-width="5"/><circle cx="21" cy="21" r="15.9" fill="none" stroke="#16304b" stroke-width="5" stroke-dasharray="84 16" stroke-linecap="round" transform="rotate(-90 21 21)"/><text x="21" y="20" text-anchor="middle" font-size="7" font-weight="800" fill="#16304b">84%</text><text x="21" y="26" text-anchor="middle" font-size="3.4" fill="#94a3b8">NFC yuklama</text></svg>
<div style="font-size:11px;color:#64748b;line-height:1.7"><b style="color:#16304b">Bugun olganlar:</b> 184<br><b style="color:#16304b">Eng faol vaqt:</b> 14:00–18:00<br><svg class="kb-chart" viewBox="0 0 120 40" preserveAspectRatio="none"><polyline fill="none" stroke="#b89444" stroke-width="2" points="0,32 20,24 40,28 60,14 80,20 100,8 120,4"/></svg></div>
</div></div>
<div class="kb-side-logout"><button type="button" onclick="logout()"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0013.5 3h-6a2.25 2.25 0 00-2.25 2.25v13.5A2.25 2.25 0 007.5 21h6a2.25 2.25 0 002.25-2.25V15m3 0l3-3m0 0l-3-3m3 3H9"/></svg>Chiqish</button></div>
</aside>
</div>
</section>'''
    c = c[:a_start] + new_admin + c[a_end:]
    done.append("✓ view-admin premium dizaynga almashtirildi")
else:
    done.append("❌ view-admin topilmadi")

# ===== 3. view-cabinet ni almashtirish =====
b_start = c.find('<section id="view-cabinet"')
if b_start != -1:
    b_end = c.find('</section>', b_start) + len('</section>')
    new_cab = '''<section id="view-cabinet" class="hidden flex-1 max-w-[1380px] w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">
<div class="kb-dash">
<div class="space-y-6 min-w-0">
<div class="kb-welcome">
<h2>Xush kelibsiz, <span id="cabinet-fullname">Talaba</span>! (Talaba)</h2>
<p id="cabinet-subtitle">Kitobbor NFC va smart-kutubxona tizimi talaba shaxsiy sahifasi</p>
</div>
<div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
<div class="kb-kpi-card" style="--accent:#16304b;--tint:#eef2f6"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 7.5h3M3.75 9A2.25 2.25 0 016 6.75h12A2.25 2.25 0 0120.25 9v6a2.25 2.25 0 01-2.25 2.25H6A2.25 2.25 0 013.75 15V9z"/></svg></div><div class="kb-kpi-lb">Mening ijaralarim</div><div class="kb-kpi-vl" id="cab-kpi-loans">0 ta</div><div class="kb-kpi-ft">Joriy kitoblar</div></div>
<div class="kb-kpi-card" style="--accent:#b89444;--tint:#f8f3e6"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M17.593 3.322c1.1.128 1.907 1.077 1.907 2.185V21L12 17.25 4.5 21V5.507c0-1.108.807-2.057 1.907-2.185a48.507 48.507 0 0111.186 0z"/></svg></div><div class="kb-kpi-lb">Bron qilingan</div><div class="kb-kpi-vl" id="cabinet-res-count">0 ta</div><div class="kb-kpi-ft">Olishga tayyor</div></div>
<div class="kb-kpi-card" style="--accent:#10b981;--tint:#ecfdf5"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25"/></svg></div><div class="kb-kpi-lb">O'qilgan</div><div class="kb-kpi-vl" id="cab-kpi-read">0 ta</div><div class="kb-kpi-ft">Tarixdagi kitoblar</div></div>
<div class="kb-kpi-card" style="--accent:#0ea5e9;--tint:#e0f2fe"><div class="kb-kpi-ic"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.288 15.038a5.25 5.25 0 017.424 0M5.106 11.856c3.807-3.808 9.98-3.808 13.788 0M1.924 8.674c5.565-5.565 14.587-5.565 20.152 0M12.53 18.22l-.53.53-.53-.53a.75.75 0 011.06 0z"/></svg></div><div class="kb-kpi-lb">NFC karta</div><div class="kb-kpi-vl" style="font-size:15px" id="cabinet-nfc-uid">Faol (Onlayn)</div><div class="kb-kpi-ft">Kontaktsiz kirish</div></div>
</div>
<div class="kb-panel">
<div class="kb-panel-head">Mening ijaralagan va bron qilgan kitoblarim</div>
<div class="p-5 space-y-3" id="cabinet-res-list"></div>
</div>
<div id="cabinet-queue-section" class="hidden kb-panel">
<div class="kb-panel-head">📋 Navbatdagi kitoblarim <span id="cabinet-queue-count" class="kb-pill info ml-2">0 ta</span></div>
<div class="p-5 space-y-3" id="cabinet-queue-list"></div>
</div>
<div class="kb-panel">
<div class="kb-panel-head">📚 O'qish tarixim</div>
<div class="p-5 space-y-3" id="loans-history-list"></div>
</div>
<div class="grid md:grid-cols-2 gap-6">
<div class="kb-panel"><div class="kb-panel-head">👤 Profil ma'lumotlari</div><div class="p-5 space-y-3">
<input type="text" id="profile-fullname" placeholder="To'liq ism" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 text-sm outline-none focus:border-gold"/>
<input type="email" id="profile-email" placeholder="Email" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 text-sm outline-none focus:border-gold"/>
<input type="text" id="profile-student-id" placeholder="Talaba ID" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 text-sm outline-none focus:border-gold"/>
<input type="text" id="profile-username" disabled class="w-full px-4 py-2.5 rounded-xl border border-slate-200 bg-slate-50 text-sm text-slate-500 outline-none"/>
<button type="button" onclick="saveProfile()" class="w-full py-2.5 rounded-full bg-navy hover:bg-navy-dark text-white text-sm font-bold transition-colors">💾 Saqlash</button>
</div></div>
<div class="kb-panel"><div class="kb-panel-head">📡 NFC karta bog'lash</div><div class="p-5 space-y-3">
<label class="block text-xs font-bold uppercase text-navy/80">NFC UID</label>
<input type="text" id="profile-nfc-uid" placeholder="Masalan: 912F7716" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 text-sm font-mono outline-none focus:border-gold"/>
<button type="button" onclick="bindNFC()" class="w-full py-2.5 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-sm font-bold transition-colors">🔗 Biriktirish</button>
<label class="block text-xs font-bold uppercase text-navy/80 pt-2">Telegram Chat ID</label>
<input type="text" id="profile-telegram-chat" placeholder="@userinfobot dan oling" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 text-sm font-mono outline-none focus:border-gold"/>
<div class="flex gap-2"><button type="button" onclick="bindTelegram()" class="flex-1 py-2.5 rounded-full bg-blue-500 hover:bg-blue-600 text-white text-xs font-bold transition-colors">🔗 Ulash</button><button type="button" onclick="testTelegram()" class="flex-1 py-2.5 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors">📨 Test</button></div>
<span id="telegram-status" class="text-xs text-slate-500"></span>
</div></div>
</div>
</div>
<aside class="kb-sidebar">
<div class="kb-sidebar-logo"><img src="assets/logo.jpg" alt="KitobBor"/><span>KitobBor · Smart Library</span></div>
<div class="kb-sidebar-user"><div class="kb-avatar" id="cab-avatar">TD</div><div><b id="cab-name">Talaba</b><small id="cab-role">Talaba · TATU</small></div></div>
<ul class="kb-side-menu">
<li><button type="button" class="active" onclick="switchView('cabinet')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.75 6A2.25 2.25 0 016 3.75h2.25A2.25 2.25 0 0110.5 6v2.25a2.25 2.25 0 01-2.25 2.25H6a2.25 2.25 0 01-2.25-2.25V6zM13.5 6a2.25 2.25 0 012.25-2.25H18A2.25 2.25 0 0120.25 6v2.25A2.25 2.25 0 0118 10.5h-2.25a2.25 2.25 0 01-2.25-2.25V6zM3.75 15.75A2.25 2.25 0 016 13.5h2.25a2.25 2.25 0 012.25 2.25V18a2.25 2.25 0 01-2.25 2.25H6a2.25 2.25 0 01-2.25-2.25v-2.25zM13.5 15.75a2.25 2.25 0 012.25-2.25H18a2.25 2.25 0 012.25 2.25V18A2.25 2.25 0 0118 20.25h-2.25a2.25 2.25 0 01-2.25-2.25v-2.25z"/></svg>Dashboard / Bosh sahifa</button></li>
<li><button type="button" onclick="switchView('catalog')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607z"/></svg>Kitoblar katalogi (Qidiruv)</button></li>
<li><button type="button" onclick="loadMyLoans()"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>Mening ijaralarim & bronlar</button></li>
<li><button type="button" onclick="showToast('Profil bo\'limi pastda','info')"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 6a3.75 3.75 0 11-7.5 0 3.75 3.75 0 017.5 0zM4.501 20.118a7.5 7.5 0 0114.998 0A17.933 17.933 0 0112 21.75c-2.676 0-5.216-.584-7.499-1.632z"/></svg>Profil sozlamalari</button></li>
</ul>
<div class="kb-panel" style="margin-top:16px"><div class="kb-panel-head">NFC talaba kartasi</div>
<div style="margin:16px;background:linear-gradient(135deg,#16304b,#23476d);border-radius:16px;padding:16px;color:#f5f1e7;border:1px solid rgba(212,180,106,.5)">
<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:10px;letter-spacing:.14em;color:#d4b46a;font-weight:800">KITOBBOR</span><svg width="20" height="20" fill="none" stroke="#d4b46a" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" d="M8.288 15.038a5.25 5.25 0 017.424 0M5.106 11.856c3.807-3.808 9.98-3.808 13.788 0M1.924 8.674c5.565-5.565 14.587-5.565 20.152 0"/></svg></div>
<div style="font-size:12px;font-weight:700;margin-top:14px" id="cab-card-name">Talaba Demo</div>
<div style="font-size:10px;color:#cbd5e1;margin-top:2px">RFID / NFC · <span class="kb-pill ok" style="font-size:9px">Faollashtirilgan</span></div>
</div>
<div class="kb-term-row"><div><b>Terminal #1 · Bosh kirish</b><small>Bugun 12:30</small></div><span class="kb-pill ok">Kirildi</span></div>
<div class="kb-term-row"><div><b>Terminal #3 · O'quv zali</b><small>Kecha 14:15</small></div><span class="kb-pill ok">Kirildi</span></div>
</div>
<div class="kb-panel" style="margin-top:16px"><div class="kb-panel-head">Mening o'qish statistikam</div>
<div class="kb-donut-wrap">
<svg width="86" height="86" viewBox="0 0 42 42"><circle cx="21" cy="21" r="15.9" fill="none" stroke="#e8edf3" stroke-width="5"/><circle cx="21" cy="21" r="15.9" fill="none" stroke="#10b981" stroke-width="5" stroke-dasharray="96 4" stroke-linecap="round" transform="rotate(-90 21 21)"/><text x="21" y="20" text-anchor="middle" font-size="7" font-weight="800" fill="#16304b">96%</text><text x="21" y="26" text-anchor="middle" font-size="3.2" fill="#94a3b8">vaqtida</text></svg>
<div style="font-size:11px;color:#64748b;line-height:1.7"><b style="color:#16304b">Haftalik o'qish:</b> 14 soat<br><b style="color:#16304b">Maqsad:</b> 85%<br><svg class="kb-chart" viewBox="0 0 120 40" preserveAspectRatio="none"><polyline fill="none" stroke="#10b981" stroke-width="2" points="0,30 20,26 40,28 60,16 80,22 100,10 120,6"/></svg></div>
</div></div>
<div class="kb-side-logout"><button type="button" onclick="logout()"><svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0013.5 3h-6a2.25 2.25 0 00-2.25 2.25v13.5A2.25 2.25 0 007.5 21h6a2.25 2.25 0 002.25-2.25V15m3 0l3-3m0 0l-3-3m3 3H9"/></svg>Chiqish</button></div>
</aside>
</div>
</section>'''
    c = c[:b_start] + new_cab + c[b_end:]
    done.append("✓ view-cabinet premium dizaynga almashtirildi")
else:
    done.append("❌ view-cabinet topilmadi")

# ===== 4. renderCabinetView ga sidebar profil to'ldirish (minimal, xavfsiz) =====
old_anchor = 'document.getElementById("cabinet-fullname").textContent = state.user.full_name || state.user.username;'
new_anchor = old_anchor + '''
const _fn = state.user.full_name || state.user.username;
const _ini = _fn.split(" ").map(w=>w[0]).join("").slice(0,2).toUpperCase();
const _av=document.getElementById("cab-avatar"); if(_av) _av.textContent=_ini;
const _nm=document.getElementById("cab-name"); if(_nm) _nm.textContent=_fn;
const _cn=document.getElementById("cab-card-name"); if(_cn) _cn.textContent=_fn;
const _rl=document.getElementById("cab-role"); if(_rl) _rl.textContent=(state.user.role==="admin"?"Kutubxonachi":"Talaba")+" · TATU";
const _lo=document.getElementById("cab-kpi-loans"); if(_lo) _lo.textContent=state.books.filter(b=>isMine(b)).length+" ta";
const _rd=document.getElementById("cab-kpi-read"); if(_rd) _rd.textContent=(state.myLoans||[]).length+" ta";'''
if old_anchor in c and 'cab-avatar' not in c.split('renderCabinetView')[1][:1500]:
    c = c.replace(old_anchor, new_anchor, 1)
    done.append("✓ renderCabinetView: sidebar profil to'ldirildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
