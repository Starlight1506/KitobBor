from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Eski "const kb3 = { scene:null, camera:null..." blokni topish va olib tashlash
# Bu eski Three.js koridor kodi
old_kb3_start = "const kb3 = { scene:null, camera:null, renderer:null, player:null, books:[], keys:{}, raycaster:new THREE.Raycaster(), hovered:null, inited:false };"

# Birinchi va ikkinchi uchraganini sanash
first = c.find(old_kb3_start)
second = c.find(old_kb3_start, first + 10)

if second != -1:
    # Ikkinchi e'lonni o'chirish (eskisini qoldirib, yangisini o'chirish yoki aksincha)
    # Yangi kod to'liqroq, shuning uchun birinchisini (eski) o'chiramiz
    # Birinchi e'lon oxirini topish (keyingi funksiya yoki bo'sh qator)
    end_of_first = c.find("\n\n", first)
    if end_of_first == -1:
        end_of_first = c.find("\nfunction ", first)
    
    if end_of_first != -1:
        # Birinchi kb3 e'lonidan keyingi funksiya boshigacha o'chirish
        # Ehtiyot: faqat birinchi kb3 blokni o'chirish
        c = c[:first] + c[second:]
        print("✓ Birinchi (eski) kb3 e'loni olib tashlandi")
    else:
        print("❌ Birinchi kb3 oxiri topilmadi")
elif first != -1:
    print("✓ Faqat 1 ta kb3 bor (to'g'ri)")
else:
    print("❌ kb3 topilmadi")

F.write_text(c, encoding="utf-8")
