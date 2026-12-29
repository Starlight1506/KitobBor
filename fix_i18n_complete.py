from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. Statik matnlarga data-i18n qo'shish =====
replacements = [
    # Hero tugmalari
    ('>Katalogni koʼrish<', ' data-i18n="btn_browse">Katalogni koʼrish<'),
    # Hero sarlavha
    ('>ga Xush Kelibsiz<', ' data-i18n="hero_title_2">ga Xush Kelibsiz<'),
    # Filtrlar
    ('>Faqat mavjudlari<', ' data-i18n="filter_available">Faqat mavjudlari<'),
    ('>Top reyting (4.8+)<', ' data-i18n="filter_top_rated">Top reyting (4.8+)<'),
    # KATEGORIYALAR sarlavhasi (faqat birinchi uchraganini)
    ('>KATEGORIYALAR<', ' data-i18n="categories_title">KATEGORIYALAR<'),
    # NFC bog'lash
    ('>📡 NFC karta bogʼlash<', ' data-i18n="nfc_bind">📡 NFC karta bogʼlash<'),
    # Mavjud (statik)
    ('>Mavjud<', ' data-i18n="status_available">Mavjud<'),
    # Mavjudlik (jadval sarlavhasi)
    ('>Mavjudlik<', ' data-i18n="availability">Mavjudlik<'),
]

for old, new in replacements:
    if old in c and new not in c:
        c = c.replace(old, new, 1)
        done.append(f"Statik: {old[1:-1]} → data-i18n qo'shildi")

# ===== 2. <option> ichidagi <span> ni tozalash =====
# 527-qator: <option value="available"><span data-i18n="status_available">Mavjud</span>lari oldin</option>
old_option = '<option value="available"><span data-i18n="status_available">Mavjud</span>lari oldin</option>'
new_option = '<option value="available" data-i18n-option="available_first">Mavjudlari oldin</option>'
if old_option in c:
    c = c.replace(old_option, new_option, 1)
    done.append("Option ichidagi <span> tozalandi, data-i18n-option qo'shildi")

# Option'larga data-i18n qo'shish
old_popular = '<option value="popular">Ommabop</option>'
new_popular = '<option value="popular" data-i18n-option="sort_popular">Ommabop</option>'
if old_popular in c:
    c = c.replace(old_popular, new_popular, 1)
    done.append("Option 'popular' ga data-i18n qo'shildi")

old_alpha = '<option value="alpha">Alifbo boʼyicha</option>'
new_alpha = '<option value="alpha" data-i18n-option="sort_alpha">Alifbo boʼyicha</option>'
if old_alpha in c:
    c = c.replace(old_alpha, new_alpha, 1)
    done.append("Option 'alpha' ga data-i18n qo'shildi")

# ===== 3. translateLabel() yordamchi funksiyasi (TDZ-siz) =====
# Bu funksiya render paytida chaqiriladi, translations allaqachon mavjud
if "function translateLabel" not in c:
    js_translate = '''
// ===== TARJIMA YORDAMCHI (TDZ-siz, render paytida ishlaydi) =====
function translateLabel(key, fallback) {
  try {
    return (translations[currentLang] && translations[currentLang][key]) || fallback;
  } catch(e) { return fallback; }
}
'''
    # setLanguage oldiga qo'shamiz
    sl = c.find("function setLanguage(lang)")
    if sl != -1:
        c = c[:sl] + js_translate + "\n" + c[sl:]
        done.append("translateLabel() yordamchi qo'shildi")

# ===== 4. setLanguage() ichiga option tarjimasini qo'shish =====
old_setlang = """  updateLangSelector();
  
  // Dinamik qismlarni qayta render qilish
  if (typeof renderCategories === 'function') renderCategories();
  if (typeof renderBooks === 'function') renderBooks();
  if (typeof renderNFCPanel === 'function') renderNFCPanel();
}"""

new_setlang = """  updateLangSelector();
  
  // Option'larni tarjima qilish
  document.querySelectorAll('[data-i18n-option]').forEach(el => {
    const key = el.getAttribute('data-i18n-option');
    if (translations[currentLang] && translations[currentLang][key]) {
      el.textContent = translations[currentLang][key];
    }
  });
  
  // Dinamik qismlarni qayta render qilish
  if (typeof renderCategories === 'function') renderCategories();
  if (typeof renderBooks === 'function') renderBooks();
  if (typeof renderNFCPanel === 'function') renderNFCPanel();
}"""

if old_setlang in c:
    c = c.replace(old_setlang, new_setlang, 1)
    done.append("setLanguage() ichiga option tarjimasi qo'shildi")

