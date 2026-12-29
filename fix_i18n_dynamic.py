from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. setLanguage() funksiyasini topish va kengaytirish =====
# setLanguage() oxiriga renderCategories() va renderBooks() qo'shamiz
old_setlang_end = """  updateLangSelector();
}"""

new_setlang_end = """  updateLangSelector();
  
  // Dinamik qismlarni qayta render qilish
  if (typeof renderCategories === 'function') renderCategories();
  if (typeof renderBooks === 'function') renderBooks();
  if (typeof renderNFCPanel === 'function') renderNFCPanel();
}"""

if old_setlang_end in c:
    c = c.replace(old_setlang_end, new_setlang_end, 1)
    done.append("setLanguage() dinamik render qo'shildi")
else:
    done.append("WARN: setLanguage() oxiri topilmadi")

# ===== 2. Kategoriyalar obyektidagi "Barchasi" ni dinamik qilish =====
# 1044-qator: { id: "all", label: "Barchasi", ... }
# Bu yerda label ni tarjima qilish kerak
old_cat_all = '{ id: "all", label: "Barchasi",'
new_cat_all = '{ id: "all", label: translations[currentLang]?.all || "Barchasi",'
if old_cat_all in c:
    c = c.replace(old_cat_all, new_cat_all, 1)
    done.append("Kategoriya 'Barchasi' dinamik tarjima")

# ===== 3. selectedCategory default qiymatini dinamik qilish =====
# 1064-qator: selectedCategory: "Barchasi",
old_selected = 'selectedCategory: "Barchasi",'
new_selected = 'selectedCategory: "all",'
if old_selected in c:
    c = c.replace(old_selected, new_selected, 1)
    done.append("selectedCategory default 'all' ga o'zgartirildi")

# ===== 4. renderCategories() ichidagi "Barchasi" ni tarjima qilish =====
# 1209-qator: const count = cat.id === "Barchasi" ? ...
old_cat_check = 'cat.id === "Barchasi"'
new_cat_check = 'cat.id === "all"'
if old_cat_check in c:
    c = c.replace(old_cat_check, new_cat_check, 1)
    done.append("renderCategories() 'Barchasi' tekshiruvi 'all' ga o'zgartirildi")

# 1216-qator: state.selectedCategory = id; renderCategories();
# Bu yerda id "all" bo'lishi kerak
old_select_cat = 'state.selectedCategory = id; renderCategories();'
new_select_cat = 'state.selectedCategory = id; renderCategories();'
# Bu o'zgarmaydi, chunki id allaqachon "all"

# 1220-qator: resetFilters()
old_reset = 'state.selectedCategory = "Barchasi";'
new_reset = 'state.selectedCategory = "all";'
if old_reset in c:
    c = c.replace(old_reset, new_reset, 1)
    done.append("resetFilters() 'Barchasi' → 'all'")

# 1265-qator: renderBooks() ichida
old_book_cat = 'state.selectedCategory === "Barchasi"'
new_book_cat = 'state.selectedCategory === "all"'
if old_book_cat in c:
    c = c.replace(old_book_cat, new_book_cat, 1)
    done.append("renderBooks() 'Barchasi' tekshiruvi 'all' ga o'zgartirildi")

# ===== 5. NFC panel matnlarini to'liq data-i18n bilan bog'lash =====
# 604-qator: NFC karta orqali kutubxonada 3 soniyada olib ketish
old_nfc_feature = '<span class="text-[11px] font-medium text-slate-600">NFC karta orqali kutubxonada 3 soniyada olib ketish</span>'
new_nfc_feature = '<span class="text-[11px] font-medium text-slate-600" data-i18n="nfc_feature">NFC karta orqali kutubxonada 3 soniyada olib ketish</span>'
if old_nfc_feature in c:
    c = c.replace(old_nfc_feature, new_nfc_feature, 1)
    done.append("NFC feature matni data-i18n bilan bog'landi")

# 641-qator: Faol bron qilingan kitoblar
old_active_reservations = '<h3 class="font-bold text-lg text-navy">Faol bron qilingan kitoblar</h3>'
new_active_reservations = '<h3 class="font-bold text-lg text-navy" data-i18n="active_reservations">Faol bron qilingan kitoblar</h3>'
if old_active_reservations in c:
    c = c.replace(old_active_reservations, new_active_reservations, 1)
    done.append("Active reservations sarlavhasi data-i18n bilan bog'landi")

# ===== 6. Translations obyektiga yangi kalitlar qo'shish =====
# nfc_feature va active_reservations kalitlarini qo'shamiz
old_uz_scanner = 'scanner: "Skaner"'
new_uz_scanner = 'scanner: "Skaner",\n    nfc_feature: "NFC karta orqali kutubxonada 3 soniyada olib ketish",\n    active_reservations: "Faol bron qilingan kitoblar"'
if old_uz_scanner in c and 'nfc_feature:' not in c:
    c = c.replace(old_uz_scanner, new_uz_scanner, 1)
    done.append("O'zbek tiliga nfc_feature va active_reservations qo'shildi")

old_ru_scanner = 'scanner: "Сканер"'
new_ru_scanner = 'scanner: "Сканер",\n    nfc_feature: "Забирайте книги через NFC карту за 3 секунды",\n    active_reservations: "Активные бронирования"'
if old_ru_scanner in c and 'nfc_feature:' not in c.split('scanner: "Сканер"')[1][:200]:
    c = c.replace(old_ru_scanner, new_ru_scanner, 1)
    done.append("Rus tiliga nfc_feature va active_reservations qo'shildi")

old_en_scanner = 'scanner: "Scanner"'
new_en_scanner = 'scanner: "Scanner",\n    nfc_feature: "Pick up books via NFC card in 3 seconds",\n    active_reservations: "Active Reservations"'
if old_en_scanner in c and 'nfc_feature:' not in c.split('scanner: "Scanner"')[1][:200]:
    c = c.replace(old_en_scanner, new_en_scanner, 1)
    done.append("Ingliz tiliga nfc_feature va active_reservations qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
