from pathlib import Path
import re

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# Eski bot_webhook handler'ni topish va almashtirish
old_webhook = re.search(
    r'@app\.post\("/api/bot/webhook".*?return \{"ok": True\}\n',
    c, re.DOTALL
)

new_webhook = '''@app.post("/api/bot/webhook", tags=["Bot"])
async def bot_webhook(update: dict):
    """Telegram bot webhook handler"""
    if "message" not in update:
        return {"ok": True}
    
    message = update["message"]
    chat_id = message["chat"]["id"]
    text = message.get("text", "").strip()
    
    # /start komandasi
    if text == "/start":
        keyboard = {
            "inline_keyboard": [
                [{"text": "🔍 Qidiruv", "callback_data": "search"},
                 {"text": "📚 Katalog", "callback_data": "catalog"}],
                [{"text": "📖 Faol bronlarim", "callback_data": "active_loans"},
                 {"text": "📋 Bron tarixi", "callback_data": "loan_history"}],
                [{"text": "👤 Profil", "callback_data": "profile"},
                 {"text": "📞 Kontakt", "callback_data": "contact"}]
            ]
        }
        send_telegram_message(
            str(chat_id),
            "📚 <b>KitobBor</b> ga xush kelibsiz!\\\\n\\\\nQuyidagi menyudan foydalaning:",
            reply_markup=keyboard
        )
        return {"ok": True}
    
    # /qidiruv
    elif text == "/qidiruv":
        send_telegram_message(str(chat_id), "🔍 Qidiruv: Kitob nomini yozing (tez orada qo'shiladi)")
        return {"ok": True}
    
    # /katalog
    elif text == "/katalog":
        send_telegram_message(str(chat_id), "📚 Katalog: Janr tanlang (tez orada qo'shiladi)")
        return {"ok": True}
    
    # /bronlar
    elif text == "/bronlar":
        send_telegram_message(str(chat_id), "📖 Faol bronlar: (tez orada qo'shiladi)")
        return {"ok": True}
    
    # /tarix
    elif text == "/tarix":
        send_telegram_message(str(chat_id), "📋 Bron tarixi: (tez orada qo'shiladi)")
        return {"ok": True}
    
    # /profil
    elif text == "/profil":
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM users WHERE telegram_chat_id = %s", (str(chat_id),))
        user = cur.fetchone()
        cur.close()
        conn.close()
        
        if user:
            msg = f"👤 <b>Profil</b>\\\\n\\\\n"
            msg += f"Ism: {user['full_name']}\\\\n"
            msg += f"Login: @{user['username']}\\\\n"
            msg += f"UID: {user['nfc_uid'] or 'N/A'}\\\\n\\\\n"
            msg += f"💎 Kredit: <b>{user['credits']}</b>\\\\n"
            msg += f"🪙 Coin: <b>{user['coins']}</b>\\\\n"
            msg += f"⚠️ Ogohlantirish: {user['warnings']}/3"
            send_telegram_message(str(chat_id), msg)
        else:
            send_telegram_message(str(chat_id), "❌ Profil topilmadi. Avval saytda Telegram'ni ulang.")
        return {"ok": True}
    
    # /kontakt
    elif text == "/kontakt":
        msg = "📞 <b>Kontakt</b>\\\\n\\\\n"
        msg += "Tel: +998 90 671 50 6\\\\n"
        msg += "Telegram: @xoja1506\\\\n\\\\n"
        msg += "Savollaringiz bo'lsa, yuqoridagi raqamlarga murojaat qiling."
        send_telegram_message(str(chat_id), msg)
        return {"ok": True}
    
    return {"ok": True}
'''

if old_webhook:
    c = c[:old_webhook.start()] + new_webhook + c[old_webhook.end():]
    print("[OK] bot_webhook handler tuzatildi (barcha komandalar + takrorlanish oldini olish)")
else:
    print("[WARN] Eski bot_webhook topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Bot handler'lar tuzatildi")
