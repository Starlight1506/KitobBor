from pathlib import Path
import re

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# 1. Eski bot_callback endpoint'ini olib tashlash
cb_start = c.find('@app.post("/api/bot/callback"')
if cb_start != -1:
    brace = c.find("{", cb_start)
    depth = 0
    end = brace
    for i in range(brace, len(c)):
        if c[i] == "{": depth += 1
        elif c[i] == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    # Keyingi bo'sh qatorlarni ham yutish
    while end < len(c) and c[end] == "\n": end += 1
    c = c[:cb_start] + c[end:]
    print("[OK] Eski bot_callback olib tashlandi")

# 2. Eski bot_webhook handler'ini topish (to'liq funksiya tanasi bilan)
wh_start = c.find('@app.post("/api/bot/webhook"')
if wh_start == -1:
    print("[ERROR] bot_webhook topilmadi!")
else:
    brace = c.find("{", wh_start)
    depth = 0
    wh_end = brace
    for i in range(brace, len(c)):
        if c[i] == "{": depth += 1
        elif c[i] == "}":
            depth -= 1
            if depth == 0:
                wh_end = i + 1
                break

    new_handler = '''@app.post("/api/bot/webhook", tags=["Bot"])
async def bot_webhook(update: dict):
    """Telegram bot - barcha update'lar shu yerdan"""
    try:
        # --- CALLBACK (tugma bosilganda) ---
        if "callback_query" in update:
            q = update["callback_query"]
            chat_id = str(q["message"]["chat"]["id"])
            data = q.get("data", "")
            _answer_callback(q["id"])
            _bot_action(chat_id, data)
            return {"ok": True}

        # --- MESSAGE (matn yuborilganda) ---
        if "message" not in update:
            return {"ok": True}
        msg = update["message"]
        chat_id = str(msg["chat"]["id"])
        text = (msg.get("text") or "").strip()

        if text == "/start":
            kb = {"inline_keyboard": [
                [{"text": "🔍 Qidiruv", "callback_data": "search"},
                 {"text": "📚 Katalog", "callback_data": "catalog"}],
                [{"text": "📖 Faol bronlarim", "callback_data": "active_loans"},
                 {"text": "📋 Bron tarixi", "callback_data": "loan_history"}],
                [{"text": "👤 Profil", "callback_data": "profile"},
                 {"text": "📞 Kontakt", "callback_data": "contact"}]]}
            send_telegram_message(chat_id,
                "📚 <b>KitobBor'ga xush kelibsiz!</b>\\n\\n"
                "Bizda sizni nima kutmoqda:\\n"
                "🔍 Kitob qidiruvi — ISBN, nom, muallif bo'yicha\\n"
                "📚 11 ta janr bo'yicha katalog\\n"
                "📖 2 soatlik onlayn bron\\n"
                "📋 Band kitoblarga navbat tizimi\\n"
                "💎 Kredit tizimi — har bir kitob uchun\\n"
                "📱 NFC karta — kitobni 3 soniyada olish\\n\\n"
                "Quyidagi menyuni tanlang 👇",
                reply_markup=kb)
            return {"ok": True}

        if text.startswith("/qidiruv"):
            query = text[len("/qidiruv"):].strip()
            _bot_search(chat_id, query)
            return {"ok": True}

        if text.startswith("/katalog"):
            query = text[len("/katalog"):].strip()
            _bot_catalog(chat_id, query)
            return {"ok": True}

        if text == "/bronlar":
            _bot_action(chat_id, "active_loans")
            return {"ok": True}

        if text == "/tarix":
            _bot_action(chat_id, "loan_history")
            return {"ok": True}

        if text == "/profil":
            _bot_action(chat_id, "profile")
            return {"ok": True}

        if text == "/kontakt":
            _bot_action(chat_id, "contact")
            return {"ok": True}

        return {"ok": True}
    except Exception as e:
        logger.error(f"Bot webhook xatosi: {e}")
        return {"ok": True}


def _answer_callback(query_id):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/answerCallbackQuery"
        payload = json.dumps({"callback_query_id": query_id}).encode()
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass


def _get_user_by_chat(chat_id):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM users WHERE telegram_chat_id = %s", (str(chat_id),))
    u = cur.fetchone()
    cur.close()
    conn.close()
    return u


def _bot_search(chat_id, query):
    if not query:
        send_telegram_message(chat_id,
            "🔍 <b>Kitob qidiruv</b>\\n\\nNom, muallif yoki ISBN yozing.\\n"
            "Masalan:\\n<code>/qidiruv python</code>\\n<code>/qidiruv Qodiriy</code>")
        return
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT * FROM books WHERE title ILIKE %s OR author ILIKE %s OR isbn ILIKE %s LIMIT 5",
        (f"%{query}%", f"%{query}%", f"%{query}%"))
    books = cur.fetchall()
    cur.close()
    conn.close()
    if not books:
        send_telegram_message(chat_id, f"😕 \\\"{query}\\\" bo'yicha kitob topilmadi.")
        return
    msg = f"🔍 \\\"{query}\\\" — {len(books)} ta topildi:\\n\\n"
    for b in books:
        avail = b.get("available", True)
        status = "✅ Mavjud" if avail else "❌ Band"
        qcnt = 0
        if not avail:
            conn2 = get_db_connection()
            cur2 = conn2.cursor()
            cur2.execute("SELECT COUNT(*) FROM queue WHERE book_id = %s", (b["id"],))
            qcnt = cur2.fetchone()[0]
            cur2.close()
            conn2.close()
        msg += f"📗 <b>{b['title']}</b>\\n"
        msg += f"✍️ {b['author']}\\n"
        msg += f"📍 {b.get('location') or b.get('shelf', '—')}\\n"
        msg += f"{status}"
        if not avail:
            msg += f" · 👥 Navbatda: {qcnt} ta"
        msg += f"\\n📖 Preview: https://kitobbor-tiu.vercel.app/?pdf={b['id']}\\n\\n"
    send_telegram_message(chat_id, msg[:4000])


def _bot_catalog(chat_id, query):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    if not query:
        cur.execute("SELECT category, COUNT(*) as cnt FROM books GROUP BY category ORDER BY category")
        cats = cur.fetchall()
        cur.close()
        conn.close()
        msg = "📚 <b>Katalog — janrlar</b>:\\n\\n"
        for k in cats:
            msg += f"• {k['category']} ({k['cnt']} ta)\\n"
        msg += "\\nTanlash uchun yozing:\\n<code>/katalog Tarix</code>"
        send_telegram_message(chat_id, msg)
        return
    cur.execute("SELECT * FROM books WHERE category ILIKE %s LIMIT 8", (f"%{query}%",))
    books = cur.fetchall()
    cur.close()
    conn.close()
    if not books:
        send_telegram_message(chat_id, f"😕 \\\"{query}\\\" janrida kitob topilmadi.")
        return
    msg = f"📚 <b>{query}</b> — {len(books)} ta kitob:\\n\\n"
    for b in books:
        msg += f"📗 {b['title']} — {b['author']}\\n"
        msg += f"{'✅ Mavjud' if b.get('available', True) else '❌ Band'} · 📍 {b.get('shelf', '—')}\\n\\n"
    send_telegram_message(chat_id, msg[:4000])


def _bot_loans(chat_id, active):
    user = _get_user_by_chat(chat_id)
    if not user:
        send_telegram_message(chat_id, "❌ Profil topilmadi. Avval saytda Telegram'ni ulang.")
        return
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    if active:
        cur.execute(
            "SELECT l.*, b.title, b.author, b.location FROM loans l "
            "JOIN books b ON l.book_id = b.id "
            "WHERE l.student_id = %s AND l.returned_at IS NULL "
            "ORDER BY l.checkout_date DESC", (user["id"],))
    else:
        cur.execute(
            "SELECT l.*, b.title, b.author, b.location FROM loans l "
            "JOIN books b ON l.book_id = b.id "
            "WHERE l.student_id = %s AND l.returned_at IS NOT NULL "
            "ORDER BY l.returned_at DESC LIMIT 10", (user["id"],))
    loans = cur.fetchall()
    cur.close()
    conn.close()
    if not loans:
        send_telegram_message(chat_id, "📭 Hozircha " + ("faol" if active else "tugagan") + " bronlar yo'q.")
        return
    msg = "📖 <b>Faol bronlar</b>:\\n\\n" if active else "📋 <b>Bron tarixi</b>:\\n\\n"
    for l in loans:
        due = l["due_date"].strftime("%d.%m.%Y") if l.get("due_date") else "—"
        ret = l["returned_at"].strftime("%d.%m.%Y") if l.get("returned_at") else "—"
        msg += f"📗 {l['title']}\\n"
        msg += f"📅 Olingan: {l['checkout_date'].strftime('%d.%m.%Y') if l.get('checkout_date') else '—'} · ⏰ Muddat: {due}"
        if not active:
            msg += f" · ✅ Qaytardi: {ret}"
        msg += "\\n\\n"
    send_telegram_message(chat_id, msg[:4000])


def _bot_action(chat_id, data):
    if data == "search":
        _bot_search(chat_id, "")
    elif data == "catalog":
        _bot_catalog(chat_id, "")
    elif data == "active_loans":
        _bot_loans(chat_id, True)
    elif data == "loan_history":
        _bot_loans(chat_id, False)
    elif data == "profile":
        user = _get_user_by_chat(chat_id)
        if not user:
            send_telegram_message(chat_id, "❌ Profil topilmadi. Avval saytda Telegram'ni ulang.")
            return
        msg = "👤 <b>Profil</b>\\n\\n"
        msg += f"📛 Ism: {user['full_name']}\\n"
        msg += f"🔑 Login: @{user['username']}\\n"
        msg += f"🆔 UID: {user.get('nfc_uid') or 'N/A'}\\n\\n"
        msg += f"💎 Kredit: <b>{user.get('credits', 100)}</b>\\n"
        msg += f"🪙 Coin: <b>{user.get('coins', 0)}</b>\\n"
        msg += f"⚠️ Ogohlantirish: {user.get('warnings', 0)}/3"
        send_telegram_message(chat_id, msg)
    elif data == "contact":
        send_telegram_message(chat_id,
            "📞 <b>Kontakt</b>\\n\\n"
            "📱 Tel: +998 90 671 50 06\\n"
            "✈️ Telegram: @xoja1506\\n\\n"
            "Savollaringiz bo'lsa — yuqoridagi raqamlarga murojaat qiling.")
'''
    c = c[:wh_start] + new_handler + c[wh_end:]
    F.write_text(c, encoding="utf-8")
    print("[OK] Bot webhook to'liq almashtirildi (Supabase + \\n tuzatilgan)")
