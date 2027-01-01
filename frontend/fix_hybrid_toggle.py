import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. toggleBookAvailability funksiyasini almashtirish
old_toggle = r'''async function toggleBookAvailability\(bookId\) \{
const book = state\.books\.find\(b => b\.id === bookId\);
if \(!book\) return;
if \(state\.isOnline && state\.token\) \{ try \{ await fetchWithTimeout\(`\$\{API_BASE\}/books/\$\{bookId\}/toggle`, \{ method: "PATCH", headers: \{ "Authorization": `Bearer \$\{state\.token\}` \} \}, 5000\); \} catch \(_\) \{\} \}
book\.is_available = !book\.is_available;
if \(book\.is_available\) book\.reserved_by = null;
renderAdminView\(\); renderBooks\(\);
showToast\(`"\$\{book\.title\}" — \$\{book\.is_available \? 'Mavjud' : 'Band'\} deb belgilandi\.`, "info"\);
\}'''

new_toggle = '''async function toggleBookAvailability(bookId) {
const book = state.books.find(b => b.id === bookId);
if (!book) return;

let backendOk = false;
if (state.isOnline && state.token) {
  try {
    const res = await fetchWithTimeout(`${API_BASE}/books/${bookId}/toggle`, {
      method: "PATCH",
      headers: { "Authorization": `Bearer ${state.token}` }
    }, 5000);
    backendOk = res.ok;
  } catch (err) {
    console.log('Backend xatosi:', err);
  }
}

book.is_available = !book.is_available;
if (book.is_available) book.reserved_by = null;

// Hybrid saqlash: backend ishlasa backend, ishlamasa localStorage
if (!backendOk) {
  let overrides = {};
  try { overrides = JSON.parse(localStorage.getItem('kb_overrides') || '{}'); } catch(_) {}
  overrides[bookId] = { is_available: book.is_available, reserved_by: book.reserved_by };
  localStorage.setItem('kb_overrides', JSON.stringify(overrides));
  console.log('localStorage ga saqlandi:', overrides);
} else {
  let overrides = {};
  try { overrides = JSON.parse(localStorage.getItem('kb_overrides') || '{}'); } catch(_) {}
  delete overrides[bookId];
  localStorage.setItem('kb_overrides', JSON.stringify(overrides));
}

renderAdminView();
renderBooks();
showToast(`"${book.title}" — ${book.is_available ? 'Mavjud' : 'Band'} deb belgilandi.`, "info");
}'''

content = re.sub(old_toggle, new_toggle, content, flags=re.DOTALL)

# 2. loadBooks funksiyasiga localStorage'dan o'qish qo'shish
old_load = r'''state\.books = list\.length > 0 \? list\.map\(\(b, i\) => normalizeBook\(b, i\)\) : structuredClone\(DEMO_BOOKS\);'''

new_load = '''state.books = list.length > 0 ? list.map((b, i) => normalizeBook(b, i)) : structuredClone(DEMO_BOOKS);
// localStorage'dan override'larni qo'llash
try {
  const overrides = JSON.parse(localStorage.getItem('kb_overrides') || '{}');
  state.books.forEach(book => {
    if (overrides[book.id]) {
      book.is_available = overrides[book.id].is_available;
      book.reserved_by = overrides[book.id].reserved_by;
    }
  });
} catch(_) {}'''

content = re.sub(old_load, new_load, content)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Hybrid toggleBookAvailability qo'shildi")
