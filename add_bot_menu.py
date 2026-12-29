from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# Bot token o'zgaruvchisi allaqachon bor, shunchaki yangi endpoint'lar qo'shamiz
bot_menu_code = '''

# ============================================================
# TELEGRAM BOT MENU (Mini App)
# ============================================================
@app.post("/api/bot/webhook", tags=["Bot"])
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
        await send_telegram_message(
            str(chat_id),
            "📚 <b>KitobBor</b> ga xush kelibsiz!\\n\\nQuyidagi menyudan foydalaning:",
            reply_markup=keyboard
        )
        return {"ok": True}
    
    return {"ok": True}

@app.post("/api/bot/callback", tags=["Bot"])
async def bot_callback(update: dict):
    """Telegram callback query handler"""
    if "callback_query" not in update:
        return {"ok": True}
    
    query = update["callback_query"]
    chat_id = query["message"]["chat"]["id"]
    data = query["data"]
    
    # Profil ko'rsatish
    if data == "profile":
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM users WHERE telegram_chat_id = %s", (str(chat_id),))
        user = cur.fetchone()
        cur.close()
        conn.close()
        
        if user:
            msg = f"👤 <b>Profil</b>\\n\\n"
            msg += f"Ism: {user['full_name']}\\n"
            msg += f"Login: @{user['username']}\\n"
            msg += f"UID: {user['nfc_uid'] or 'N/A'}\\n\\n"
            msg += f"💎 Kredit: <b>{user['credits']}</b>\\n"
            msg += f"🪙 Coin: <b>{user['coins']}</b>\\n"
            msg += f"⚠️ Ogohlantirish: {user['warnings']}/3"
            await send_telegram_message(str(chat_id), msg)
        else:
            await send_telegram_message(str(chat_id), "❌ Profil topilmadi. Avval saytda Telegram'ni ulang.")
        return {"ok": True}
    
    # Kontakt
    if data == "contact":
        msg = "📞 <b>Kontakt</b>\\n\\n"
        msg += "Tel: +998 90 671 50 6\\n"
        msg += "Telegram: @xoja1506\\n\\n"
        msg += "Savollaringiz bo'lsa, yuqoridagi raqamlarga murojaat qiling."
        await send_telegram_message(str(chat_id), msg)
        return {"ok": True}
    
    # Qidiruv (placeholder)
    if data == "search":
        await send_telegram_message(str(chat_id), "🔍 Qidiruv: Kitob nomini yozing (tez orada qo'shiladi)")
        return {"ok": True}
    
    # Katalog (placeholder)
    if data == "catalog":
        await send_telegram_message(str(chat_id), "📚 Katalog: Janr tanlang (tez orada qo'shiladi)")
        return {"ok": True}
    
    # Faol bronlar (placeholder)
    if data == "active_loans":
        await send_telegram_message(str(chat_id), "📖 Faol bronlar: (tez orada qo'shiladi)")
        return {"ok": True}
    
    # Bron tarixi (placeholder)
    if data == "loan_history":
        await send_telegram_message(str(chat_id), "📋 Bron tarixi: (tez orada qo'shiladi)")
        return {"ok": True}
    
    return {"ok": True}

'''

# Oxiriga qo'shish
c += bot_menu_code
F.write_text(c, encoding="utf-8")
print("[OK] Bot menyu handler'lari qo'shildi")
