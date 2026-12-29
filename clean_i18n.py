from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. Placeholder ichidagi <span> ni tozalash
# Eski: placeholder="<span data-i18n-placeholder="hero_search_placeholder">Kitob nomi...</span>"
# Yangi: placeholder="Kitob nomi..." data-i18n-placeholder="hero_search_placeholder"
old_placeholder = 'placeholder="<span data-i18n-placeholder="hero_search_placeholder">Kitob nomi, muallif, ISBN yoki kategoriya...</span>"'
new_placeholder = 'placeholder="Kitob nomi, muallif, ISBN yoki kategoriya..." data-i18n-placeholder="hero_search_placeholder"'
if old_placeholder in c:
    c = c.replace(old_placeholder, new_placeholder, 1)
    done.append("Placeholder <span> tozalandi")
else:
    done.append("WARN: placeholder topilmadi")

# 2. JS obyekti ichidagi <span> ni tozalash
# Eski: { id: "<span data-i18n="all">Barchasi</span>", label: "Barchasi", ... }
# Yangi: { id: "all", label: "Barchasi", ... }
old_id = '{ id: "<span data-i18n="all">Barchasi</span>", label: "Barchasi",'
new_id = '{ id: "all", label: "Barchasi",'
if old_id in c:
    c = c.replace(old_id, new_id, 1)
    done.append("JS obyektidagi <span> tozalandi (bu sintaksis xatosini tuzatadi)")
else:
    done.append("WARN: JS id topilmadi")

# 3. Boshqa <span data-i18n> larni tozalash — faqat data-i18n atributini qoldirish
# <span data-i18n="nav_home">Bosh sahifa</span> → <span data-i18n="nav_home">Bosh sahifa</span>
# Bu to'g'ri, lekin ba'zi joylarda class'lar buzilishi mumkin. Tekshirib qoldiramiz.

# 4. data-i18n="all" kalitini translations obyektiga moslashtirish
# "all" kaliti translations'da "all_categories" deb nomlangan, lekin HTML'da "all" deb ishlatilgan
# Shuning uchun translations obyektida "all" kalitini ham qo'shamiz
old_translations_all = 'all_categories: "Barchasi",'
new_translations_all = 'all_categories: "Barchasi",\n    all: "Barchasi",'
if old_translations_all in c and ',\n    all: "Barchasi",' not in c:
    c = c.replace(old_translations_all, new_translations_all, 1)
    done.append("translations'ga 'all' kaliti qo'shildi")

# Rus va Ingliz uchun ham
old_ru_all = 'all_categories: "Все",'
new_ru_all = 'all_categories: "Все",\n    all: "Все",'
if old_ru_all in c and ',\n    all: "Все",' not in c:
    c = c.replace(old_ru_all, new_ru_all, 1)
    done.append("Rus tiliga 'all' qo'shildi")

old_en_all = 'all_categories: "All",'
new_en_all = 'all_categories: "All",\n    all: "All",'
if old_en_all in c and ',\n    all: "All",' not in c:
    c = c.replace(old_en_all, new_en_all, 1)
    done.append("Ingliz tiliga 'all' qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