# ===== 5. renderCategories() ichida cat.label ni tarjima qilish =====
old_cat_label = '<span class="truncate">${cat.label}</span>'
new_cat_label = '<span class="truncate">${translateLabel(cat.id === "all" ? "all" : "cat_" + cat.id, cat.label)}</span>'
if old_cat_label in c:
    c = c.replace(old_cat_label, new_cat_label, 1)
    done.append("renderCategories() cat.label tarjima qilindi")

# ===== 6. translations obyektiga yangi kalitlar qo'shish =====
new_keys_uz = '''    scanner: "Skaner",
    nfc_feature: "NFC karta orqali kutubxonada 3 soniyada olib ketish",
    active_reservations: "Faol bron qilingan kitoblar",
    hero_title_2: "ga Xush Kelibsiz",
    btn_browse: "Katalogni ko'rish",
    filter_available: "Faqat mavjudlari",
    filter_top_rated: "Top reyting (4.8+)",
    sort_popular: "Ommabop",
    sort_alpha: "Alifbo bo'yicha",
    sort_available: "Mavjudlari oldin",
    nfc_bind: "📡 NFC karta bog'lash",
    availability: "Mavjudlik",
    status_available: "Mavjud",
    status_reserved: "Band",
    popular_badge: "Ommabop",
    ta_bosh: "ta bo'sh",
    band_count: "band",
    cat_all: "Barchasi"'''

old_uz_scanner = '    scanner: "Skaner",'
if old_uz_scanner in c and 'hero_title_2:' not in c:
    c = c.replace(old_uz_scanner, new_keys_uz, 1)
    done.append("O'zbek tiliga yangi kalitlar qo'shildi")

new_keys_ru = '''    scanner: "Сканер",
    nfc_feature: "Забирайте книги через NFC карту за 3 секунды",
    active_reservations: "Активные бронирования",
    hero_title_2: "Добро пожаловать",
    btn_browse: "Смотреть каталог",
    filter_available: "Только доступные",
    filter_top_rated: "Топ рейтинг (4.8+)",
    sort_popular: "Популярные",
    sort_alpha: "По алфавиту",
    sort_available: "Сначала доступные",
    nfc_bind: "📡 Привязать NFC карту",
    availability: "Доступность",
    status_available: "Доступно",
    status_reserved: "Занято",
    popular_badge: "Популярные",
    ta_bosh: "свободно",
    band_count: "занято",
    cat_all: "Все"'''

old_ru_scanner = '    scanner: "Сканер",'
if old_ru_scanner in c and 'hero_title_2:' not in c.split('scanner: "Сканер"')[1][:500]:
    idx = c.find(old_ru_scanner, c.find('ru: {'))
    if idx != -1:
        c = c[:idx] + c[:idx].replace(old_ru_scanner, new_keys_ru, 1) + c[idx:]
        # Bu noto'g'ri, qayta yozamiz
        pass

# Rus va Ingliz uchun alohida
# Avval rus tilini topamiz
ru_start = c.find('  ru: {')
if ru_start != -1:
    ru_end = c.find('  },', ru_start)
    ru_block = c[ru_start:ru_end]
    if 'hero_title_2:' not in ru_block:
        new_ru_block = ru_block.replace('    scanner: "Сканер",', new_keys_ru)
        c = c[:ru_start] + new_ru_block + c[ru_end:]
        done.append("Rus tiliga yangi kalitlar qo'shildi")

# Ingliz tili
en_start = c.find('  en: {')
if en_start != -1:
    en_end = c.find('  },', en_start)
    en_block = c[en_start:en_end]
    if 'hero_title_2:' not in en_block:
        new_keys_en = '''    scanner: "Scanner",
    nfc_feature: "Pick up books via NFC card in 3 seconds",
    active_reservations: "Active Reservations",
    hero_title_2: "Welcome",
    btn_browse: "Browse Catalog",
    filter_available: "Available only",
    filter_top_rated: "Top rated (4.8+)",
    sort_popular: "Popular",
    sort_alpha: "Alphabetical",
    sort_available: "Available first",
    nfc_bind: "📡 Bind NFC card",
    availability: "Availability",
    status_available: "Available",
    status_reserved: "Reserved",
    popular_badge: "Popular",
    ta_bosh: "available",
    band_count: "reserved",
    cat_all: "All"'''
        new_en_block = en_block.replace('    scanner: "Scanner",', new_keys_en)
        c = c[:en_start] + new_en_block + c[en_end:]
        done.append("Ingliz tiliga yangi kalitlar qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
