from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# loadMyQueue funksiyasini tuzatish - demo token bilan so'rov yubormaslik
old_queue = """async function loadMyQueue() {
  const state = window.state;
  if (!state || !state.token) return;"""

new_queue = """async function loadMyQueue() {
  const state = window.state;
  if (!state || !state.token) return;
  // Demo token bilan backend'ga so'rov yubormaslik
  if (state.token.startsWith("demo-")) {
    state.myQueue = [];
    return;
  }"""

if old_queue in c:
    c = c.replace(old_queue, new_queue, 1)
    print("[OK] loadMyQueue demo token tekshiruvi qo'shildi")
else:
    print("[WARN] loadMyQueue topilmadi")

# loadMyLoans uchun ham qo'shish
old_loans = """async function loadMyLoans() {
  const state = window.state;
  if (!state || !state.token) return;"""

new_loans = """async function loadMyLoans() {
  const state = window.state;
  if (!state || !state.token) return;
  // Demo token bilan backend'ga so'rov yubormaslik
  if (state.token.startsWith("demo-")) {
    const list = document.getElementById("loans-history-list");
    if (list) list.innerHTML = '<div class="p-6 rounded-xl bg-slate-50 text-center text-sm text-slate-500">Demo rejimda oʼqish tarixi mavjud emas</div>';
    return;
  }"""

if old_loans in c:
    c = c.replace(old_loans, new_loans, 1)
    print("[OK] loadMyLoans demo token tekshiruvi qo'shildi")
else:
    print("[WARN] loadMyLoans topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Demo rejim tuzatildi")
