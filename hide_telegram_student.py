from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# renderCabinetView funksiyasida Telegram bo'limini yashirish
old_cabinet = 'function renderCabinetView() {'

new_cabinet = '''function renderCabinetView() {
  if (!state.user) return;
  const isAdmin = state.user.role === "admin" || state.user.role === "super_admin";
  const telegramSection = document.querySelector('[data-section="telegram"]');
  if (telegramSection) telegramSection.style.display = isAdmin ? "block" : "none";'''

if old_cabinet in c:
    c = c.replace(old_cabinet, new_cabinet, 1)
    print("[OK] renderCabinetView yangilandi")

# Telegram bo'limiga data-section qo'shish
old_telegram = '<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">\n  <div class="flex items-center justify-between mb-5">\n    <h3 class="font-bold text-lg text-navy">📱 Telegram ulanish</h3>'
new_telegram = '<div data-section="telegram" class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">\n  <div class="flex items-center justify-between mb-5">\n    <h3 class="font-bold text-lg text-navy">📱 Telegram ulanish</h3>'

if old_telegram in c:
    c = c.replace(old_telegram, new_telegram, 1)
    print("[OK] Telegram bo'limiga data-section qo'shildi")

F.write_text(c, encoding="utf-8")
print("✅ Telegram talabaga yashirildi")
