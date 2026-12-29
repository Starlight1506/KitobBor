from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# 1. Admin panel strukturasini topish (view-admin section)
admin_start = c.find('<section id="view-admin"')
if admin_start == -1:
    print("[ERROR] view-admin topilmadi")
else:
    # Section tugashini topish
    i = admin_start
    depth = 0
    admin_end = None
    while i < len(c):
        if c.startswith('<section', i):
            depth += 1; i += 8
        elif c.startswith('</section>', i):
            depth -= 1
            if depth == 0:
                admin_end = i + 10; break
            i += 10
        else:
            i += 1
    
    if admin_end:
        new_admin = '''<section id="view-admin" class="hidden flex-1">
<div class="flex min-h-screen">
<!-- Sidebar -->
<aside class="w-64 bg-[#0f2236] text-white flex flex-col fixed h-full">
<div class="p-6 border-b border-white/10">
<h2 class="text-xl font-bold">KitobBor</h2>
<p class="text-xs text-white/60 mt-1">Admin Panel</p>
</div>
<nav class="flex-1 p-4 space-y-2">
<a onclick="switchView('home')" class="block px-4 py-3 rounded-lg hover:bg-white/10 cursor-pointer text-sm">🏠 Bosh sahifa</a>
<a class="block px-4 py-3 rounded-lg bg-white/10 text-sm font-semibold">📊 Boshqaruv</a>
<a class="block px-4 py-3 rounded-lg hover:bg-white/10 cursor-pointer text-sm">📚 Kitoblar</a>
<a class="block px-4 py-3 rounded-lg hover:bg-white/10 cursor-pointer text-sm">📋 Buyurtmalar</a>
<a class="block px-4 py-3 rounded-lg hover:bg-white/10 cursor-pointer text-sm">👥 Talabalar</a>
<a class="block px-4 py-3 rounded-lg hover:bg-white/10 cursor-pointer text-sm">📈 Hisobotlar</a>
</nav>
<div class="p-4 border-t border-white/10">
<button onclick="logout()" class="w-full px-4 py-2 rounded-lg bg-rose-500/20 text-rose-300 hover:bg-rose-500/30 text-sm">🚪 Chiqish</button>
</div>
</aside>

<!-- Main Content -->
<main class="flex-1 ml-64 p-8 bg-slate-50">
<!-- KPI Cards -->
<div class="grid grid-cols-4 gap-6 mb-8">
<div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
<p class="text-sm text-slate-500 mb-2">Jami kitoblar</p>
<p id="kpi-total" class="text-3xl font-bold text-navy">0</p>
</div>
<div class="bg-amber-400 rounded-2xl p-6 shadow-sm">
<p class="text-sm text-amber-900 mb-2">Bron qilingan</p>
<p id="kpi-reserved" class="text-3xl font-bold text-amber-950">0</p>
</div>
<div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
<p class="text-sm text-slate-500 mb-2">Mavjud</p>
<p id="kpi-available" class="text-3xl font-bold text-emerald-600">0</p>
</div>
<div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
<p class="text-sm text-slate-500 mb-2">NFC tasdiqlangan</p>
<p id="kpi-nfc" class="text-3xl font-bold text-navy">142</p>
</div>
</div>

<!-- Action Bar -->
<div class="flex items-center justify-between mb-6">
<h2 class="text-2xl font-bold text-navy">So'nggi buyurtmalar</h2>
<button onclick="openAddBookModal()" class="px-6 py-2.5 rounded-lg bg-navy hover:bg-navy-dark text-white text-sm font-semibold">+ Yangi kitob</button>
</div>

<!-- Table -->
<div class="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
<table class="w-full">
<thead class="bg-[#0f2236] text-white">
<tr>
<th class="px-6 py-4 text-left text-sm font-semibold">Talaba</th>
<th class="px-6 py-4 text-left text-sm font-semibold">Kitob</th>
<th class="px-6 py-4 text-left text-sm font-semibold">Sana</th>
<th class="px-6 py-4 text-left text-sm font-semibold">Holat</th>
<th class="px-6 py-4 text-right text-sm font-semibold">Amal</th>
</tr>
</thead>
<tbody id="admin-table-body" class="divide-y divide-slate-100"></tbody>
</table>
</div>

<!-- NFC Terminal -->
<div class="mt-8 bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
<h3 class="text-lg font-bold text-navy mb-4">📡 NFC Terminal</h3>
<div class="grid grid-cols-2 gap-4">
<button onclick="openNfcModal('pickup')" class="py-3 rounded-lg bg-navy hover:bg-navy-dark text-white font-semibold">📥 Olish</button>
<button onclick="openNfcModal('return')" class="py-3 rounded-lg bg-emerald-500 hover:bg-emerald-600 text-white font-semibold">📤 Qaytarish</button>
</div>
</div>
</main>
</div>
</section>'''

        c = c[:admin_start] + new_admin + c[admin_end:]
        print("[OK] Admin panel yangi dizaynga o'tkazildi")
    else:
        print("[WARN] Admin section tugashi topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Admin panel dizayni yangilandi")
