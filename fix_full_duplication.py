from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# ===== 1. Duplikat qismini topish va o'chirish =====
# Ikkinchi "window.state = state;" dan "// ===== I18N TRANSLATIONS =====" gacha
marker_start = "window.state = state;\ndocument.addEventListener(\"DOMContentLoaded\""
# Ehtiyot: birinchi marta uchraganidan keyingi ikkinchisini topish
first_idx = c.find(marker_start)
if first_idx != -1:
    second_idx = c.find(marker_start, first_idx + len(marker_start))
else:
    second_idx = -1

if second_idx != -1:
    # Translations boshlanishini topish
    trans_start = c.find("// ===== I18N TRANSLATIONS =====", second_idx)
    if trans_start != -1:
        # Duplikat qismini o'chirish
        c = c[:second_idx] + c[trans_start:]
        print(f"✓ Duplikat skript qismi o'chirildi ({trans_start - second_idx} belgi)")
    else:
        print("❌ Translations topilmadi")
else:
    print("ℹ Duplikat topilmadi")

# ===== 2. Birinchi kb3 e'lonini o'chirish (eskisi) =====
# Faqat eski corridor kb3 ni o'chirish, simulator kb3 qoladi
old_kb3 = "const kb3 = { inited:false, meshes:[], raf:null, visible:true, yaw:0, yawT:0, t:0 };"
if old_kb3 in c:
    # Bu qatorni topib o'chirish
    idx = c.find(old_kb3)
    end_of_line = c.find("\n", idx)
    if end_of_line != -1:
        c = c[:idx] + c[end_of_line+1:]
        print("✓ Eski kb3 e'loni o'chirildi")

# ===== 3. Translations obyektini to'liq almashtirish (toza, xatosiz) =====
new_trans = '''// ===== I18N TRANSLATIONS =====
const translations = {
  uz: {
    nav_home: "Bosh sahifa", nav_catalog: "Katalog", nav_cabinet: "Mening kabinetim", nav_admin: "Admin Panel",
    btn_login: "Kirish", btn_logout: "Chiqish",
    hero_badge: "Universitet Smart Kutubxonasi · NFC 3 soniyada", hero_title_2: "ga Xush Kelibsiz",
    hero_search_placeholder: "Kitob nomi, muallif, ISBN yoki kategoriya...",
    btn_browse: "Katalogni ko'rish", btn_university: "Universitet kirishi",
    catalog_title: "Raqamli Kutubxona Katalogi", catalog_found: "Topildi:", catalog_books: "ta kitob", catalog_sort: "Saralash:",
    sort_popular: "Ommabop", sort_alpha: "Alifbo bo'yicha", sort_available: "Mavjudlari oldin",
    categories_title: "KATEGORIYALAR", all: "Barchasi",
    filter_available: "Faqat mavjudlari", filter_top_rated: "Top reyting (4.8+)", clear_filters: "Filtrlarni tozalash",
    status_available: "Mavjud", status_reserved: "Band",
    nfc_title: "Faol bron va NFC", nfc_feature: "NFC karta orqali kutubxonada 3 soniyada olib ketish",
    nfc_bind: "📡 NFC karta bog'lash", active_reservations: "Faol bron qilingan kitoblar", availability: "Mavjudlik",
    scanner: "Skaner", no_res_text: "Hozircha faol bron yo'q. Kitobni bron qilganingizda 2 soatlik jonli taymer shu yerda ishga tushadi.",
    btn_reserve: "Bron qilish", btn_cancel_reserve: "Bronni bekor qilish", btn_join_queue: "Navbatga yozilish", btn_read: "Read",
    quick_filters: "Tezkor filtrlar", band_count: "band", ta_bosh: "ta bo'sh",
    "Axborot texnologiyalari": "IT va Dasturlash", "Matematika": "Matematika", "Fizika": "Fizika", "Kimyo": "Kimyo",
    "Biologiya": "Biologiya", "Jahon iqtisodiyoti": "Iqtisodiyot", "Huquqshunoslik": "Huquq", "Pedagogika": "Pedagogika",
    "Ona tili va adabiyot": "Adabiyot", "Ingliz tili": "Ingliz tili", "Tarix": "Tarix", "Falsafa": "Falsafa", "Badiiy adabiyot": "Badiiy"
  },
  ru: {
    nav_home: "Главная", nav_catalog: "Каталог", nav_cabinet: "Мой кабинет", nav_admin: "Панель админа",
    btn_login: "Войти", btn_logout: "Выйти",
    hero_badge: "Университетская Смарт Библиотека · NFC за 3 секунды", hero_title_2: "Добро пожаловать",
    hero_search_placeholder: "Название книги, автор, ISBN или категория...",
    btn_browse: "Смотреть каталог", btn_university: "Вход для университета",
    catalog_title: "Цифровая Библиотека", catalog_found: "Найдено:", catalog_books: "книг", catalog_sort: "Сортировка:",
    sort_popular: "Популярные", sort_alpha: "По алфавиту", sort_available: "Сначала доступные",
    categories_title: "КАТЕГОРИИ", all: "Все",
    filter_available: "Только доступные", filter_top_rated: "Топ рейтинг (4.8+)", clear_filters: "Сбросить фильтры",
    status_available: "Доступно", status_reserved: "Занято",
    nfc_title: "Активное бронирование и NFC", nfc_feature: "Забирайте книги через NFC карту за 3 секунды",
    nfc_bind: "📡 Привязать NFC карту", active_reservations: "Активные бронирования", availability: "Доступность",
    scanner: "Сканер", no_res_text: "Пока нет активных бронирований. При бронировании книги здесь запустится 2-часовой таймер.",
    btn_reserve: "Забронировать", btn_cancel_reserve: "Отменить бронь", btn_join_queue: "В очередь", btn_read: "Читать",
    quick_filters: "Быстрые фильтры", band_count: "занято", ta_bosh: "свободно",
    "Axborot texnologiyalari": "ИТ и программирование", "Matematika": "Математика", "Fizika": "Физика", "Kimyo": "Химия",
    "Biologiya": "Биология", "Jahon iqtisodiyoti": "Экономика", "Huquqshunoslik": "Юриспруденция", "Pedagogika": "Педагогика",
    "Ona tili va adabiyot": "Литература", "Ingliz tili": "Английский язык", "Tarix": "История", "Falsafa": "Философия", "Badiiy adabiyot": "Художественная"
  },
  en: {
    nav_home: "Home", nav_catalog: "Catalog", nav_cabinet: "My Cabinet", nav_admin: "Admin Panel",
    btn_login: "Sign In", btn_logout: "Sign Out",
    hero_badge: "University Smart Library · NFC in 3 seconds", hero_title_2: "Welcome",
    hero_search_placeholder: "Book title, author, ISBN or category...",
    btn_browse: "Browse Catalog", btn_university: "University Login",
    catalog_title: "Digital Library Catalog", catalog_found: "Found:", catalog_books: "books", catalog_sort: "Sort:",
    sort_popular: "Popular", sort_alpha: "Alphabetical", sort_available: "Available first",
    categories_title: "CATEGORIES", all: "All",
    filter_available: "Available only", filter_top_rated: "Top rated (4.8+)", clear_filters: "Clear filters",
    status_available: "Available", status_reserved: "Reserved",
    nfc_title: "Active Reservation & NFC", nfc_feature: "Pick up books via NFC card in 3 seconds",
    nfc_bind: "📡 Bind NFC card", active_reservations: "Active Reservations", availability: "Availability",
    scanner: "Scanner", no_res_text: "No active reservations yet. When you reserve a book, a 2-hour live timer starts here.",
    btn_reserve: "Reserve", btn_cancel_reserve: "Cancel reservation", btn_join_queue: "Join queue", btn_read: "Read",
    quick_filters: "Quick filters", band_count: "reserved", ta_bosh: "available",
    "Axborot texnologiyalari": "IT & Programming", "Matematika": "Mathematics", "Fizika": "Physics", "Kimyo": "Chemistry",
    "Biologiya": "Biology", "Jahon iqtisodiyoti": "Economics", "Huquqshunoslik": "Law", "Pedagogika": "Pedagogy",
    "Ona tili va adabiyot": "Literature", "Ingliz tili": "English", "Tarix": "History", "Falsafa": "Philosophy", "Badiiy adabiyot": "Fiction"
  }
};'''

