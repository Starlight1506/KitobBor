from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Eski translations obyektini to'liq olib tashlash
# "// ===== I18N TRANSLATIONS =====" dan "function setLanguage" gacha
start = c.find('// ===== I18N TRANSLATIONS =====')
end = c.find('function setLanguage(lang)')

if start != -1 and end != -1:
    c = c[:start] + c[end:]
    print("✅ Eski translations olib tashlandi")
else:
    print("❌ Translations topilmadi")
    exit(1)

# Yangi, toza translations obyektini qo'shish
new_translations = '''// ===== I18N TRANSLATIONS =====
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
};

'''

# escapeHtml oldiga qo'shish
em = c.find("function escapeHtml(str)")
if em != -1:
    c = c[:em] + new_translations + c[em:]
    print("✅ Yangi translations qo'shildi")
else:
    print("❌ escapeHtml topilmadi")
    exit(1)

F.write_text(c, encoding="utf-8")
print("\n✅ Translations to'liq qayta yozildi")
