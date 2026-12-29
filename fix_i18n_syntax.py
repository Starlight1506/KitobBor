from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Eski translations obyektini topish va olib tashlash
start = c.find('// ===== I18N TRANSLATIONS =====')
if start != -1:
    # Obyekt tugashini topish (function setLanguage gacha)
    end = c.find('function setLanguage', start)
    if end != -1:
        # setLanguage funksiyasini ham olib tashlash
        end_func = c.find('function updateThemeIcon', end)
        if end_func != -1:
            c = c[:start] + c[end_func:]
            print("✅ Eski I18N kodi olib tashlandi")
        else:
            print("❌ updateThemeIcon topilmadi")
    else:
        print("❌ setLanguage topilmadi")
else:
    print("❌ I18N kodi topilmadi")

F.write_text(c, encoding="utf-8")
