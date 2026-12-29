from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# Dark mode CSS qo'shimchasi - info box uchun
if "[data-theme=\"dark\"] .bg-amber-50" not in c.split('</style>')[0]:
    css = '''
/* Dark mode - Login info box tuzatish */
[data-theme="dark"] .bg-amber-50, [data-theme="dark"] .bg-yellow-50, [data-theme="dark"] .bg-orange-50 {
  background: rgba(184,148,68,0.15) !important;
  border-color: rgba(184,148,68,0.3) !important;
}
[data-theme="dark"] .bg-amber-50 *, [data-theme="dark"] .bg-yellow-50 *, [data-theme="dark"] .bg-orange-50 * {
  color: #f1f5f9 !important;
}
[data-theme="dark"] .bg-amber-100, [data-theme="dark"] .bg-yellow-100 {
  background: rgba(184,148,68,0.2) !important;
}
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("Info box dark mode CSS qo'shildi")
else:
    done.append("Info box CSS allaqachon bor")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