# Eski translations ni topish va almashtirish
ts = c.find("// ===== I18N TRANSLATIONS =====\nconst translations = {")
if ts != -1:
    # "};" ni topish (balanced)
    i = c.find("{", ts); depth = 0; te = None
    while i < len(c):
        if c[i] == "{": depth += 1
        elif c[i] == "}":
            depth -= 1
            if depth == 0:
                te = i + 1
                if c[i+1:i+2] == ";": te = i + 2
                break
        i += 1
    if te:
        c = c[:ts] + new_trans + c[te:]
        print("✓ Translations tozalandi (sintaksis xatolar tuzatildi)")

# ===== 4. renderCategories kalitini tuzatish =====
old_key = 'translateLabel(cat.id === "all" ? "all" : "cat_" + cat.id, cat.label)'
new_key = 'translateLabel(cat.id === "all" ? "all" : cat.id, cat.label)'
if old_key in c:
    c = c.replace(old_key, new_key)
    print("✓ renderCategories kaliti tuzatildi")

# ===== 5. updateAuthUI tugma matnlarini tarjima qilish =====
c = c.replace('heroAuth.textContent = "Mening kabinetim";', 'heroAuth.textContent = translateLabel("nav_cabinet","Mening kabinetim");')
c = c.replace('heroAuth.textContent = "Universitet kirishi";', 'heroAuth.textContent = translateLabel("btn_university","Universitet kirishi");')
print("✓ updateAuthUI tugma matnlari tarjima qilindi")

# ===== 6. KATEGORIYALAR sarlavhasiga data-i18n =====
c = c.replace('<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-3">Kategoriyalar</h3>',
              '<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-3" data-i18n="categories_title">Kategoriyalar</h3>')
c = c.replace('<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400">Tezkor filtrlar</h3>',
              '<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400" data-i18n="quick_filters">Tezkor filtrlar</h3>')
print("✓ Kategoriyalar sarlavhalari data-i18n bilan bog'landi")

F.write_text(c, encoding="utf-8")
print("\n✅ Hammasi tayyor!")
