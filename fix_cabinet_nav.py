from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# handleCabinetNav ni role'ga qarab ajratish
old_nav = 'function handleCabinetNav() { if (!state.user) { openLoginModal("Mening kabinetim bo\'limiga kirish uchun tizimga kiring."); return; } switchView("cabinet"); }'

new_nav = '''function handleCabinetNav() {
  if (!state.user) { openLoginModal("Mening kabinetim bo\'limiga kirish uchun tizimga kiring."); return; }
  const role = state.user.role;
  if (role === "admin" || role === "super_admin") {
    switchView("admin");
  } else {
    switchView("cabinet");
  }
}'''

if old_nav in c:
    c = c.replace(old_nav, new_nav, 1)
    print("[OK] handleCabinetNav role'ga qarab ajratildi")
else:
    print("[WARN] handleCabinetNav topilmadi - boshqa formatda")

F.write_text(c, encoding="utf-8")
print("✅ Kabinet navigatsiya tuzatildi")
