from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. state ga kb_overrides qo'shish =====
old_state = '''myQueue: []
};'''
new_state = '''myQueue: [],
  kb_overrides: {}
};'''
if old_state in c and 'kb_overrides' not in c:
    c = c.replace(old_state, new_state, 1)
    done.append("✓ state.kb_overrides qo'shildi")

# ===== 2. restoreSession ga override yuklash =====
old_restore = 'if (timers) state.reservationTimers = JSON.parse(timers);'
new_restore = '''if (timers) state.reservationTimers = JSON.parse(timers);
    try { state.kb_overrides = JSON.parse(localStorage.getItem("kb_overrides") || "{}"); } catch(_) {}'''
if old_restore in c and 'kb_overrides' not in c.split('restoreSession')[1][:500]:
    c = c.replace(old_restore, new_restore, 1)
    done.append("✓ restoreSession: kb_overrides yuklandi")

# ===== 3. applyOverrides funksiyasi + loadBooks da qo'llash =====
# normalizeBook dan keyin qo'shish
old_normalize_end = "};\n}\nasync function loadBooks()"
new_normalize_end = '''};
}
function applyOverrides(book) {
  const o = state.kb_overrides && state.kb_overrides[book.id];
  if (o) { book.is_available = o.is_available; book.reserved_by = o.reserved_by || null; }
  return book;
}
async function loadBooks()'''
if old_normalize_end in c and 'applyOverrides' not in c:
    c = c.replace(old_normalize_end, new_normalize_end, 1)
    done.append("✓ applyOverrides() funksiyasi qo'shildi")

# loadBooks ichida override qo'llash
old_books_assign = 'state.books = list.length > 0 ? list.map((b, i) => normalizeBook(b, i)) : structuredClone(DEMO_BOOKS);'
new_books_assign = 'state.books = list.length > 0 ? list.map((b, i) => applyOverrides(normalizeBook(b, i))) : structuredClone(DEMO_BOOKS).map(applyOverrides);'
if old_books_assign in c:
    c = c.replace(old_books_assign, new_books_assign, 1)
    done.append("✓ loadBooks: override qo'llandi")

# ===== 4. toggleBookAvailability ni hybrid qilish =====
old_toggle = '''async function toggleBookAvailability(bookId) {
const book = state.books.find(b => b.id === bookId);
if (!book) return;
if (state.isOnline && state.token) { try { await fetchWithTimeout(`${API_BASE}/books/${bookId}/toggle`, { method: "PATCH", headers: { "Authorization": `Bearer ${state.token}` } }, 5000); } catch (_) {} }
book.is_available = !book.is_available;
if (book.is_available) book.reserved_by = null;
renderAdminView(); renderBooks();
showToast(`"${book.title}" — ${book.is_available ? 'Mavjud' : 'Band'} deb belgilandi.`, "info");
}'''

new_toggle = '''async function toggleBookAvailability(bookId) {
const book = state.books.find(b => b.id === bookId);
if (!book) return;
let backendOk = false;
if (state.isOnline && state.token) {
  try {
    const res = await fetchWithTimeout(`${API_BASE}/books/${bookId}/toggle`, { method: "PATCH", headers: { "Authorization": `Bearer ${state.token}` } }, 5000);
    backendOk = res.ok;
  } catch (_) {}
}
book.is_available = !book.is_available;
if (book.is_available) book.reserved_by = null;
if (!backendOk) {
  state.kb_overrides[bookId] = { is_available: book.is_available, reserved_by: book.reserved_by };
  try { localStorage.setItem("kb_overrides", JSON.stringify(state.kb_overrides)); } catch(_) {}
} else {
  delete state.kb_overrides[bookId];
  try { localStorage.removeItem("kb_overrides"); } catch(_) {}
}
renderAdminView(); renderBooks();
showToast(`"${book.title}" — ${book.is_available ? 'Mavjud' : 'Band'} deb belgilandi.`, "info");
}'''

if old_toggle in c:
    c = c.replace(old_toggle, new_toggle, 1)
    done.append("✓ toggleBookAvailability: hybrid (backend + localStorage)")
else:
    done.append("⚠ toggleBookAvailability topilmadi — qo'lda tekshiring")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
