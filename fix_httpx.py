from pathlib import Path
import re

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# 1. httpx import olib tashlash
c = re.sub(r'\nimport httpx\b', '', c)
c = c.replace('import httpx\n', '').replace('import httpx', '')
print("[OK] httpx import olib tashlandi")

# 2. json + urllib import qo'shish (agar yo'q bo'lsa)
if 'import urllib.request' not in c:
    c = c.replace('import os\n', 'import os\nimport json\nimport urllib.request\n', 1)
    print("[OK] urllib import qo'shildi")
if 'import json' not in c:
    c = c.replace('import os\n', 'import os\nimport json\n', 1)
    print("[OK] json import qo'shildi")

# 3. send_telegram_message ni urllib bilan almashtirish
new_send = '''def send_telegram_message(chat_id: str, text: str) -> bool:
    """Telegram bot orqali xabar yuborish (urllib - dependency yo'q)"""
    if not TELEGRAM_BOT_TOKEN:
        logger.warning("TELEGRAM_BOT_TOKEN o'rnatilmagan")
        return False
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = json.dumps({"chat_id": chat_id, "text": text, "parse_mode": "HTML"}).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        logger.error(f"Telegram xatosi: {e}")
        return False'''

old_send = re.search(
    r'async def send_telegram_message\(chat_id: str, text: str\) -> bool:.*?logger\.error\(f"Telegram xatosi: \{e\}"\)\s*\n\s*return False',
    c, re.DOTALL
)
if old_send:
    c = c[:old_send.start()] + new_send + c[old_send.end():]
    print("[OK] send_telegram_message urllib bilan almashtirildi")
else:
    print("[WARN] send_telegram_message topilmadi")

# 4. test_telegram ni sync qilish
c = c.replace('async def test_telegram(', 'def test_telegram(')
c = c.replace('success = await send_telegram_message(', 'success = send_telegram_message(')
print("[OK] test_telegram sync qilindi")

F.write_text(c, encoding="utf-8")
print("\n✅ httpx YO'QOLDI — urllib ishlatiladi")
