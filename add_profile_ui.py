from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# 1. Kabinet sahifasiga profil bo'limi qo'shish
profile_section = '''
<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">
  <div class="flex items-center justify-between mb-5">
    <h3 class="font-bold text-lg text-navy">👤 Profil ma'lumotlari</h3>
    <button type="button" onclick="saveProfile()" class="px-4 py-2 rounded-full bg-navy hover:bg-navy-dark text-white text-xs font-bold transition-colors">💾 Saqlash</button>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">To'liq ism</label>
      <input type="text" id="profile-fullname" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm outline-none"/>
    </div>
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Email</label>
      <input type="email" id="profile-email" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm outline-none"/>
    </div>
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Talaba ID</label>
      <input type="text" id="profile-student-id" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm outline-none"/>
    </div>
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Username (o'zgartirib bo'lmaydi)</label>
      <input type="text" id="profile-username" disabled class="w-full px-4 py-2.5 rounded-xl border border-slate-200 bg-slate-50 text-sm text-slate-500 outline-none"/>
    </div>
  </div>
</div>

<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">
  <div class="flex items-center justify-between mb-5">
    <h3 class="font-bold text-lg text-navy">🔒 Parolni o'zgartirish</h3>
    <button type="button" onclick="changePassword()" class="px-4 py-2 rounded-full bg-gold hover:bg-gold-dark text-white text-xs font-bold transition-colors">🔑 Yangilash</button>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Eski parol</label>
      <input type="password" id="profile-old-pass" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm outline-none"/>
    </div>
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Yangi parol</label>
      <input type="password" id="profile-new-pass" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm outline-none"/>
    </div>
    <div>
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Tasdiqlash</label>
      <input type="password" id="profile-confirm-pass" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm outline-none"/>
    </div>
  </div>
</div>

<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">
  <div class="flex items-center justify-between mb-5">
    <h3 class="font-bold text-lg text-navy">📡 NFC karta bog'lash</h3>
    <button type="button" onclick="bindNFC()" class="px-4 py-2 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors">🔗 Biriktirish</button>
  </div>
  <div class="flex items-center gap-4">
    <div class="flex-1">
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">NFC UID</label>
      <input type="text" id="profile-nfc-uid" placeholder="Masalan: 912F7716" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm font-mono outline-none"/>
    </div>
    <div class="text-xs text-slate-500 max-w-xs">
      <p>💡 Arduino NFC o'quvchiga kartangizni tekkizing, UID avtomatik ko'rinadi.</p>
    </div>
  </div>
</div>
'''

# Kabinet view ichiga qo'shish (cabinet-res-list div'dan keyin)
marker = '<div id="cabinet-res-list" class="space-y-3"></div>'
if marker in c:
    c = c.replace(marker, marker + '\n' + profile_section, 1)
    print("[OK] Profil bo'limi kabinet sahifasiga qo'shildi")
else:
    print("[WARN] Kabinet marker topilmadi")

