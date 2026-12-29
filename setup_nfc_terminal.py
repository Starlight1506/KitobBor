from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. NFC Terminal bo'limi (eski "NFC Tasdiqlash" o'rniga) =====
if "NFC Terminal" not in c:
    anchor = c.find('POST /api/nfc/confirm')
    if anchor != -1:
        sec_start = c.rfind('<div class="lg:col-span-4', 0, anchor)
        if sec_start != -1:
            i, depth, sec_end = sec_start, 0, None
            while i < len(c):
                if c.startswith('<div', i):
                    depth += 1; i += 4
                elif c.startswith('</div>', i):
                    depth -= 1
                    if depth == 0:
                        sec_end = i + 6; break
                    i += 6
                else:
                    i += 1
            if sec_end:
                new_sec = '''<div class="lg:col-span-4 bg-white rounded-2xl p-6 shadow-soft border border-gold/35 space-y-4">
<div class="flex items-center gap-3">
<div class="w-10 h-10 rounded-xl bg-navy text-gold-light flex items-center justify-center shrink-0">
<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.288 15.038a5.25 5.25 0 017.424 0M5.106 11.856c3.807-3.808 9.98-3.808 13.788 0M1.924 8.674c5.565-5.565 14.587-5.565 20.152 0M12.53 18.22l-.53.53-.53-.53a.75.75 0 011.06 0z"/></svg>
</div>
<div><h3 class="font-bold text-base text-navy">NFC Terminal</h3><p class="text-xs text-slate-500">Olish va Qaytarish</p></div>
</div>
<div class="grid grid-cols-2 gap-2">
<button type="button" onclick="openNfcModal('pickup')" class="py-3 rounded-full bg-navy hover:bg-navy-dark text-white text-xs font-bold shadow-xs transition-all active:scale-95">📥 Olish</button>
<button type="button" onclick="openNfcModal('return')" class="py-3 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold shadow-xs transition-all active:scale-95">📤 Qaytarish</button>
</div>
<p class="text-[11px] text-slate-500 leading-relaxed">Talaba kelganda kartani tekkizadi. "Olish" — bronni topshiradi. "Qaytarish" — kitobni qabul qilib, kredit +10 va navbatga xabar beradi.</p>
</div>'''
                c = c[:sec_start] + new_sec + c[sec_end:]
                done.append("NFC Terminal bo'limi almashtirildi")
    else:
        done.append("NFC anchor topilmadi - tekshirish kerak")
else:
    done.append("NFC Terminal allaqachon bor")

