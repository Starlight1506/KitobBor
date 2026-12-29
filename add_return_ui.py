from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# 1. Kabinet sahifasiga "O'qish tarixi" bo'limi qo'shish
history_section = '''
<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">
  <div class="flex items-center justify-between mb-5">
    <h3 class="font-bold text-lg text-navy">📚 O'qish tarixim</h3>
    <button type="button" onclick="loadMyLoans()" class="px-4 py-2 rounded-full bg-navy/10 hover:bg-navy/20 text-navy text-xs font-bold transition-colors">🔄 Yangilash</button>
  </div>
  <div id="loans-history-list" class="space-y-3"></div>
</div>
'''

# cabinet-queue-section'dan keyin qo'shish
marker = '<div id="cabinet-queue-section"'
if marker in c:
    # Queue section'ni topib, undan keyin qo'shamiz
    idx = c.find(marker)
    # Queue section'ning tugashini topish
    end_idx = c.find('</section>', idx)
    if end_idx != -1:
        c = c[:end_idx] + history_section + c[end_idx:]
        print("[OK] O'qish tarixi bo'limi kabinet sahifasiga qo'shildi")
    else:
        print("[WARN] </section> topilmadi")
else:
    print("[WARN] cabinet-queue-section marker topilmadi")

# 2. JavaScript funksiyalari qo'shish
return_js = '''
// FR-13: O'qish tarixi
async function loadMyLoans() {
  const state = window.state;
  if (!state || !state.token) return;
  try {
    const res = await fetch(API_BASE + "/loans/my", {
      headers: { "Authorization": "Bearer " + state.token }
    });
    if (res.ok) {
      const loans = await res.json();
      const list = document.getElementById("loans-history-list");
      if (!list) return;
      if (loans.length === 0) {
        list.innerHTML = '<div class="p-6 rounded-xl bg-slate-50 text-center text-sm text-slate-500">Hozircha o\'qish tarixi yo\'q</div>';
        return;
      }
      list.innerHTML = loans.map(l => {
        const isReturned = l.returned_at !== null;
        const isOverdue = l.is_overdue;
        const checkout = new Date(l.checkout_date).toLocaleDateString('uz-UZ');
        const due = l.due_date ? new Date(l.due_date).toLocaleDateString('uz-UZ') : '-';
        const returned = l.returned_at ? new Date(l.returned_at).toLocaleDateString('uz-UZ') : '-';
        let statusBadge = '';
        if (isReturned) statusBadge = '<span class="px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 text-[10px] font-bold">✅ Qaytarildi</span>';
        else if (isOverdue) statusBadge = '<span class="px-2 py-0.5 rounded-full bg-rose-50 text-rose-700 text-[10px] font-bold">⚠️ Muddati o\'tdi</span>';
        else statusBadge = '<span class="px-2 py-0.5 rounded-full bg-gold-pale text-gold-dark text-[10px] font-bold">📖 O\'qilmoqda</span>';
        return `<div class="p-4 rounded-xl border border-slate-200/80 hover:border-gold/40 transition-colors">
          <div class="flex items-start justify-between gap-3">
            <div class="flex-1 min-w-0">
              <h4 class="font-bold text-navy text-sm">${escapeHtml(l.title || '')}</h4>
              <p class="text-xs text-slate-500 mt-0.5">${escapeHtml(l.author || '')}</p>
              <div class="flex flex-wrap gap-2 mt-2 text-[11px] text-slate-600">
                <span>📅 Olingan: ${checkout}</span>
                <span>⏰ Qaytarish: ${due}</span>
                ${isReturned ? `<span>✅ Qaytarildi: ${returned}</span>` : ''}
              </div>
            </div>
            ${statusBadge}
          </div>
        </div>`;
      }).join('');
    }
  } catch(e) { console.error("Tarix yuklash xatosi:", e); }
}
'''

# loadProfile funksiyasidan keyin qo'shish
marker2 = "async function loadProfile() {"
if marker2 in c:
    c = c.replace(marker2, return_js + "\n" + marker2, 1)
    print("[OK] O'qish tarixi JavaScript funksiyasi qo'shildi")
else:
    print("[WARN] loadProfile marker topilmadi")

# 3. renderCabinetView'ga loadMyLoans qo'shish
old_cabinet = "setTimeout(loadProfile, 100);"
new_cabinet = "setTimeout(loadProfile, 100);\n  setTimeout(loadMyLoans, 200);"
if old_cabinet in c:
    c = c.replace(old_cabinet, new_cabinet, 1)
    print("[OK] renderCabinetView'ga loadMyLoans qo'shildi")
else:
    print("[WARN] loadProfile setTimeout topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Qaytarish UI tayyor")
