from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. Tarjima obyekti (JS) =====
if "const translations =" not in c:
    js_translations = '''
// ===== I18N TRANSLATIONS =====
const translations = {
  uz: {
    "nav_home": "Bosh sahifa",
    "nav_catalog": "Katalog",
    "nav_cabinet": "Mening kabinetim",
    "nav_admin": "Admin Panel",
    "btn_login": "Kirish",
    "btn_logout": "Chiqish",
    "hero_badge": "Universitet Smart Kutubxonasi · NFC 3 soniyada",
    "hero_title_1": "KitobBor",
    "hero_title_2": "ga Xush Kelibsiz",
    "hero_desc_1": "Universitet kutubxonasidagi minglab ilmiy va badiiy adabiyotlarni real vaqtda qidiring,",
    "hero_desc_2": "2 soatga onlayn bron qiling",
    "hero_desc_3": "va NFC karta orqali atigi",
    "hero_desc_4": "3 soniyada",
    "hero_desc_5": "olib keting.",
    "hero_search_placeholder": "Kitob nomi, muallif, ISBN yoki kategoriya...",
    "btn_browse": "Katalogni ko'rish",
    "btn_university": "Universitet kirishi",
    "catalog_title": "Raqamli Kutubxona Katalogi",
    "catalog_found": "Topildi:",
    "catalog_books": "ta kitob",
    "catalog_sort": "Saralash:",
    "sort_popular": "Ommabop",
    "sort_newest": "Yangi",
    "sort_rating": "Reyting",
    "categories_title": "KATEGORIYALAR",
    "all": "Barchasi",
    "status_available": "Mavjud",
    "status_reserved": "Band",
    "nfc_title": "Faol bron va NFC",
    "nfc_desc": "Hozircha faol bron yo'q. Kitobni bron qilganingizda 2 soatlik jonli taymer shu yerda ishga tushadi.",
    "nfc_feature": "NFC karta orqali kutubxonada 3 soniyada olib ketish",
    "scanner": "Skaner",
    "theme_toggle": "Rejim almashtirish"
  },
  ru: {
    "nav_home": "Главная",
    "nav_catalog": "Каталог",
    "nav_cabinet": "Мой кабинет",
    "nav_admin": "Панель админа",
    "btn_login": "Войти",
    "btn_logout": "Выйти",
    "hero_badge": "Университетская Смарт Библиотека · NFC за 3 секунды",
    "hero_title_1": "KitobBor",
    "hero_title_2": "Добро пожаловать",
    "hero_desc_1": "Ищите тысячи научных и художественных книг в университетской библиотеке в реальном времени,",
    "hero_desc_2": "бронируйте онлайн на 2 часа",
    "hero_desc_3": "и забирайте через NFC карту всего за",
    "hero_desc_4": "3 секунды",
    "hero_desc_5": ".",
    "hero_search_placeholder": "Название книги, автор, ISBN или категория...",
    "btn_browse": "Смотреть каталог",
    "btn_university": "Вход для университета",
    "catalog_title": "Цифровая Библиотека",
    "catalog_found": "Найдено:",
    "catalog_books": "книг",
    "catalog_sort": "Сортировка:",
    "sort_popular": "Популярные",
    "sort_newest": "Новые",
    "sort_rating": "Рейтинг",
    "categories_title": "КАТЕГОРИИ",
    "all": "Все",
    "status_available": "Доступно",
    "status_reserved": "Занято",
    "nfc_title": "Активное бронирование и NFC",
    "nfc_desc": "Пока нет активных бронирований. Когда вы забронируете книгу, здесь запустится 2-часовой таймер.",
    "nfc_feature": "Забирайте книги через NFC карту за 3 секунды",
    "scanner": "Сканер",
    "theme_toggle": "Переключить тему"
  },
  en: {
    "nav_home": "Home",
    "nav_catalog": "Catalog",
    "nav_cabinet": "My Cabinet",
    "nav_admin": "Admin Panel",
    "btn_login": "Sign In",
    "btn_logout": "Sign Out",
    "hero_badge": "University Smart Library · NFC in 3 seconds",
    "hero_title_1": "KitobBor",
    "hero_title_2": "Welcome",
    "hero_desc_1": "Search thousands of scientific and literary books in the university library in real-time,",
    "hero_desc_2": "reserve online for 2 hours",
    "hero_desc_3": "and pick up via NFC card in just",
    "hero_desc_4": "3 seconds",
    "hero_desc_5": ".",
    "hero_search_placeholder": "Book title, author, ISBN or category...",
    "btn_browse": "Browse Catalog",
    "btn_university": "University Login",
    "catalog_title": "Digital Library Catalog",
    "catalog_found": "Found:",
    "catalog_books": "books",
    "catalog_sort": "Sort:",
    "sort_popular": "Popular",
    "sort_newest": "Newest",
    "sort_rating": "Rating",
    "categories_title": "CATEGORIES",
    "all": "All",
    "status_available": "Available",
    "status_reserved": "Reserved",
    "nfc_title": "Active Reservation & NFC",
    "nfc_desc": "No active reservations yet. When you reserve a book, a 2-hour live timer will start here.",
    "nfc_feature": "Pick up books via NFC card in 3 seconds",
    "scanner": "Scanner",
    "theme_toggle": "Toggle theme"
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
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js_translations + "\n" + c[em:]
        done.append("I18N tarjima obyekti qo'shildi")
    else:
        done.append("WARN: escapeHtml topilmadi")

# ===== 2. Til tanlash dropdown (header'ga) =====
if "lang-selector" not in c:
    marker = '<button type="button" id="theme-toggle-btn"'
    idx = c.find(marker)
    if idx != -1:
        dropdown = '''<div class="relative" id="lang-selector">