# 2. JavaScript funksiyalari qo'shish
profile_js = '''
// FR-11: Profil boshqaruvi
async function loadProfile() {
  const state = window.state;
  if (!state || !state.token) return;
  try {
    const res = await fetch(API_BASE + "/profile", {
      headers: { "Authorization": "Bearer " + state.token }
    });
    if (res.ok) {
      const profile = await res.json();
      const fn = document.getElementById("profile-fullname");
      const em = document.getElementById("profile-email");
      const si = document.getElementById("profile-student-id");
      const un = document.getElementById("profile-username");
      const nf = document.getElementById("profile-nfc-uid");
      if (fn) fn.value = profile.full_name || "";
      if (em) em.value = profile.email || "";
      if (si) si.value = profile.student_id || "";
      if (un) un.value = profile.username || "";
      if (nf) nf.value = profile.nfc_uid || "";
    }
  } catch(e) { console.error("Profil yuklash xatosi:", e); }
}

async function saveProfile() {
  const state = window.state;
  if (!state || !state.token) { showToast("Avval tizimga kiring", "error"); return; }
  const data = {
    full_name: document.getElementById("profile-fullname").value.trim(),
    email: document.getElementById("profile-email").value.trim(),
    student_id: document.getElementById("profile-student-id").value.trim()
  };
  try {
    const res = await fetch(API_BASE + "/profile", {
      method: "PUT",
      headers: { "Content-Type": "application/json", "Authorization": "Bearer " + state.token },
      body: JSON.stringify(data)
    });
    const result = await res.json();
    if (res.ok) {
      showToast("✅ Profil yangilandi", "success");
      if (state.user) {
        state.user.full_name = data.full_name;
        localStorage.setItem("kb_user", JSON.stringify(state.user));
        updateAuthUI();
      }
    } else {
      showToast("❌ " + (result.detail || "Xatolik"), "error");
    }
  } catch(e) { showToast("❌ Tarmoq xatosi", "error"); }
}

async function changePassword() {
  const state = window.state;
  if (!state || !state.token) { showToast("Avval tizimga kiring", "error"); return; }
  const oldPass = document.getElementById("profile-old-pass").value;
  const newPass = document.getElementById("profile-new-pass").value;
  const confirmPass = document.getElementById("profile-confirm-pass").value;
  if (!oldPass || !newPass || !confirmPass) { showToast("Barcha maydonlarni to'ldiring", "error"); return; }
  if (newPass !== confirmPass) { showToast("Yangi parollar mos kelmadi", "error"); return; }
  if (newPass.length < 6) { showToast("Parol kamida 6 belgi bo'lishi kerak", "error"); return; }
  try {
    const res = await fetch(API_BASE + "/profile/password", {
      method: "PUT",
      headers: { "Content-Type": "application/json", "Authorization": "Bearer " + state.token },
      body: JSON.stringify({ old_password: oldPass, new_password: newPass })
    });
    const result = await res.json();
    if (res.ok) {
      showToast("✅ Parol o'zgartirildi", "success");
      document.getElementById("profile-old-pass").value = "";
      document.getElementById("profile-new-pass").value = "";
      document.getElementById("profile-confirm-pass").value = "";
    } else {
      showToast("❌ " + (result.detail || "Xatolik"), "error");
    }
  } catch(e) { showToast("❌ Tarmoq xatosi", "error"); }
}

async function bindNFC() {
  const state = window.state;
  if (!state || !state.token) { showToast("Avval tizimga kiring", "error"); return; }
  const uid = document.getElementById("profile-nfc-uid").value.trim();
  if (!uid) { showToast("NFC UID kiriting", "error"); return; }
  try {
    const res = await fetch(API_BASE + "/profile/nfc", {
      method: "PUT",
      headers: { "Content-Type": "application/json", "Authorization": "Bearer " + state.token },
      body: JSON.stringify({ nfc_uid: uid })
    });
    const result = await res.json();
    if (res.ok) {
      showToast("✅ NFC karta biriktirildi: " + uid, "success");
      if (state.user) {
        state.user.nfc_uid = uid;
        localStorage.setItem("kb_user", JSON.stringify(state.user));
      }
    } else {
      showToast("❌ " + (result.detail || "Xatolik"), "error");
    }
  } catch(e) { showToast("❌ Tarmoq xatosi", "error"); }
}
'''

# loadMyQueue funksiyasidan keyin qo'shish
marker2 = "async function loadMyQueue() {"
if marker2 in c:
    c = c.replace(marker2, profile_js + "\n" + marker2, 1)
    print("[OK] Profil JavaScript funksiyalari qo'shildi")
else:
    print("[WARN] loadMyQueue marker topilmadi")

# 3. renderCabinetView'ga loadProfile qo'shish
old_cabinet = "function renderCabinetView() {\n  if (!state.user) return;"
new_cabinet = "function renderCabinetView() {\n  if (!state.user) return;\n  setTimeout(loadProfile, 100);"
if old_cabinet in c:
    c = c.replace(old_cabinet, new_cabinet, 1)
    print("[OK] renderCabinetView'ga loadProfile qo'shildi")
else:
    print("[WARN] renderCabinetView marker topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Profil UI tayyor")
