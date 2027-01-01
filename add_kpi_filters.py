from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 0. Duplikat tekshiruvi (xavfsizlik) =====
if c.count("function renderAdminTable") > 1:
    print("❌ DIQQAT: renderAdminTable " + str(c.count("function renderAdminTable")) + " marta bor!")
    print("   Avval duplikatlarni tozalash kerak. Skript to'xtatildi.")
    raise SystemExit(1)

# ===== 1. CSS =====
if "kb-kpi-card.active" not in c:
    css = '''
/* ===== KPI FILTRLAR ===== */
.kb-kpi-card{cursor:pointer}
.kb-kpi-card.active{border-color:var(--accent,#16304b);box-shadow:0 0 0 2px var(--accent,#16304b),0 18px 34px -12px rgba(22,48,75,.25)}
.kb-kpi-card .kb-kpi-ft::after{content:" · ⌄ Filtrlash";color:var(--accent,#16304b);font-weight:800;font-size:10px}
.kb-kpi-card.active .kb-kpi-ft::after{content:" · ✓ Faol"}
#admin-filter-tag{cursor:pointer}
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("✓ KPI filtr CSS qo'shildi")

# ===== 2. KPI kartalariga data-filter + onclick =====
kpi_map = [
    ('<div class="kb-kpi-card" style="--accent:#16304b;--tint:#eef2f6">', 'all'),
    ('<div class="kb-kpi-card" style="--accent:#10b981;--tint:#ecfdf5">', 'available'),
    ('<div class="kb-kpi-card" style="--accent:#b89444;--tint:#f8f3e6">', 'reserved'),
    ('<div class="kb-kpi-card" style="--accent:#0ea5e9;--tint:#e0f2fe">', 'nfc'),
]
for old_div, f in kpi_map:
    new_div = old_div.replace('class="kb-kpi-card"', 'class="kb-kpi-card" data-filter="' + f + '" onclick="setAdminFilter(\'' + f + '\')"')
    if old_div in c:
        c = c.replace(old_div, new_div, 1)
        done.append(f"✓ KPI '{f}' bosiladigan qilindi")
    else:
        done.append(f"⚠ KPI '{f}' topilmadi (boshqa dizayn?)")

# ===== 3. Jadval sarlavhasiga filtr belgisi =====
old_head = 'So\'nggi kitoblar va holat monitoringi'
new_head = 'So\'nggi kitoblar va holat monitoringi <span id="admin-filter-tag" class="hidden kb-pill info" onclick="setAdminFilter(\'all\')" title="Bekor qilish uchun bosing"></span>'
if old_head in c and 'admin-filter-tag' not in c:
    c = c.replace(old_head, new_head, 1)
    done.append("✓ Filtr belgisi qo'shildi")

# ===== 4. renderAdminTable ga filtr mantiqi =====
old_rows = 'const rows = state.books.filter(b => !q || b.title.toLowerCase().includes(q) || b.author.toLowerCase().includes(q) || b.shelf.toLowerCase().includes(q));'
new_rows = '''let rows = state.books.filter(b => !q || b.title.toLowerCase().includes(q) || b.author.toLowerCase().includes(q) || b.shelf.toLowerCase().includes(q));
const af = state.adminFilter || "all";
if (af === "available") rows = rows.filter(b => b.is_available);
else if (af === "reserved") rows = rows.filter(b => !b.is_available);
else if (af === "nfc") rows = rows.filter(b => b.pickup_status === "picked_up");'''
if old_rows in c:
    c = c.replace(old_rows, new_rows, 1)
    done.append("✓ renderAdminTable filtr mantiqi qo'shildi")
else:
    done.append("⚠ renderAdminTable satrini topilmadi — grep bilan tekshiring")

# ===== 5. setAdminFilter funksiyasi =====
if "function setAdminFilter" not in c:
    fn = '''
function setAdminFilter(f) {
  state.adminFilter = f;
  document.querySelectorAll('.kb-kpi-card[data-filter]').forEach(el => {
    el.classList.toggle('active', el.getAttribute('data-filter') === f);
  });
  const tag = document.getElementById('admin-filter-tag');
  if (tag) {
    const names = { all: "Barcha kitoblar", available: "Mavjud", reserved: "Bron qilingan", nfc: "NFC olingan" };
    tag.textContent = "🔽 " + (names[f] || f);
    tag.classList.toggle('hidden', f === 'all');
  }
  renderAdminTable();
}
'''
    anchor = 'function renderAdminView()'
    idx = c.find(anchor)
    if idx != -1:
        c = c[:idx] + fn + "\n" + c[idx:]
        done.append("✓ setAdminFilter() funksiyasi qo'shildi")
    else:
        done.append("❌ renderAdminView topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
