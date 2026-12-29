from pathlib import Path

F = Path("frontend/app.js")
c = F.read_text(encoding="utf-8")

# loadMyQueue ni topish
start_marker = "window.loadMyQueue = async function ()"
start_idx = c.find(start_marker)

if start_idx == -1:
    print("[WARN] app.js da loadMyQueue topilmadi")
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

    new_func = '''window.loadMyQueue = async function () {
    const state = getState();
    if (!state || !state.token) return;
    // Demo token bilan backend'ga so'rov yubormaslik
    if (state.token.startsWith("demo-")) {
      state.myQueue = [];
      return;
    }
    try {
      const res = await fetch(`${API_BASE}/queue/my`, {
        headers: { "Authorization": `Bearer ${state.token}` }
      });
      if (res.ok) {
        state.myQueue = await res.json();
      }
    } catch (_) {}
  };'''

    c = c[:start_idx] + new_func + c[end_idx:]
    F.write_text(c, encoding="utf-8")
    print("[OK] app.js loadMyQueue tuzatildi")
