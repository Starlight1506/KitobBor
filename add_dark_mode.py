from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. Galereya bo'limini olib tashlash =====
gs = c.find('<!-- ===== MUKAMMAL GALEREYA ===== -->')
if gs != -1:
    ge = c.find('</section>', gs) + len('</section>')
    c = c[:gs] + c[ge:]
    done.append("Galereya bo'limi olib tashlandi")
else:
    done.append("Galereya bo'limi allaqachon yo'q")

# ===== 2. Dark mode CSS =====
if "data-theme=\"dark\"" not in c.split('</style>')[0]:
    css = '''
/* ===== DARK MODE ===== */
[data-theme="dark"] body { background: #0f172a !important; color: #f1f5f9 !important; }
[data-theme="dark"] header { background: rgba(15,23,42,0.95) !important; border-bottom-color: rgba(201,168,91,0.25) !important; }
[data-theme="dark"] #hero-section { background: #0f172a !important; border-bottom-color: rgba(201,168,91,0.2) !important; }
[data-theme="dark"] #hero-section h1, [data-theme="dark"] #hero-section .text-navy { color: #f1f5f9 !important; }
[data-theme="dark"] #hero-section p { color: #cbd5e1 !important; }
[data-theme="dark"] .bg-white { background: #1e293b !important; }
[data-theme="dark"] .bg-canvas { background: #0f172a !important; }
[data-theme="dark"] .bg-slate-50 { background: #1e293b !important; }
[data-theme="dark"] .bg-slate-100 { background: #334155 !important; }
[data-theme="dark"] .bg-slate-100\\/80 { background: rgba(51,65,85,0.8) !important; }
[data-theme="dark"] .text-slate-600, [data-theme="dark"] .text-slate-500 { color: #94a3b8 !important; }
[data-theme="dark"] .text-slate-400 { color: #64748b !important; }
[data-theme="dark"] .border-slate-200, [data-theme="dark"] .border-slate-100 { border-color: rgba(201,168,91,0.2) !important; }
[data-theme="dark"] .border-slate-200\\/80, [data-theme="dark"] .border-slate-200\\/70, [data-theme="dark"] .border-slate-200\\/60 { border-color: rgba(201,168,91,0.2) !important; }
[data-theme="dark"] input, [data-theme="dark"] textarea, [data-theme="dark"] select { background: #0f172a !important; color: #f1f5f9 !important; border-color: rgba(201,168,91,0.3) !important; }
[data-theme="dark"] input::placeholder { color: #64748b !important; }
[data-theme="dark"] #hero-search-input { color: #f1f5f9 !important; }
[data-theme="dark"] .shadow-soft, [data-theme="dark"] .shadow-xs { box-shadow: 0 4px 16px rgba(0,0,0,0.4) !important; }
[data-theme="dark"] .hardcover-book { box-shadow: 0 8px 24px rgba(0,0,0,0.5) !important; }
[data-theme="dark"] .float-hero-card { background: #1e293b !important; border-color: rgba(201,168,91,0.3) !important; }
[data-theme="dark"] .float-hero-card p { color: #f1f5f9 !important; }
[data-theme="dark"] .text-navy { color: #f1f5f9 !important; }
[data-theme="dark"] .text-gold-dark { color: #d4b46a !important; }
[data-theme="dark"] .bg-navy { background: #b89444 !important; color: #0f172a !important; }
[data-theme="dark"] .bg-navy:hover { background: #d4b46a !important; }
[data-theme="dark"] .bg-navy\\/5 { background: rgba(201,168,91,0.1) !important; }
[data-theme="dark"] footer { background: #020617 !important; color: #cbd5e1 !important; }
[data-theme="dark"] .bg-emerald-50 { background: rgba(16,185,129,0.15) !important; }
[data-theme="dark"] .text-emerald-700 { color: #6ee7b7 !important; }
[data-theme="dark"] .bg-rose-50 { background: rgba(244,63,94,0.15) !important; }
[data-theme="dark"] .text-rose-700 { color: #fda4af !important; }
[data-theme="dark"] .bg-amber-50 { background: rgba(245,158,11,0.15) !important; }
[data-theme="dark"] .text-amber-700 { color: #fcd34d !important; }
[data-theme="dark"] .bg-blue-50 { background: rgba(59,130,246,0.15) !important; }
[data-theme="dark"] .text-blue-700 { color: #93c5fd !important; }
[data-theme="dark"] .bg-slate-100\\/80 { background: rgba(30,41,59,0.8) !important; }
[data-theme="dark"] .bg-slate-50\\/50 { background: rgba(30,41,59,0.5) !important; }
[data-theme="dark"] .divide-slate-100 > * + * { border-color: rgba(201,168,91,0.15) !important; }
[data-theme="dark"] .hover\\:bg-slate-50:hover { background: #334155 !important; }
[data-theme="dark"] .hover\\:text-navy:hover { color: #d4b46a !important; }
[data-theme="dark"] .hover\\:bg-navy-dark:hover { background: #d4b46a !important; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("Dark mode CSS qo'shildi")
else:
    done.append("Dark mode CSS allaqachon bor")

# ===== 3. Toggle tugmasi (header'ga) =====
if "theme-toggle-btn" not in c:
    marker = '<div class="flex items-center gap-2 sm:gap-3">'
    idx = c.find(marker)
    if idx != -1:
        btn = '''<button type="button" id="theme-toggle-btn" onclick="toggleDarkMode()" aria-label="Rejim almashtirish" class="w-10 h-10 rounded-full bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-lg transition-colors shrink-0">🌙</button>'''
        c = c[:idx+len(marker)] + btn + c[idx+len(marker):]
        done.append("Toggle tugmasi header'ga qo'shildi")
    else:
        done.append("WARN: header marker topilmadi")
else:
    done.append("Toggle tugmasi allaqachon bor")

# ===== 4. JS funksiyalari =====
if "function toggleDarkMode" not in c:
    js = '''
// ===== DARK MODE TOGGLE =====
function toggleDarkMode() {
  const html = document.documentElement;
  const isDark = html.getAttribute("data-theme") === "dark";
  html.setAttribute("data-theme", isDark ? "light" : "dark");
  try { localStorage.setItem("kb-theme", isDark ? "light" : "dark"); } catch(e) {}
  updateThemeIcon();
}
function updateThemeIcon() {
  const isDark = document.documentElement.getAttribute("data-theme") === "dark";
  const btn = document.getElementById("theme-toggle-btn");
  if (btn) btn.textContent = isDark ? "☀️" : "🌙";
}
function initTheme() {
  let saved = null;
  try { saved = localStorage.getItem("kb-theme"); } catch(e) {}
  if (saved === "dark") document.documentElement.setAttribute("data-theme", "dark");
  updateThemeIcon();
}
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("Dark mode JS qo'shildi")
    else:
        done.append("WARN: escapeHtml topilmadi")
else:
    done.append("Dark mode JS allaqachon bor")

# ===== 5. Init chaqiruvi (loadBooks oxirida) =====
if "initTheme()" not in c.split("function initTheme")[0]:
    old = "renderBooks(); if (typeof renderPerfectGallery === 'function') renderPerfectGallery();"
    new = "renderBooks(); initTheme();"
    if old in c:
        c = c.replace(old, new, 1)
        done.append("loadBooks: initTheme chaqiruvi")
    else:
        # oddiy: renderBooks() keyin qo'shamiz
        rb = c.find("renderBooks();")
        if rb != -1:
            c = c[:rb+len("renderBooks();")] + " initTheme();" + c[rb+len("renderBooks();"):]
            done.append("renderBooks() keyin initTheme qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
