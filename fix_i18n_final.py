from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. translations obyektini to'liq almashtirish (kategoriya + qo'shimcha kalitlar) =====
new_trans = '''const translations = {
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
    "Axborot texnologiyalari": "IT & Programming", "Matematika": "Mathematics", "Fizika": "Physics", "Kimyo": "Chemistry",
    "Biologiya": "Biology", "Jahon iqtisodiyoti": "Economics", "Huquqshunoslik": "Law", "Pedagogika": "Pedagogy",
    "Ona tili va adabiyot": "Literature", "Ingliz tili": "English", "Tarix": "History", "Falsafa": "Philosophy", "Badiiy adabiyot": "Fiction"
  }
};'''

# Eski obyektning boshlanishini topish
ts = c.find("const translations = {")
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
        done.append("✓ translations: kategoriyalar + qo'shimcha kalitlar qo'shildi")

# ===== 2. renderCategories: kalitni cat.id ga o'zgartirish =====
old_key = 'translateLabel(cat.id === "all" ? "all" : "cat_" + cat.id, cat.label)'
new_key = 'translateLabel(cat.id === "all" ? "all" : cat.id, cat.label)'
if old_key in c:
    c = c.replace(old_key, new_key)
    done.append("✓ renderCategories kaliti tuzatildi")

# ===== 3. renderBooks: "ta kitob" soni =====
old_count = 'document.getElementById("catalog-count").textContent = `${list.length} ta kitob`;'
new_count = 'document.getElementById("catalog-count").textContent = `${list.length} ${translateLabel("catalog_books","ta kitob")}`;'
if old_count in c:
    c = c.replace(old_count, new_count)
    done.append("✓ 'ta kitob' tarjima qilindi")

# ===== 4. renderBooks: status badge'lari =====
c = c.replace('animate-pulse"></span>Mavjud</span>', 'animate-pulse"></span>${translateLabel("status_available","Mavjud")}</span>')
c = c.replace('bg-rose-500"></span><span data-i18n="status_reserved">Band</span>', 'bg-rose-500"></span>${translateLabel("status_reserved","Band")}')
c = c.replace('active:scale-95">Bron qilish</button>', 'active:scale-95">${translateLabel("btn_reserve","Bron qilish")}</button>')
c = c.replace('transition-all">Bronni bekor qilish</button>', 'transition-all">${translateLabel("btn_cancel_reserve","Bronni bekor qilish")}</button>')
c = c.replace('transition-colors">📋 Navbatga yozilish</button>', 'transition-colors">📋 ${translateLabel("btn_join_queue","Navbatga yozilish")}</button>')
c = c.replace('transition-all">📖 Read</button>', 'transition-all">📖 ${translateLabel("btn_read","Read")}</button>')
done.append("✓ status/tugma matnlari tarjima qilindi")

# ===== 5. updateAuthUI: "Mening kabinetim" tugmasi =====
old_cab = 'heroAuth.textContent = "Mening kabinetim";'
new_cab = 'heroAuth.textContent = translateLabel("nav_cabinet","Mening kabinetim");'
if old_cab in c:
    c = c.replace(old_cab, new_cab)
    done.append("✓ 'Mening kabinetim' tugmasi tarjima qilindi")

# ===== 6. Statik HTML: widget-no-res + clear_filters =====
old_nores = '<p class="text-xs text-slate-500 leading-relaxed">Hozircha faol bron yoʼq. Kitobni bron qilganingizda 2 soatlik jonli taymer shu yerda ishga tushadi.</p>'
new_nores = '<p class="text-xs text-slate-500 leading-relaxed" data-i18n="no_res_text">Hozircha faol bron yoʼq. Kitobni bron qilganingizda 2 soatlik jonli taymer shu yerda ishga tushadi.</p>'
if old_nores in c:
    c = c.replace(old_nores, new_nores)
    done.append("✓ widget-no-res matni data-i18n bilan bog'landi")

old_clear = 'class="mt-4 text-xs font-bold text-gold-dark hover:text-navy underline underline-offset-4 transition-colors">Filtrlarni tozalash</button>'
new_clear = 'class="mt-4 text-xs font-bold text-gold-dark hover:text-navy underline underline-offset-4 transition-colors" data-i18n="clear_filters">Filtrlarni tozalash</button>'
if old_clear in c:
    c = c.replace(old_clear, new_clear)
    done.append("✓ 'Filtrlarni tozalash' data-i18n bilan bog'landi")

# ===== 7. setLanguage: statik data-i18n'ni ham yangilash (widget-no-res uchun) =====
# setLanguage'da [data-i18n] allaqachon qayta yoziladi — OK

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
