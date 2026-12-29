from pathlib import Path
F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# === TUZATISH 1: loadBooks ni yopish (yo'qolgan }) ===
old1 = "}, 280);\nfunction renderSkeletons() {"
new1 = "}, 280);\n}\nfunction renderSkeletons() {"
assert old1 in c, "XATO: loadBooks bloki topilmadi"
c = c.replace(old1, new1, 1)
print("[1] loadBooks yopildi (+})")

# === TUZATISH 2: renderDailyRecommendation qo'shish ===
rec = '''function renderDailyRecommendation() {
const box = document.getElementById("daily-rec-box");
if (!box) return;
const book = state.books.find(b => b.is_available && b.rating >= 4.9) || state.books[0];
if (!book) return;
box.innerHTML = `<div class="flex gap-3.5 items-start"><div onclick="openBookDetailById(${book.id})" class="cursor-pointer hardcover-book w-[76px] h-[110px] p-1.5 shrink-0"><div class="hardcover-inner-frame h-full rounded p-1 flex flex-col items-center justify-center text-center"><span class="font-serif text-[10px] font-bold text-white leading-tight line-clamp-3">${escapeHtml(book.title)}</span></div></div><div class="flex-1 min-w-0"><h4 onclick="openBookDetailById(${book.id})" class="cursor-pointer font-bold text-sm text-navy hover:text-gold-dark line-clamp-2">${escapeHtml(book.title)}</h4><p class="text-xs text-slate-500 mt-0.5 truncate">${escapeHtml(book.author)}</p><div class="text-xs font-bold text-gold-dark mt-1">★★★★★ ${book.rating.toFixed(1)}</div><button type="button" onclick="openBookDetailById(${book.id})" class="mt-3 w-full py-2 rounded-full bg-navy/5 hover:bg-navy hover:text-white text-navy text-xs font-bold transition-colors">Batafsil korish</button></div></div>`;
}

'''
old2 = "function openBookDetailById(bookId) {"
assert old2 in c, "XATO: openBookDetailById topilmadi"
c = c.replace(old2, rec + old2, 1)
print("[2] renderDailyRecommendation qo'shildi")

F.write_text(c, encoding="utf-8")
print("✅ TAYYOR")
