from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. DUPLIKAT QISMINI OLIB TASHLASH =====
# Ikkinchi "window.state = state;" dan oxirgi "</script>" gacha
first_state = c.find("window.state = state;\ndocument.addEventListener(\"DOMContentLoaded\"")
if first_state != -1:
    second_state = c.find("window.state = state;\ndocument.addEventListener(\"DOMContentLoaded\"", first_state + 10)
    if second_state != -1:
        # Ikkinchi nusxadan oxirgi </script> gacha o'chirish
        last_script_end = c.rfind("</script>")
        if last_script_end != -1:
            c = c[:second_state] + c[last_script_end + len("</script>"):]
            done.append("✓ Duplikat <script> qismi olib tashlandi")
        else:
            done.append("❌ </script> topilmadi")
    else:
        done.append("ℹ Duplikat topilmadi")
else:
    done.append("❌ Birinchi state topilmadi")

# ===== 2. TRANSLATIONS OBYEKTINI TUZATISH =====
# cat_all dan keyin vergul qo'shish
c = c.replace('cat_all: "Barchasi"\n    nfc_feature:', 'cat_all: "Barchasi",\n    nfc_feature:')
c = c.replace('cat_all: "All"\n    nfc_feature:', 'cat_all: "All",\n    nfc_feature:')
done.append("✓ Translations vergullari tuzatildi")

# Duplikat kalitlarni olib tashlash (btn_browse, status_available, status_reserved, sort_popular)
# Faqat birinchi uchraganini qoldirish
for key in ['btn_browse', 'status_available', 'status_reserved', 'sort_popular']:
    pattern = f'{key}:'
    count = c.count(pattern)
    if count > 3:  # 3 tildan ko'p bo'lsa
        # Ikkinchi uchraganini topish va o'chirish
        first = c.find(pattern)
        second = c.find(pattern, first + 10)
        if second != -1:
            # Qatorni topish
            line_start = c.rfind('\n', 0, second) + 1
            line_end = c.find('\n', second)
            if line_start != -1 and line_end != -1:
                c = c[:line_start] + c[line_end+1:]
                done.append(f"✓ Duplikat '{key}' olib tashlandi")

# ===== 3. TOGGLE BOOK AVAILABILITY NI HYBRID QILISH =====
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
  let overrides = {};
  try { overrides = JSON.parse(localStorage.getItem('kb_overrides') || '{}'); } catch(_) {}
  overrides[bookId] = { is_available: book.is_available, reserved_by: book.reserved_by };
  localStorage.setItem('kb_overrides', JSON.stringify(overrides));
} else {
  let overrides = {};
  try { overrides = JSON.parse(localStorage.getItem('kb_overrides') || '{}'); } catch(_) {}
  delete overrides[bookId];
  localStorage.setItem('kb_overrides', JSON.stringify(overrides));
}
renderAdminView(); renderBooks();
showToast(`"${book.title}" — ${book.is_available ? 'Mavjud' : 'Band'} deb belgilandi.`, "info");
}'''

if old_toggle in c:
    c = c.replace(old_toggle, new_toggle, 1)
    done.append("✓ toggleBookAvailability: hybrid (backend + localStorage)")
else:
    done.append("⚠ toggleBookAvailability topilmadi — qo'lda tekshiring")

# ===== 4. LOADBOOKS GA OVERRIDE QO'LLASH =====
old_load = 'state.books = list.length > 0 ? list.map((b, i) => normalizeBook(b, i)) : structuredClone(DEMO_BOOKS);'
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

if old_load in c:
    c = c.replace(old_load, new_load, 1)
    done.append("✓ loadBooks: override qo'llandi")
else:
    done.append("⚠ loadBooks topilmadi")

# ===== 5. STATE GA KB_OVERRIDES QO'SHISH =====
old_state = '''myQueue: []
};'''
new_state = '''myQueue: [],
  kb_overrides: {}
};'''
if old_state in c and 'kb_overrides' not in c.split('const state = {')[1][:500]:
    c = c.replace(old_state, new_state, 1)
    done.append("✓ state.kb_overrides qo'shildi")

# ===== 6. RESTORESESSION GA OVERRIDE YUKLASH =====
old_restore = 'if (timers) state.reservationTimers = JSON.parse(timers);'
new_restore = '''if (timers) state.reservationTimers = JSON.parse(timers);
    try { state.kb_overrides = JSON.parse(localStorage.getItem("kb_overrides") || "{}"); } catch(_) {}'''
if old_restore in c and 'kb_overrides' not in c.split('function restoreSession')[1][:500]:
    c = c.replace(old_restore, new_restore, 1)
    done.append("✓ restoreSession: kb_overrides yuklandi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
