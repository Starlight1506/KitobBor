from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# Dark mode placeholder rangini aniq qilish
old_css = "[data-theme=\"dark\"] input::placeholder { color: #64748b !important; }"
new_css = "[data-theme=\"dark\"] input::placeholder { color: #94a3b8 !important; opacity: 1 !important; }"

if old_css in c:
    c = c.replace(old_css, new_css, 1)
    done.append("Placeholder rangi tuzatildi (#64748b → #94a3b8)")
else:
    # Agar topilmasa, qo'shamiz
    if "[data-theme=\"dark\"] input::placeholder" not in c:
        css_add = "[data-theme=\"dark\"] input::placeholder { color: #94a3b8 !important; opacity: 1 !important; }"
        se = c.find('</style>')
        c = c[:se] + css_add + c[se:]
        done.append("Placeholder CSS qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