<button type="button" onclick="toggleLangDropdown()" class="w-10 h-10 rounded-full bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-sm font-bold transition-colors shrink-0">🌐</button>
<div id="lang-dropdown" class="hidden absolute right-0 top-12 w-32 bg-white rounded-lg shadow-lg border border-slate-200 overflow-hidden z-50">
<button type="button" onclick="setLanguage('uz')" class="lang-option w-full px-4 py-2 text-left text-sm hover:bg-slate-100 transition-colors" data-lang="uz">🇺🇿 O'zbek</button>
<button type="button" onclick="setLanguage('ru')" class="lang-option w-full px-4 py-2 text-left text-sm hover:bg-slate-100 transition-colors" data-lang="ru">🇷🇺 Русский</button>
<button type="button" onclick="setLanguage('en')" class="lang-option w-full px-4 py-2 text-left text-sm hover:bg-slate-100 transition-colors" data-lang="en">🇬🇧 English</button>
</div>
</div>'''
        c = c[:idx] + dropdown + c[idx:]
        done.append("Til tanlash dropdown qo'shildi")
    else:
        done.append("WARN: theme-toggle topilmadi")

# ===== 3. Dropdown JS =====
if "function toggleLangDropdown" not in c:
    js_dropdown = '''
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
        c = c[:em] + js_dropdown + "\n" + c[em:]
        done.append("Dropdown JS qo'shildi")

# ===== 4. data-i18n atributlarini qo'shish =====
replacements = [
    ('Bosh sahifa', 'data-i18n="nav_home"'),
    ('Katalog', 'data-i18n="nav_catalog"'),
    ('Mening kabinetim', 'data-i18n="nav_cabinet"'),
    ('Admin Panel', 'data-i18n="nav_admin"'),
    ('Kirish', 'data-i18n="btn_login"'),
    ('Chiqish', 'data-i18n="btn_logout"'),
    ('Universitet Smart Kutubxonasi · NFC 3 soniyada', 'data-i18n="hero_badge"'),
    ('Kitob nomi, muallif, ISBN yoki kategoriya...', 'data-i18n-placeholder="hero_search_placeholder"'),
    ("Katalogni ko'rish", 'data-i18n="btn_browse"'),
    ('Universitet kirishi', 'data-i18n="btn_university"'),
    ('Raqamli Kutubxona Katalogi', 'data-i18n="catalog_title"'),
    ('Topildi:', 'data-i18n="catalog_found"'),
    ('ta kitob', 'data-i18n="catalog_books"'),
    ('Saralash:', 'data-i18n="catalog_sort"'),
    ('Ommabop', 'data-i18n="sort_popular"'),
    ('KATEGORIYALAR', 'data-i18n="categories_title"'),
    ('Barchasi', 'data-i18n="all"'),
    ('Mavjud', 'data-i18n="status_available"'),
    ('Band', 'data-i18n="status_reserved"'),
    ('Faol bron va NFC', 'data-i18n="nfc_title"'),
    ('Skaner', 'data-i18n="scanner"'),
]

for text, attr in replacements:
    if text in c and attr not in c:
        c = c.replace(text, f'<span {attr}>{text}</span>', 1)
        done.append(f"'{text}' → data-i18n qo'shildi")

# ===== 5. initI18n chaqiruvi =====
if "initI18n()" not in c:
    old = "renderBooks(); initTheme();"
    new = "renderBooks(); initTheme(); initI18n();"
    if old in c:
        c = c.replace(old, new, 1)
        done.append("initI18n chaqiruvi qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
