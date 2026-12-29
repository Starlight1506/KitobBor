from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# 1. httpx import qo'shish (agar yo'q bo'lsa)
if "import httpx" not in c:
    c = c.replace("import os\nimport re\nimport logging\nfrom typing import Optional", 
                  "import os\nimport re\nimport logging\nfrom typing import Optional\nimport httpx", 1)
    print("[OK] httpx import qo'shildi")

# 2. Telegram funksiyalari
telegram_code = '''
# ============================================================
# TELEGRAM BOT
# ============================================================
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")

async def send_telegram_message(chat_id: str, text: str) -> bool:
    if not TELEGRAM_BOT_TOKEN:
        logger.warning("TELEGRAM_BOT_TOKEN o'rnatilmagan")
        return False
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        async with httpx.AsyncClient() as client:
            res = await client.post(url, json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"}, timeout=10)
        return res.status_code == 200
    except Exception as e:
        logger.error(f"Telegram xatosi: {e}")
        return False

@app.put("/api/profile/telegram", tags=["Profile"])
def bind_telegram(data: dict, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    chat_id = data.get("chat_id", "").strip()
    if not chat_id:
        raise HTTPException(400, "Chat ID bo'sh bo'lishi mumkin emas")
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("UPDATE users SET telegram_chat_id = %s WHERE id = %s", (chat_id, user_id))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Telegram ulandi!", "chat_id": chat_id}

@app.get("/api/profile/telegram/test", tags=["Profile"])
async def test_telegram(current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT telegram_chat_id FROM users WHERE id = %s", (user_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row or not row["telegram_chat_id"]:
        raise HTTPException(400, "Avval Telegram chat_id ni bog'lang")
    success = await send_telegram_message(row["telegram_chat_id"], "✅ KitobBor test xabari!")
    if success:
        return {"message": "Test xabar yuborildi!"}
    else:
        raise HTTPException(500, "Telegram xatosi")

'''

# Oxiriga qo'shish (eng xavfsiz usul)
c += telegram_code
F.write_text(c, encoding="utf-8")
print("[OK] Telegram endpoint'lari oxiriga qo'shildi")
