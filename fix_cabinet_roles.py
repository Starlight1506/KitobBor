from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# renderCabinetView ni role'ga qarab ajratish
old_func = """function renderCabinetView() {
  setTimeout(loadProfile, 100);
  setTimeout(loadMyLoans, 200);
  if (!state.user) return;
  document.getElementById("cabinet-fullname").textContent = state.user.full_name || state.user.username;
  document.getElementById("cabinet-subtitle").textContent = `@${state.user.username} · Universitet kutubxona a'zosi`;
  document.getElementById("cabinet-nfc-uid").textContent = state.user.nfc_uid || `NFC-KB-2026-0${state.user.id || 1}`;
  const myBooks = state.books.filter(b => isMine(b));
  document.getElementById("cabinet-res-count").textContent = `${myBooks.length} ta`;
  const list = document.getElementById("cabinet-res-list");
  if (myBooks.length === 0) { list.innerHTML = `<div class="p-8 rounded-2xl bg-slate-50 border border-slate-200/70 text-center"><p class="font-bold text-navy">Hozircha faol bronlar yo'q</p><p class="text-xs text-slate-500 mt-1">Katalogdan istalgan mavjud kitobni tanlab 2 soatga bron qiling.</p></div>`; }
  else {
    list.innerHTML = myBooks.map(b => `
<div class="p-4 rounded-2xl border border-slate-200/80 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:border-gold/50 transition-colors">
<div>
<h4 class="font-bold text-navy">${escapeHtml(b.title)}</h4>
<p class="text-xs text-slate-500 mt-0.5">${escapeHtml(b.author)} · 📍 <span class="font-bold text-gold-dark">${escapeHtml(b.location)}</span></p>
${b.pickup_status === 'picked_up' ? '<p class="text-xs text-emerald-600 font-bold mt-1">✅ Olingan · 10 kun ichida qaytaring</p>' : ''}
</div>
<div class="flex gap-2 shrink-0">
${b.pickup_status !== 'picked_up' ? `<button type="button" onclick="pickupBook(${b.id})" class="px-4 py-2 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors">📥 Olib ketish</button>` : ''}
<button type="button" onclick="cancelReservation(${b.id})" class="px-4 py-2 rounded-full border border-rose-300 text-rose-600 hover:bg-rose-500 hover:text-white text-xs font-bold transition-colors">Bekor qilish</button>
</div>
</div>
`).join("");
  }
  const queueSection = document.getElementById("cabinet-queue-section");
  if (queueSection) {
    if (state.myQueue && state.myQueue.length > 0) {
      queueSection.classList.remove("hidden");
      document.getElementById("cabinet-queue-count").textContent = `${state.myQueue.length} ta`;
      document.getElementById("cabinet-queue-list").innerHTML = state.myQueue.map(q => `<div class="p-4 rounded-2xl border border-blue-200/80 bg-blue-50/30 flex flex-col sm:flex-row sm:items-center justify-between gap-4"><div><h4 class="font-bold text-navy">${escapeHtml(q.title)}</h4><p class="text-xs text-slate-500 mt-0.5">${escapeHtml(q.author)} · Navbatdagi o'rningiz: <span class="font-bold text-blue-600">${q.position}</span></p></div><button type="button" onclick="leaveQueue(${q.book_id})" class="px-4 py-2 rounded-full border border-blue-300 text-blue-600 hover:bg-blue-500 hover:text-white text-xs font-bold transition-colors shrink-0">Navbatdan chiqish</button></div>`).join("");
    } else { queueSection.classList.add("hidden"); }
  }
}"""

# Yangi: role'ga qarab ajratilgan
new_func = """function renderCabinetView() {
  setTimeout(loadProfile, 100);
  setTimeout(loadMyLoans, 200);
  if (!state.user) return;
  const role = state.user.role;
  const isAdmin = role === "admin" || role === "super_admin";
  document.getElementById("cabinet-fullname").textContent = state.user.full_name || state.user.username;
  const roleText = isAdmin ? "Kutubxonachi" : "Talaba";
  document.getElementById("cabinet-subtitle").textContent = `@${state.user.username} · ${roleText}`;
  document.getElementById("cabinet-nfc-uid").textContent = state.user.nfc_uid || `NFC-KB-2026-0${state.user.id || 1}`;
  const myBooks = state.books.filter(b => isMine(b));
  document.getElementById("cabinet-res-count").textContent = `${myBooks.length} ta`;
  const list = document.getElementById("cabinet-res-list");
  if (myBooks.length === 0) { list.innerHTML = `<div class="p-8 rounded-2xl bg-slate-50 border border-slate-200/70 text-center"><p class="font-bold text-navy">Hozircha faol bronlar yo'q</p><p class="text-xs text-slate-500 mt-1">Katalogdan istalgan mavjud kitobni tanlab 2 soatga bron qiling.</p></div>`; }
  else {
    list.innerHTML = myBooks.map(b => `
<div class="p-4 rounded-2xl border border-slate-200/80 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:border-gold/50 transition-colors">
<div>
<h4 class="font-bold text-navy">${escapeHtml(b.title)}</h4>
<p class="text-xs text-slate-500 mt-0.5">${escapeHtml(b.author)} · 📍 <span class="font-bold text-gold-dark">${escapeHtml(b.location)}</span></p>
${b.pickup_status === 'picked_up' ? '<p class="text-xs text-emerald-600 font-bold mt-1">✅ Olingan · 10 kun ichida qaytaring</p>' : ''}
</div>
<div class="flex gap-2 shrink-0">
${b.pickup_status !== 'picked_up' ? `<button type="button" onclick="pickupBook(${b.id})" class="px-4 py-2 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors">📥 Olib ketish</button>` : ''}
<button type="button" onclick="cancelReservation(${b.id})" class="px-4 py-2 rounded-full border border-rose-300 text-rose-600 hover:bg-rose-500 hover:text-white text-xs font-bold transition-colors">Bekor qilish</button>
</div>
</div>
`).join("");
  }
  const queueSection = document.getElementById("cabinet-queue-section");
  if (queueSection) {
    if (!isAdmin && state.myQueue && state.myQueue.length > 0) {
      queueSection.classList.remove("hidden");
      document.getElementById("cabinet-queue-count").textContent = `${state.myQueue.length} ta`;
      document.getElementById("cabinet-queue-list").innerHTML = state.myQueue.map(q => `<div class="p-4 rounded-2xl border border-blue-200/80 bg-blue-50/30 flex flex-col sm:flex-row sm:items-center justify-between gap-4"><div><h4 class="font-bold text-navy">${escapeHtml(q.title)}</h4><p class="text-xs text-slate-500 mt-0.5">${escapeHtml(q.author)} · Navbatdagi o'rningiz: <span class="font-bold text-blue-600">${q.position}</span></p></div><button type="button" onclick="leaveQueue(${q.book_id})" class="px-4 py-2 rounded-full border border-blue-300 text-blue-600 hover:bg-blue-500 hover:text-white text-xs font-bold transition-colors shrink-0">Navbatdan chiqish</button></div>`).join("");
    } else { queueSection.classList.add("hidden"); }
  }
}"""

if old_func in c:
    c = c.replace(old_func, new_func, 1)
    print("[OK] renderCabinetView role'ga qarab ajratildi")
else:
    print("[WARN] Eski funksiya topilmadi - qo'lda tekshirish kerak")

F.write_text(c, encoding="utf-8")
print("✅ Kabinet role'ga qarab ajratildi")
