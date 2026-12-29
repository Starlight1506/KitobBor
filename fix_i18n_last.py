from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. KATEGORIYALAR + Tezkor filtrlar sarlavhalariga data-i18n =====
old1 = '<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-3">Kategoriyalar</h3>'
new1 = '<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-3" data-i18n="categories_title">Kategoriyalar</h3>'
if old1 in c:
    c = c.replace(old1, new1, 1); done.append("✓ KATEGORIYALAR sarlavhasi")

old2 = '<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400">Tezkor filtrlar</h3>'
new2 = '<h3 class="font-bold text-sm uppercase tracking-wider text-slate-400" data-i18n="quick_filters">Tezkor filtrlar</h3>'
if old2 in c:
    c = c.replace(old2, new2, 1); done.append("✓ Tezkor filtrlar sarlavhasi")

# Filtrlarni tozalash tugmasi
old3 = 'class="mt-4 text-xs font-bold text-gold-dark hover:text-navy underline underline-offset-4 transition-colors">Filtrlarni tozalash</button>'
new3 = 'class="mt-4 text-xs font-bold text-gold-dark hover:text-navy underline underline-offset-4 transition-colors" data-i18n="clear_filters">Filtrlarni tozalash</button>'
if old3 in c:
    c = c.replace(old3, new3, 1); done.append("✓ Filtrlarni tozalash")

# ===== 2. updateAuthUI dagi tugma matnlarini tarjima qilish =====
old4 = 'heroAuth.textContent = "Mening kabinetim";'
new4 = 'heroAuth.textContent = translateLabel("nav_cabinet","Mening kabinetim");'
if old4 in c:
    c = c.replace(old4, new4); done.append("✓ 'Mening kabinetim' tugmasi")

old5 = 'heroAuth.textContent = "Universitet kirishi";'
new5 = 'heroAuth.textContent = translateLabel("btn_university","Universitet kirishi");'
if old5 in c:
    c = c.replace(old5, new5); done.append("✓ 'Universitet kirishi' tugmasi")

# ===== 3. setLanguage() ichiga updateAuthUI qo'shish =====
old6 = """  // Dinamik qismlarni qayta render qilish
  if (typeof renderCategories === 'function') renderCategories();
  if (typeof renderBooks === 'function') renderBooks();
  if (typeof renderNFCPanel === 'function') renderNFCPanel();"""
new6 = """  // Dinamik qismlarni qayta render qilish
  if (typeof renderCategories === 'function') renderCategories();
  if (typeof renderBooks === 'function') renderBooks();
  if (typeof renderNFCPanel === 'function') renderNFCPanel();
  if (typeof updateAuthUI === 'function') updateAuthUI();"""
if old6 in c:
    c = c.replace(old6, new6); done.append("✓ setLanguage: updateAuthUI qo'shildi")

# ===== 4. getAvailabilityHtml: band / ta bo'sh =====
old7 = '<span class="kb-avail-count">${reserved}/${totalCopies} band</span>'
new7 = '<span class="kb-avail-count">${reserved}/${totalCopies} ${translateLabel("band_count","band")}</span>'
if old7 in c:
    c = c.replace(old7, new7); done.append("✓ 'band' tarjima")

old8 = '`<span class="kb-avail-ok">🟢 ${available} ta boʼsh</span>`'
new8 = '`<span class="kb-avail-ok">🟢 ${available} ${translateLabel("ta_bosh","ta boʼsh")}</span>`'
if old8 in c:
    c = c.replace(old8, new8); done.append("✓ 'ta bo'sh' tarjima")

# ===== 5. translations'ga quick_filters + band_count/ta_bosh kalitlari =====
# uz
old_uz = '    nfc_bind: "📡 NFC karta bog\'lash",'
new_uz = '    nfc_bind: "📡 NFC karta bog\'lash",\n    quick_filters: "Tezkor filtrlar",\n    clear_filters: "Filtrlarni tozalash",\n    band_count: "band",\n    ta_bosh: "ta bo\'sh",'
if old_uz in c and 'quick_filters:' not in c:
    c = c.replace(old_uz, new_uz, 1); done.append("✓ uz kalitlar")

# ru
old_ru = '    nfc_bind: "📡 Привязать NFC карту",'
new_ru = '    nfc_bind: "📡 Привязать NFC карту",\n    quick_filters: "Быстрые фильтры",\n    clear_filters: "Сбросить фильтры",\n    band_count: "занято",\n    ta_bosh: "свободно",'
if old_ru in c:
    c = c.replace(old_ru, new_ru, 1); done.append("✓ ru kalitlar")

# en
old_en = '    nfc_bind: "📡 Bind NFC card",'
new_en = '    nfc_bind: "📡 Bind NFC card",\n    quick_filters: "Quick filters",\n    clear_filters: "Clear filters",\n    band_count: "reserved",\n    ta_bosh: "available",'
if old_en in c:
    c = c.replace(old_en, new_en, 1); done.append("✓ en kalitlar")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print(d)
if not done: print("• Hech narsa o'zgarmadi (matnlar topilmadi)")
