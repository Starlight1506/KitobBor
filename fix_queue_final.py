from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

start_marker = "async function loadMyQueue()"
start_idx = c.find(start_marker)

if start_idx == -1:
    print("[WARN] loadMyQueue topilmadi")
else:
    brace_start = c.find("{", start_idx)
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

    new_func = '''async function loadMyQueue() {
  if (!state.token) return;
  if (state.token.startsWith("demo-")) { state.myQueue = []; return; }
  try {
    const res = await fetch(`${API_BASE}/queue/my`, { headers: { "Authorization": `Bearer ${state.token}` } });
    if (res.ok) state.myQueue = await res.json();
  } catch (_) {}
}'''

    c = c[:start_idx] + new_func + c[end_idx:]
    F.write_text(c, encoding="utf-8")
    print("[OK] loadMyQueue to'liq almashtirildi (demo tekshiruvi bilan)")