# ===== 2. JS funksiyalari =====
if "openNfcModal" not in c:
    js = '''
// ===== NFC TERMINAL =====
let nfcMode = "pickup";
let nfcReaderActive = false;

function openNfcModal(mode) {
  nfcMode = mode;
  const old = document.getElementById("nfc-modal");
  if (old) old.remove();
  const modal = document.createElement("div");
  modal.id = "nfc-modal";
  modal.style.cssText = "position:fixed;inset:0;z-index:80;background:rgba(22,48,75,0.8);backdrop-filter:blur(4px);display:flex;align-items:center;justify-content:center;padding:16px;";
  const title = mode === "return" ? "📤 Kitob Qaytarish" : "📥 Kitob Olish";
  modal.innerHTML = `
    <div style="background:white;border-radius:24px;width:100%;max-width:420px;overflow:hidden;box-shadow:0 25px 50px rgba(0,0,0,0.25);">
      <div style="display:flex;align-items:center;justify-content:space-between;padding:16px 24px;background:linear-gradient(to right,#16304b,#0f2236);">
        <h3 style="font-weight:700;font-size:1.1rem;color:white;margin:0;">${title}</h3>
        <button onclick="closeNfcModal()" style="background:transparent;border:none;color:white;font-size:1.5rem;cursor:pointer;padding:4px 10px;">x</button>
      </div>
      <div style="padding:20px;">
        <div style="text-align:center;padding:20px;background:#f8fafc;border-radius:16px;border:2px dashed #b89444;">
          <div style="font-size:48px;">📡</div>
          <p style="font-weight:700;color:#16304b;margin:8px 0 4px;">Kartani terminalga tekkizing</p>
          <p id="nfc-status" style="font-size:12px;color:#64748b;">Kutilmoqda...</p>
        </div>
        <div style="margin-top:16px;display:flex;gap:8px;">
          <input id="nfc-uid-input" type="text" placeholder="Yoki UID qo'lda: 912F7716" style="flex:1;padding:10px;border-radius:10px;border:1px solid #cbd5e1;font-family:monospace;font-size:14px;outline:none;">
          <button onclick="submitNfcUid()" style="padding:10px 18px;background:#16304b;color:white;border:none;border-radius:10px;font-weight:700;cursor:pointer;">OK</button>
        </div>
        <div id="nfc-results" style="margin-top:16px;"></div>
      </div>
    </div>`;
  modal.onclick = function(e) { if (e.target === modal) closeNfcModal(); };
  document.body.appendChild(modal);
  startNfcScan();
}

function closeNfcModal() {
  nfcReaderActive = false;
  const m = document.getElementById("nfc-modal");
  if (m) m.remove();
}

function startNfcScan() {
  const status = document.getElementById("nfc-status");
  if (!status) return;
  if ("NDEFReader" in window) {
    try {
      const reader = new NDEFReader();
      nfcReaderActive = true;
      reader.scan().then(() => { status.textContent = "✅ NFC faol — kartani tekkazing!"; })
        .catch(() => { status.textContent = "⚠️ NFC topilmadi — UID qo'lda yozing."; });
      reader.onreading = (event) => {
        if (!nfcReaderActive) return;
        const uid = event.serialNumber || "";
        if (uid) { document.getElementById("nfc-uid-input").value = uid; submitNfcUid(); }
      };
    } catch (e) { status.textContent = "⚠️ NFC xatosi — UID qo'lda yozing."; }
  } else {
    status.textContent = "📱 NFC brauzerda yo'q — UID qo'lda yozing.";
  }
}

async function submitNfcUid() {
  const uid = document.getElementById("nfc-uid-input").value.trim();
  if (!uid) { showToast("UID kiriting", "error"); return; }
  if (nfcMode === "pickup") await doNfcPickup(uid);
  else await loadAdminReturns(uid);
}

async function doNfcPickup(uid) {
  const box = document.getElementById("nfc-results");
  try {
    const res = await fetchWithTimeout(`${API_BASE}/nfc/confirm`, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Authorization": `Bearer ${state.token}` },
      body: JSON.stringify({ nfc_uid: uid })
    }, 8000);
    const data = await res.json();
    if (res.ok) {
      showToast("✅ Kitob topshirildi!", "success");
      if (box) box.innerHTML = `<div style="padding:14px;background:#ecfdf5;border:1px solid #a7f3d0;border-radius:12px;color:#065f46;font-weight:700;">✅ ${data.message || "Kitob topshirildi"}</div>`;
      loadBooks();
    } else {
      if (box) box.innerHTML = `<div style="padding:14px;background:#fef2f2;border:1px solid #fecaca;border-radius:12px;color:#991b1b;font-weight:600;">❌ ${data.detail || "Xatolik"}</div>`;
    }
  } catch (e) { showToast("❌ Tarmoq xatosi", "error"); }
}

async function loadAdminReturns(uid) {
  const box = document.getElementById("nfc-results");
  if (box) box.innerHTML = '<p style="text-align:center;color:#64748b;font-size:13px;">⏳ Qidirilmoqda...</p>';
  try {
    const res = await fetchWithTimeout(`${API_BASE}/admin/returns/${uid}`, {
      headers: { "Authorization": `Bearer ${state.token}` }
    }, 8000);
    const data = await res.json();
    if (!res.ok) {
      if (box) box.innerHTML = `<div style="padding:14px;background:#fef2f2;border:1px solid #fecaca;border-radius:12px;color:#991b1b;font-weight:600;">❌ ${data.detail || "Xatolik"}</div>`;
      return;
    }
    if (!data.loans || data.loans.length === 0) {
      if (box) box.innerHTML = '<div style="padding:14px;background:#f8fafc;border-radius:12px;color:#64748b;text-align:center;">📭 Faol bron yo\\'q</div>';
      return;
    }
    if (box) {
      box.innerHTML = data.loans.map(l => `
        <div style="padding:14px;background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;margin-bottom:10px;">
          <div style="display:flex;justify-content:space-between;align-items:start;gap:10px;">
            <div>
              <h4 style="font-weight:700;color:#16304b;font-size:14px;margin:0;">${l.title}</h4>
              <p style="font-size:12px;color:#64748b;margin:4px 0 0;">${l.author || ""}</p>
              <p style="font-size:11px;color:#94a3b8;margin:4px 0 0;">📅 ${l.checkout_date} → ⏰ ${l.due_date}</p>
            </div>
            <button onclick="adminReturnBook(${l.loan_id})" style="padding:8px 14px;background:#10b981;color:white;border:none;border-radius:999px;font-size:12px;font-weight:700;cursor:pointer;white-space:nowrap;">✅ Qaytarish</button>
          </div>
        </div>`).join("");
    }
  } catch (e) {
    if (box) box.innerHTML = '<div style="padding:14px;background:#fef2f2;border-radius:12px;color:#991b1b;">❌ Tarmoq xatosi</div>';
  }
}

async function adminReturnBook(loanId) {
  if (!confirm("Kitob qaytarilsinmi? Kredit +10 qo'shiladi.")) return;
  try {
    const res = await fetchWithTimeout(`${API_BASE}/loans/${loanId}/return`, {
      method: "POST",
      headers: { "Authorization": `Bearer ${state.token}` }
    }, 8000);
    const data = await res.json();
    if (res.ok) {
      showToast("✅ Kitob qaytarildi! Kredit +10", "success");
      const box = document.getElementById("nfc-results");
      if (box) box.innerHTML = '<div style="padding:14px;background:#ecfdf5;border:1px solid #a7f3d0;border-radius:12px;color:#065f46;font-weight:700;text-align:center;">✅ Qaytarildi! Navbatdagiga xabar yuborildi</div>';
      loadBooks();
    } else { showToast("❌ " + (data.detail || "Xatolik"), "error"); }
  } catch (e) { showToast("❌ Tarmoq xatosi", "error"); }
}
'''
    marker = "function escapeHtml(str)"
    idx = c.find(marker)
    if idx != -1:
        c = c[:idx] + js + "\n" + c[idx:]
        done.append("NFC JS qo'shildi")
    else:
        done.append("escapeHtml topilmadi - JS qo'shilmadi")
