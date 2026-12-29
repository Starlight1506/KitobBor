from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# Faqat statik matnlarga data-i18n qo'shish - minimal, xavfsiz
replacements = [
    ('>Katalogni koʼrish<', ' data-i18n="btn_browse">Katalogni koʼrish<'),
    ('>ga Xush Kelibsiz<', ' data-i18n="hero_title_2">ga Xush Kelibsiz<'),
    ('>Faqat mavjudlari<', ' data-i18n="filter_available">Faqat mavjudlari<'),
    ('>Top reyting (4.8+)<', ' data-i18n="filter_top_rated">Top reyting (4.8+)<'),
    ('>KATEGORIYALAR<', ' data-i18n="categories_title">KATEGORIYALAR<'),
    ('>📡 NFC karta bogʼlash<', ' data-i18n="nfc_bind">📡 NFC karta bogʼlash<'),
    ('>Mavjudlik<', ' data-i18n="availability">Mavjudlik<'),
]

for old, new in replacements:
    if old in c and 'data-i18n=' not in old and new not in c:
        c = c.replace(old, new, 1)
        done.append(f"✓ {old[1:-1][:30]}")

# Option'larga data-i18n qo'shish (span olib tashlash)
if '<option value="available"><span data-i18n="status_available">Mavjud</span>lari oldin</option>' in c:
    c = c.replace(
        '<option value="available"><span data-i18n="status_available">Mavjud</span>lari oldin</option>',
        '<option value="available" data-i18n-option="sort_available">Mavjudlari oldin</option>',
        1
    )
    done.append("✓ Option 'available' tuzatildi")

if '<option value="popular">Ommabop</option>' in c:
    c = c.replace(
        '<option value="popular">Ommabop</option>',
        '<option value="popular" data-i18n-option="sort_popular">Ommabop</option>',
        1
    )
    done.append("✓ Option 'popular' tuzatildi")

if '<option value="alpha">Alifbo boʼyicha</option>' in c:
    c = c.replace(
        '<option value="alpha">Alifbo boʼyicha</option>',
        '<option value="alpha" data-i18n-option="sort_alpha">Alifbo boʼyicha</option>',
        1
    )
    done.append("✓ Option 'alpha' tuzatildi")

# setLanguage() ichiga option tarjimasi qo'shish
old_setlang = """  updateLangSelector();
}"""

new_setlang = """  updateLangSelector();
  
  // Option'larni tarjima qilish
  document.querySelectorAll('[data-i18n-option]').forEach(el => {
    const key = el.getAttribute('data-i18n-option');
    if (translations[currentLang] && translations[currentLang][key]) {
      el.textContent = translations[currentLang][key];
    }
  });
}"""

if old_setlang in c and 'data-i18n-option' not in c.split('function setLanguage')[1][:500]:
    c = c.replace(old_setlang, new_setlang, 1)
    done.append("✓ setLanguage() option tarjimasi qo'shildi")

# Translations obyektiga yangi kalitlar qo'shish - ANIQ va XAVFSIZ
# O'zbek tili
if 'hero_title_2:' not in c:
    # O'zbek
    uz_marker = '    scanner: "Skaner"\n  },'
    uz_replacement = '''    scanner: "Skaner",
    hero_title_2: "ga Xush Kelibsiz",
    btn_browse: "Katalogni ko'rish",
    filter_available: "Faqat mavjudlari",
    filter_top_rated: "Top reyting (4.8+)",
    sort_popular: "Ommabop",
    sort_alpha: "Alifbo bo'yicha",
    sort_available: "Mavjudlari oldin",
    nfc_bind: "📡 NFC karta bog'lash",
    availability: "Mavjudlik"
  },'''
    if uz_marker in c:
        c = c.replace(uz_marker, uz_replacement, 1)
        done.append("✓ O'zbek tiliga kalitlar qo'shildi")
    
    # Rus tili
    ru_marker = '    scanner: "Сканер"\n  },'
    ru_replacement = '''    scanner: "Сканер",
    hero_title_2: "Добро пожаловать",
    btn_browse: "Смотреть каталог",
    filter_available: "Только доступные",
    filter_top_rated: "Топ рейтинг (4.8+)",
    sort_popular: "Популярные",
    sort_alpha: "По алфавиту",
    sort_available: "Сначала доступные",
    nfc_bind: "📡 Привязать NFC карту",
    availability: "Доступность"
  },'''
    if ru_marker in c:
        c = c.replace(ru_marker, ru_replacement, 1)
        done.append("✓ Rus tiliga kalitlar qo'shildi")
    
    # Ingliz tili
    en_marker = '    scanner: "Scanner"\n  }'
    en_replacement = '''    scanner: "Scanner",
    hero_title_2: "Welcome",
    btn_browse: "Browse Catalog",
    filter_available: "Available only",
    filter_top_rated: "Top rated (4.8+)",
    sort_popular: "Popular",
    sort_alpha: "Alphabetical",
    sort_available: "Available first",
    nfc_bind: "📡 Bind NFC card",
    availability: "Availability"
  }'''
    if en_marker in c:
        c = c.replace(en_marker, en_replacement, 1)
        done.append("✓ Ingliz tiliga kalitlar qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
