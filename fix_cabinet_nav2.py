from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Regex bilan handleCabinetNav ni topish (har qanday formatda)
pattern = re.compile(
    r'function handleCabinetNav\(\)\s*\{[^}]*\}',
    re.DOTALL
)

new_func = '''function handleCabinetNav() {
  if (!state.user) { openLoginModal("Mening kabinetim boʼlimiga kirish uchun tizimga kiring."); return; }
  const role = state.user.role;
  if (role === "admin" || role === "super_admin") {
    switchView("admin");
  } else {
    switchView("cabinet");
  }
}'''

if pattern.search(c):
    c = pattern.sub(new_func, c, 1)
    F.write_text(c, encoding="utf-8")
    print("[OK] handleCabinetNav regex bilan tuzatildi")
else:
    print("[WARN] handleCabinetNav umuman topilmadi")
