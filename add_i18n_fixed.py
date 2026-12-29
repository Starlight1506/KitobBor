from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. Yangi I18N kodi =====
if "const translations =" not in c:
    js_i18n = '''
// ===== I18N TRANSLATIONS =====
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
    all_categories: "Barchasi",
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
    all_categories: "Все",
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
    all_categories: "All",
    status_available: "Available",
    status_reserved: "Reserved",
    nfc_title: "Active Reservation & NFC",
    scanner: "Scanner"
  }
};

let currentLang = 'uz';

function setLanguage(lang) {
  if (!translations[lang]) return;
  currentLang = lang;
  try { localStorage.setItem('kb-lang', lang); } catch(e) {}
  
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (translations[lang][key]) {
      el.textContent = translations[lang][key];
    }
  });
  
  document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
    const key = el.getAttribute('data-i18n-placeholder');
    if (translations[lang][key]) {
      el.placeholder = translations[lang][key];
    }
  });
  
  updateLangSelector();
}

function updateLangSelector() {
  document.querySelectorAll('.lang-option').forEach(opt => {
    opt.classList.toggle('bg-gold', opt.dataset.lang === currentLang);
    opt.classList.toggle('text-white', opt.dataset.lang === currentLang);
  });
}

function initI18n() {
  let saved = null;
  try { saved = localStorage.getItem('kb-lang'); } catch(e) {}
  setLanguage(saved || 'uz');
}

function toggleLangDropdown() {
  const dropdown = document.getElementById("lang-dropdown");
  if (dropdown) dropdown.classList.toggle("hidden");
}

document.addEventListener('click', function(e) {
  const selector = document.getElementById("lang-selector");
  const dropdown = document.getElementById("lang-dropdown");
  if (selector && !selector.contains(e.target) && dropdown) {
    dropdown.classList.add("hidden");
  }
});
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js_i18n + "\n" + c[em:]
        done.append("I18N kodi qo'shildi")
    else:
        done.append("WARN: escapeHtml topilmadi")
else:
    done.append("I18N allaqachon bor")

# ===== 2. initI18n chaqiruvi =====
if "initI18n()" not in c:
    old = "renderBooks(); initTheme();"
    new = "renderBooks(); initTheme(); initI18n();"
    if old in c:
        c = c.replace(old, new, 1)
        done.append("initI18n chaqiruvi qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
