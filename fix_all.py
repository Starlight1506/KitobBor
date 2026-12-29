from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# ===== 1. Duplikat funksiyalarni olib tashlash =====
# Ikkinchi setLanguage/updateLangSelector/initI18n/toggleLangDropdown va click handler ni o'chirish
# Birinchi click handler dan keyin, translations gacha bo'lgan duplikat blokni topish

# Birinchi "document.addEventListener('click'" dan keyingi duplikat blokni topish
first_click = c.find("document.addEventListener('click', function(e) {")
second_click = c.find("document.addEventListener('click', function(e) {", first_click + 10)

if second_click != -1:
    # Ikkinchi click handler dan keyingi "};" gacha o'chirish
    second_end = c.find("});", second_click) + 3
    # Translations gacha o'chirish (ikkinchi click handler dan translations gacha)
    translations_start = c.find("// ===== I18N TRANSLATIONS =====", second_end)
    if translations_start != -1:
        c = c[:second_click] + c[translations_start:]
        print("✓ Duplikat funksiyalar olib tashlandi")
    else:
        print("❌ Translations topilmadi")
else:
    print("ℹ Duplikat topilmadi (allaqachon toza)")

# ===== 2. Translations obyektini to'liq almashtirish =====
old_trans_start = c.find("// ===== I18N TRANSLATIONS =====\nconst translations = {")
if old_trans_start != -1:
    # Obyekt tugashini topish ("};" bilan)
    search_from = old_trans_start
    brace_depth = 0
    trans_end = None
    i = c.find("{", search_from)
    while i < len(c):
        if c[i] == '{': brace_depth += 1
        elif c[i] == '}':
            brace_depth -= 1
            if brace_depth == 0:
                # "};" ni tekshirish
                if c[i+1:i+3] == "};":
                    trans_end = i + 3
                else:
                    trans_end = i + 1
                break
        i += 1
    
    if trans_end:
        new_trans = '''// ===== I18N TRANSLATIONS =====
const translations = {
  uz: {
    nav_home: "Bosh sahifa",
    nav_catalog: "Katalog",
    nav_cabinet: "Mening kabinetim",
    nav_admin: "Admin Panel",
    btn_login: "Kirish",
    btn_logout: "Chiqish",
    hero_badge: "Universitet Smart Kutubxonasi · NFC 3 soniyada",
    hero_title_2: "ga Xush Kelibsiz",
    hero_search_placeholder: "Kitob nomi, muallif, ISBN yoki kategoriya...",
    btn_browse: "Katalogni ko'rish",
    btn_university: "Universitet kirishi",
    catalog_title: "Raqamli Kutubxona Katalogi",
    catalog_found: "Topildi:",
    catalog_books: "ta kitob",
    catalog_sort: "Saralash:",
    sort_popular: "Ommabop",
    sort_alpha: "Alifbo bo'yicha",
    sort_available: "Mavjudlari oldin",
    categories_title: "KATEGORIYALAR",
    all: "Barchasi",
    filter_available: "Faqat mavjudlari",
    filter_top_rated: "Top reyting (4.8+)",
    status_available: "Mavjud",
    status_reserved: "Band",
    nfc_title: "Faol bron va NFC",
    nfc_feature: "NFC karta orqali kutubxonada 3 soniyada olib ketish",
    nfc_bind: "📡 NFC karta bog'lash",
    active_reservations: "Faol bron qilingan kitoblar",
    availability: "Mavjudlik",
    scanner: "Skaner"
  },
  ru: {
    nav_home: "Главная",
    nav_catalog: "Каталог",
    nav_cabinet: "Мой кабинет",
    nav_admin: "Панель админа",
    btn_login: "Войти",
    btn_logout: "Выйти",
    hero_badge: "Университетская Смарт Библиотека · NFC за 3 секунды",
    hero_title_2: "Добро пожаловать",
    hero_search_placeholder: "Название книги, автор, ISBN или категория...",
    btn_browse: "Смотреть каталог",
    btn_university: "Вход для университета",
    catalog_title: "Цифровая Библиотека",
    catalog_found: "Найдено:",
    catalog_books: "книг",
    catalog_sort: "Сортировка:",
    sort_popular: "Популярные",
    sort_alpha: "По алфавиту",
    sort_available: "Сначала доступные",
    categories_title: "КАТЕГОРИИ",
    all: "Все",
    filter_available: "Только доступные",
    filter_top_rated: "Топ рейтинг (4.8+)",
    status_available: "Доступно",
    status_reserved: "Занято",
    nfc_title: "Активное бронирование и NFC",
    nfc_feature: "Забирайте книги через NFC карту за 3 секунды",
    nfc_bind: "📡 Привязать NFC карту",
    active_reservations: "Активные бронирования",
    availability: "Доступность",
    scanner: "Сканер"
  },
  en: {
    nav_home: "Home",
    nav_catalog: "Catalog",
    nav_cabinet: "My Cabinet",
    nav_admin: "Admin Panel",
    btn_login: "Sign In",
    btn_logout: "Sign Out",
    hero_badge: "University Smart Library · NFC in 3 seconds",
    hero_title_2: "Welcome",
    hero_search_placeholder: "Book title, author, ISBN or category...",
    btn_browse: "Browse Catalog",
    btn_university: "University Login",
    catalog_title: "Digital Library Catalog",
    catalog_found: "Found:",
    catalog_books: "books",
    catalog_sort: "Sort:",
    sort_popular: "Popular",
    sort_alpha: "Alphabetical",
    sort_available: "Available first",
    categories_title: "CATEGORIES",
    all: "All",
    filter_available: "Available only",
    filter_top_rated: "Top rated (4.8+)",
    status_available: "Available",
    status_reserved: "Reserved",
    nfc_title: "Active Reservation & NFC",
    nfc_feature: "Pick up books via NFC card in 3 seconds",
    nfc_bind: "📡 Bind NFC card",
    active_reservations: "Active Reservations",
    availability: "Availability",
    scanner: "Scanner"
  }
};'''
        c = c[:old_trans_start] + new_trans + c[trans_end:]
        print("✓ Translations tozalandi (duplikat kalitlar olib tashlandi)")
    else:
        print("❌ Translations tugashi topilmadi")
else:
    print("❌ Translations boshlanishi topilmadi")

# ===== 3. Ikkinchi "// ===== I18N TRANSLATIONS =====" comment ni olib tashlash =====
# Birinchi translations dan keyingi bo'sh comment ni o'chirish
first_trans_end = c.find("};", c.find("const translations = {")) + 2
second_comment = c.find("// ===== I18N TRANSLATIONS =====", first_trans_end)
if second_comment != -1:
    # Comment dan keyingi qatorgacha o'chirish
    end_of_comment = c.find("\n", second_comment) + 1
    c = c[:second_comment] + c[end_of_comment:]
    print("✓ Ikkinchi bo'sh translations comment olib tashlandi")

F.write_text(c, encoding="utf-8")
print("\n✅ Hammasi tayyor!")