else:
    done.append("NFC JS allaqachon bor")

F.write_text(c, encoding="utf-8")

# ===== 3. Backend endpoint =====
B = Path("backend/main.py")
b = B.read_text(encoding="utf-8")
if "admin/returns" not in b:
    api = '''

@app.get("/api/admin/returns/{nfc_uid}", tags=["Admin"])
def admin_get_returns(nfc_uid: str, current_user: dict = Depends(get_current_user)):
    """Talabaning faol bronlarini ko'rish (admin NFC qaytarish uchun)"""
    if current_user["role"] not in ["admin", "super_admin"]:
        raise HTTPException(403, "Faqat admin")
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM users WHERE nfc_uid = %s", (nfc_uid,))
    user = cur.fetchone()
    if not user:
        cur.close(); conn.close()
        raise HTTPException(404, "Talaba topilmadi")
    cur.execute(
        "SELECT l.id as loan_id, b.title, b.author, l.checkout_date::text, l.due_date::text "
        "FROM loans l JOIN books b ON l.book_id = b.id "
        "WHERE l.student_id = %s AND l.returned_at IS NULL",
        (user["id"],)
    )
    loans = cur.fetchall()
    cur.close(); conn.close()
    return {"loans": loans}
'''
    b += api
    B.write_text(b, encoding="utf-8")
    done.append("Backend API qo'shildi")
else:
    done.append("Backend API allaqachon bor")

print("\n=== NATIJA ===")
for d in done:
    print("•", d)
