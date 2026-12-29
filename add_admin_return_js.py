from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# handleNfcConfirmSubmit funksiyasidan keyin qo'shish
js_code = '''
async function handleAdminReturnSubmit(e) {
  e.preventDefault();
  const uid = document.getElementById("admin-return-uid").value.trim();
  if (!uid) return;
  
  const btn = document.getElementById("admin-return-btn");
  btn.disabled = true;
  btn.innerHTML = "⏳ Qidirilmoqda...";
  
  try {
    const res = await fetch(`${API_BASE}/admin/returns/${uid}`, {
      headers: { "Authorization": `Bearer ${state.token}` }
    });
    const data = await res.json();
    
    if (res.ok) {
      const list = document.getElementById("admin-return-list");
      if (data.loans && data.loans.length > 0) {
        list.innerHTML = data.loans.map(l => `
          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50">
            <div class="flex items-start justify-between gap-3">
              <div class="flex-1">
                <h4 class="font-bold text-navy">${l.title}</h4>
                <p class="text-xs text-slate-500 mt-0.5">${l.author}</p>
                <p class="text-xs text-slate-500 mt-1">📅 Olingan: ${l.checkout_date} · ⏰ Muddat: ${l.due_date}</p>
              </div>
              <button type="button" onclick="returnBook(${l.loan_id})" class="px-4 py-2 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors shrink-0">✅ Qaytarish</button>
            </div>
          </div>
        `).join("");
      } else {
        list.innerHTML = '<div class="p-4 rounded-xl bg-slate-50 text-center text-sm text-slate-500">Faol bron topilmadi</div>';
      }
    } else {
      showToast("❌ " + (data.detail || "Xatolik"), "error");
    }
  } catch (err) {
    showToast("❌ Tarmoq xatosi", "error");
  } finally {
    btn.disabled = false;
    btn.innerHTML = "🔍 Bronlarni ko'rish";
  }
}

async function returnBook(loanId) {
  if (!confirm("Bu kitobni qaytarishni tasdiqlaysizmi?")) return;
  
  try {
    const res = await fetch(`${API_BASE}/loans/${loanId}/return`, {
      method: "POST",
      headers: { "Authorization": `Bearer ${state.token}` }
    });
    const data = await res.json();
    
    if (res.ok) {
      showToast("✅ Kitob qaytarildi! Kredit +10, navbatga xabar yuborildi", "success");
      document.getElementById("admin-return-list").innerHTML = "";
      document.getElementById("admin-return-uid").value = "";
    } else {
      showToast("❌ " + (data.detail || "Xatolik"), "error");
    }
  } catch (err) {
    showToast("❌ Tarmoq xatosi", "error");
  }
}
'''

# handleNfcConfirmSubmit funksiyasidan keyin qo'shish
marker = "async function handleNfcConfirmSubmit(e) {"
if marker in c:
    idx = c.find(marker)
    brace = c.find("{", idx)
    depth = 0
    end_idx = brace
    for i in range(brace, len(c)):
        if c[i] == "{": depth += 1
        elif c[i] == "}":
            depth -= 1
            if depth == 0:
                end_idx = i + 1
                break
    c = c[:end_idx] + "\n\n" + js_code + c[end_idx:]
    print("[OK] Admin qaytarish JS funksiyalari qo'shildi")
else:
    print("[WARN] handleNfcConfirmSubmit topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Admin qaytarish JS tayyor")
