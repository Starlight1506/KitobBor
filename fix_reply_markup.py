from pathlib import Path
import re

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# Eski funksiya (2 ta argument)
old_func = '''def send_telegram_message(chat_id: str, text: str) -> bool:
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

# Yangi funksiya (reply_markup bilan)
new_func = '''def send_telegram_message(chat_id: str, text: str, reply_markup: dict = None) -> bool:
    """Telegram bot orqali xabar yuborish (urllib - dependency yo'q)"""
    if not TELEGRAM_BOT_TOKEN:
        logger.warning("TELEGRAM_BOT_TOKEN o'rnatilmagan")
        return False
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        body = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
        if reply_markup:
            body["reply_markup"] = reply_markup
        payload = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        logger.error(f"Telegram xatosi: {e}")
        return False'''

if old_func in c:
    c = c.replace(old_func, new_func, 1)
    print("[OK] send_telegram_message reply_markup qo'llab-quvvatlaydi")
else:
    print("[WARN] Eski funksiya topilmadi - boshqa formatda")

F.write_text(c, encoding="utf-8")
