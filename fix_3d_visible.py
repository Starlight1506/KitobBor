from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. CSS - kitoblarni ko'rinadigan qilish
old_css = ".kb3d-shelf { position: absolute; left: -40%; width: 220%; display: flex; gap: 46px; justify-content: center; align-items: center; transform-style: preserve-3d; }"
new_css = ".kb3d-shelf { position: absolute; left: 5%; width: 90%; display: flex; gap: 30px; justify-content: flex-start; align-items: center; transform-style: preserve-3d; overflow-x: auto; padding: 20px; }"
if old_css in c:
    c = c.replace(old_css, new_css, 1)
    done.append("Shelf pozitsiya tuzatildi")

# 2. Scene height
if "height: 520px" in c:
    c = c.replace("height: 520px", "height: 400px", 1)
    done.append("Scene height 400px")

# 3. Kitoblar alifbo tartibida
old_sort = "const scored = state.books.map(b => Object.assign({}, b, { _s: (b.rating||0)*10 + ((b.active_loans||0)+(b.active_reservations||0))*2 })).sort((a,b) => b._s - a._s).slice(0, 16);"
new_sort = "const scored = state.books.slice().sort((a,b) => a.title.localeCompare(b.title)).slice(0, 20);"
if old_sort in c:
    c = c.replace(old_sort, new_sort, 1)
    done.append("Alifbo tartibi qo'shildi")

# 4. Kitob o'lchami
old_size = "w-[118px] h-[168px]"
new_size = "w-[100px] h-[140px]"
if old_size in c:
    c = c.replace(old_size, new_size, 1)
    done.append("Kitob o'lchami kichraytirildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
