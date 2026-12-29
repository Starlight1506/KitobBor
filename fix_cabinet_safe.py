from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# handleCabinetNav ni topish
start_marker = "function handleCabinetNav()"
start_idx = c.find(start_marker)

if start_idx == -1:
    print("[WARN] handleCabinetNav topilmadi")
else:
    # Ochuvchi { ni topish
    brace_start = c.find("{", start_idx)
    if brace_start == -1:
        print("[WARN] { topilmadi")
    else:
        # Balanced braces - to'liq funksiya tanasini topish
        depth = 0
        end_idx = brace_start
        for i in range(brace_start, len(c)):
            if c[i] == "{":
                depth += 1
            elif c[i] == "}":
                depth -= 1
                if depth == 0:
                    end_idx = i + 1
                    break
        
        # Yangi funksiya
        new_func = '''function handleCabinetNav() {
  if (!state.user) { openLoginModal("Mening kabinetim boʼlimiga kirish uchun tizimga kiring."); return; }
  const role = state.user.role;
  if (role === "admin" || role === "super_admin") {
    switchView("admin");
  } else {
    switchView("cabinet");
  }
}'''
        
        c = c[:start_idx] + new_func + c[end_idx:]
        F.write_text(c, encoding="utf-8")
        print("[OK] handleCabinetNav to'liq almashtirildi")

print("✅ Tayyor")
