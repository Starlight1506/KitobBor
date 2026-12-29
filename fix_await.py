from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# bot_webhook da await ni olib tashlash
c = c.replace('await send_telegram_message(', 'send_telegram_message(', 1)

# bot_callback da ham await ni olib tashlash (agar bo'lsa)
c = c.replace('await send_telegram_message(', 'send_telegram_message(')

F.write_text(c, encoding="utf-8")
print("[OK] await olib tashlandi (send_telegram_message sync funksiya)")
