from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Admin panelga "Kitob qaytarish" bo'limi qo'shish
return_section = '''
<div class="bg-white rounded-2xl p-6 shadow-soft border border-gold/35 space-y-4">
<div class="flex items-center gap-3">
<div class="w-10 h-10 rounded-xl bg-emerald-500 text-white flex items-center justify-center shrink-0">
<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
</div>
<div>
<h3 class="font-bold text-base text-navy">Kitob Qaytarish</h3>
<p class="text-xs text-slate-500">Talaba NFC UID orqali</p>
</div>
</div>
<p class="text-xs text-slate-600 leading-relaxed">Talabaning NFC karta UID raqamini kiriting va uning faol bronlarini ko'ring. "Qaytarish" tugmasini bosganingizda kitob avtomatik qaytariladi, kredit +10 qo'shiladi va navbatdagi talabaga xabar yuboriladi.</p>
<form onsubmit="handleAdminReturnSubmit(event)" class="space-y-3.5">
<div>
<label class="block text-xs font-bold text-navy mb-1">Talaba NFC UID</label>
<input type="text" id="admin-return-uid" required placeholder="Masalan: 912F7716" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 font-mono text-sm focus:border-gold focus:outline-none"/>
</div>
<button type="submit" id="admin-return-btn" class="w-full py-3 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-sm font-bold shadow-xs transition-all active:scale-95">🔍 Bronlarni ko'rish</button>
</form>
<div id="admin-return-list" class="space-y-3"></div>
</div>
'''

# NFC tasdiqlash bo'limidan keyin qo'shish
marker = 'NFC orqali tasdiqlash'
if marker in c:
    idx = c.find(marker)
    # Bu so'zdan keyingi </div> ni topish (form tugashi)
    end_form = c.find('</form>', idx)
    # Keyingi </div> ni topish (asosiy bo'lim tugashi)
    end_section = c.find('</div>', end_form)
    end_section = c.find('</div>', end_section + 6)
    
    if end_section != -1:
        c = c[:end_section] + return_section + c[end_section:]
        print("[OK] Admin qaytarish bo'limi qo'shildi")
    else:
        print("[WARN] NFC bo'limi tugashi topilmadi")
else:
    print("[WARN] NFC marker topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Admin qaytarish UI qo'shildi")
