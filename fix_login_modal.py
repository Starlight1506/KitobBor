from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== Dark mode CSS qo'shimchalari =====
if "[data-theme=\"dark\"] .modal" not in c.split('</style>')[0]:
    css = '''
/* Dark mode - Modal tuzatish */
[data-theme="dark"] .fixed { background: rgba(15,23,42,0.95) !important; }
[data-theme="dark"] .bg-white\\/95, [data-theme="dark"] .bg-white { background: #1e293b !important; }
[data-theme="dark"] .text-navy { color: #f1f5f9 !important; }
[data-theme="dark"] .text-slate-600 { color: #cbd5e1 !important; }
[data-theme="dark"] .text-slate-500 { color: #94a3b8 !important; }
[data-theme="dark"] input { background: #0f172a !important; color: #f1f5f9 !important; border-color: rgba(201,168,91,0.3) !important; }
[data-theme="dark"] input::placeholder { color: #64748b !important; }
[data-theme="dark"] label { color: #d4b46a !important; }
[data-theme="dark"] .border-slate-200 { border-color: rgba(201,168,91,0.2) !important; }
[data-theme="dark"] .bg-gold { background: #b89444 !important; }
[data-theme="dark"] .bg-gold:hover { background: #d4b46a !important; }
[data-theme="dark"] .text-gold { color: #d4b46a !important; }
[data-theme="dark"] .text-gold-dark { color: #d4b46a !important; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("Dark mode modal CSS qo'shildi")
else:
    done.append("Dark mode modal CSS allaqachon bor")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
