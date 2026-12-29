from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# 1. NFC bog'lash bo'limidan keyin Telegram bo'limi qo'shish
telegram_section = '''
<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">
  <div class="flex items-center justify-between mb-5">
    <h3 class="font-bold text-lg text-navy">📱 Telegram ulanish</h3>
    <button type="button" onclick="bindTelegram()" class="px-4 py-2 rounded-full bg-blue-500 hover:bg-blue-600 text-white text-xs font-bold transition-colors">🔗 Ulash</button>
  </div>
  <div class="flex items-center gap-4">
    <div class="flex-1">
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Telegram Chat ID</label>
      <input type="text" id="profile-telegram-chat" placeholder="@userinfobot dan oling" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm font-mono outline-none"/>
    </div>
    <div class="text-xs text-slate-500 max-w-xs">
      <p>💡 <b>1-qadam:</b> Telegram'da @userinfobot ga yozing</p>
      <p>💡 <b>2-qadam:</b> ID raqamingizni nusxalang</p>
      <p>💡 <b>3-qadam:</b> "Ulash" tugmasini bosing</p>
    </div>
  </div>
  <div class="mt-3 flex gap-2">
    <button type="button" onclick="testTelegram()" class="px-4 py-2 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors">📨 Test xabar yuborish</button>
    <span id="telegram-status" class="text-xs text-slate-500 self-center"></span>
  </div>
</div>
'''

# NFC bo'limining </div> tagidan keyin qo'shish
marker = '💡 Arduino NFC'
if marker in c:
    idx = c.find(marker)
    end_div = c.find('</div>', idx)
    if end_div != -1:
        # Keyingi </div> ni topish (bo'lim tugashi)
        end_section = c.find('</div>', end_div + 6)
        if end_section != -1:
            c = c[:end_section] + telegram_section + c[end_section:]
            print("[OK] Telegram bo'limi qo'shildi")
        else:
            print("[WARN] NFC bo'limi tugashi topilmadi")
    else:
        print("[WARN] NFC div topilmadi")
else:
    print("[WARN] NFC marker topilmadi")

# 2. JavaScript funksiyalari
telegram_js = '''
async function bindTelegram() {
  const state = window.state;
  if (!state || !state.token) { showToast("Avval tizimga kiring", "error"); return; }
  const chatId = document.getElementById("profile-telegram-chat").value.trim();
  if (!chatId) { showToast("Chat ID kiriting", "error"); return; }
  try {
    const res = await fetch(API_BASE + "/profile/telegram", {
      method: "PUT",
      headers: { "Content-Type": "application/json", "Authorization": "Bearer " + state.token },
      body: JSON.stringify({ chat_id: chatId })
    });
    const result = await res.json();
    if (res.ok) {
      showToast("✅ Telegram ulandi!", "success");
      document.getElementById("telegram-status").textContent = "✅ Ulangan";
    } else {
      showToast("❌ " + (result.detail || "Xatolik"), "error");
    }
  } catch(e) { showToast("❌ Tarmoq xatosi", "error"); }
}

async function testTelegram() {
  const state = window.state;
  if (!state || !state.token) { showToast("Avval tizimga kiring", "error"); return; }
  const statusEl = document.getElementById("telegram-status");
  if (statusEl) statusEl.textContent = "⏳ Yuborilmoqda...";
  try {
    const res = await fetch(API_BASE + "/profile/telegram/test", {
      headers: { "Authorization": "Bearer " + state.token }
    });
    const result = await res.json();
    if (res.ok) {
      showToast("✅ Test xabar yuborildi! Telegram'ni tekshiring", "success");
      if (statusEl) statusEl.textContent = "✅ Test muvaffaqiyatli";
    } else {
      showToast("❌ " + (result.detail || "Xatolik"), "error");
      if (statusEl) statusEl.textContent = "❌ Xato";
    }
  } catch(e) { showToast("❌ Tarmoq xatosi", "error"); if (statusEl) statusEl.textContent = "❌ Xato"; }
}
'''

# bindNFC funksiyasidan keyin qo'shish
marker2 = "async function bindNFC() {"
if marker2 in c:
    # bindNFC tugashini topish
    idx = c.find(marker2)
    brace = c.find("{", idx)
    depth = 0
    end_idx = brace
    for i in range(brace, len(c)):
        if c[i] == "{": depth += 1
        elif c[i] == "}":
            depth -= 1
            if depth == 0:
                end_idx = i + 1
                break
    c = c[:end_idx] + "\n\n" + telegram_js + c[end_idx:]
    print("[OK] Telegram JS funksiyalari qo'shildi")
else:
    print("[WARN] bindNFC topilmadi")

# 3. loadProfile'ga telegram chat_id yuklash qo'shish
old_load = "if (nf) nf.value = profile.nfc_uid || '';"
new_load = "if (nf) nf.value = profile.nfc_uid || '';\n      const tc = document.getElementById('profile-telegram-chat');\n      if (tc) tc.value = profile.telegram_chat_id || '';"
if old_load in c:
    c = c.replace(old_load, new_load, 1)
    print("[OK] loadProfile'ga telegram qo'shildi")

F.write_text(c, encoding="utf-8")
print("✅ Telegram frontend tayyor")
