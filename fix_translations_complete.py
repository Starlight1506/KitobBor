from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. Eski translations obyektini to'liq olib tashlash
# "// ===== I18N TRANSLATIONS =====" dan "function setLanguage" gacha
start_marker = "// ===== I18N TRANSLATIONS ====="
end_marker = "function setLanguage(lang)"

start_idx = c.find(start_marker)
end_idx = c.find(end_marker)

if start_idx != -1 and end_idx != -1:
    c = c[:start_idx] + c[end_idx:]
    done.append("Eski translations to'liq olib tashlandi")
else:
    done.append("WARN: translations topilmadi")

# 2. Yangi, toza translations obyektini qo'shish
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
    hero_search_placeholder: "Kitob nomi, muallif, ISBN yoki kategoriya...",
    btn_browse: "Katalogni ko'rish",
    btn_university: "Universitet kirishi",
    catalog_title: "Raqamli Kutubxona Katalogi",
    catalog_found: "Topildi:",
    catalog_books: "ta kitob",
    catalog_sort: "Saralash:",
    sort_popular: "Ommabop",
    categories_title: "KATEGORIYALAR",
    all: "Barchasi",
    status_available: "Mavjud",
    status_reserved: "Band",
    nfc_title: "Faol bron va NFC",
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
    hero_search_placeholder: "Название книги, автор, ISBN или категория...",
    btn_browse: "Смотреть каталог",
    btn_university: "Вход для университета",
    catalog_title: "Цифровая Библиотека",
    catalog_found: "Найдено:",
    catalog_books: "книг",
    catalog_sort: "Сортировка:",
    sort_popular: "Популярные",
    categories_title: "КАТЕГОРИИ",
    all: "Все",
    status_available: "Доступно",
    status_reserved: "Занято",
    nfc_title: "Активное бронирование и NFC",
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
    hero_search_placeholder: "Book title, author, ISBN or category...",
    btn_browse: "Browse Catalog",
    btn_university: "University Login",
    catalog_title: "Digital Library Catalog",
    catalog_found: "Found:",
    catalog_books: "books",
    catalog_sort: "Sort:",
    sort_popular: "Popular",
    categories_title: "CATEGORIES",
    all: "All",
    status_available: "Available",
    status_reserved: "Reserved",
    nfc_title: "Active Reservation & NFC",
    scanner: "Scanner"
  }
};

'''

# escapeHtml oldiga qo'shish
em = c.find("function escapeHtml(str)")
if em != -1:
    c = c[:em] + new_translations + c[em:]
    done.append("Yangi translations qo'shildi")
else:
    done.append("WARN: escapeHtml topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
