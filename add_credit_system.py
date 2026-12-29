from pathlib import Path
import re

# ===== BACKEND =====
B = Path("backend/main.py")
b = B.read_text(encoding="utf-8")
done = []

# 1. return_loan ga +10 kredit qo'shish
old_return = 'return {"message": "Kitob qaytarildi"}'
new_return = '''# Kredit +10 qo'shish
    conn3 = get_db_connection()
    cur3 = conn3.cursor(cursor_factory=RealDictCursor)
    cur3.execute("SELECT student_id FROM loans WHERE id = %s", (loan_id,))
    loan_info = cur3.fetchone()
    if loan_info:
        cur3.execute("SELECT credits FROM users WHERE id = %s", (loan_info["student_id"],))
        user_info = cur3.fetchone()
        if user_info:
            new_credits = user_info["credits"] + 10
            new_coins = user_info.get("coins", 0)
            # 100 kreditdan keyin har 2 kredit = 1 coin
            if new_credits > 100:
                extra = new_credits - 100
                coins_to_add = extra // 2
                new_coins += coins_to_add
                new_credits = 100 + (extra % 2)
            cur3.execute("UPDATE users SET credits = %s, coins = %s WHERE id = %s",
                        (new_credits, new_coins, loan_info["student_id"]))
            conn3.commit()
    cur3.close()
    conn3.close()
    
    return {"message": "Kitob qaytarildi", "credits_added": 10}'''

if old_return in b and "Kredit +10 qo'shish" not in b:
    b = b.replace(old_return, new_return, 1)
    done.append("return_loan: +10 kredit + coin")
else:
    done.append("return_loan: allaqachon qo'shilgan")

# 2. cancel_reservation ga -10 kredit + warnings qo'shish
old_cancel = 'showToast(`"${book.title}" broni bekor qilindi.`, "info");'
# Bu frontend'da, backend'da cancel endpoint'ini topamiz
old_cancel_api = 'return {"message": "Bron bekor qilindi"}'
new_cancel_api = '''# Kredit -10 va warnings +1
    conn3 = get_db_connection()
    cur3 = conn3.cursor(cursor_factory=RealDictCursor)
    cur3.execute("SELECT reserved_by FROM books WHERE id = %s", (book_id,))
    book_info = cur3.fetchone()
    if book_info and book_info["reserved_by"]:
        cur3.execute("SELECT id, credits, warnings FROM users WHERE username = %s", (book_info["reserved_by"],))
        user_info = cur3.fetchone()
        if user_info:
            new_credits = max(0, user_info["credits"] - 10)
            new_warnings = user_info["warnings"] + 1
            blocked_until = None
            # 3 marta ogohlantirish → 7 kun blok
            if new_warnings >= 3:
                from datetime import datetime, timedelta
                blocked_until = datetime.now() + timedelta(days=7)
                new_warnings = 0
            cur3.execute("UPDATE users SET credits = %s, warnings = %s, blocked_until = %s WHERE id = %s",
                        (new_credits, new_warnings, blocked_until, user_info["id"]))
            conn3.commit()
            if blocked_until:
                logger.warning(f"User {user_info['id']} blocked for 7 days")
    cur3.close()
    conn3.close()
    
    return {"message": "Bron bekor qilindi", "credits_removed": 10}'''

if old_cancel_api in b and "Kredit -10" not in b:
    b = b.replace(old_cancel_api, new_cancel_api, 1)
    done.append("cancel_reservation: -10 kredit + warnings")
else:
    done.append("cancel_reservation: allaqachon qo'shilgan")

# 3. Login'da blok tekshiruvi
old_login_success = 'return {"access_token": access_token, "token_type": "bearer", "user": user_data}'
new_login_check = '''# Blok tekshiruvi
    if user_data.get("blocked_until"):
        from datetime import datetime
        blocked = user_data["blocked_until"]
        if isinstance(blocked, str):
            blocked = datetime.fromisoformat(blocked)
        if blocked > datetime.now():
            raise HTTPException(403, f"Akkauntingiz {blocked.strftime('%d.%m.%Y')} gacha bloklangan. Kutubxona ma'muriyatiga murojaat qiling.")
        else:
            # Blok muddati o'tgan, tozalash
            conn2 = get_db_connection()
            cur2 = conn2.cursor()
            cur2.execute("UPDATE users SET blocked_until = NULL WHERE id = %s", (user_id,))
            conn2.commit()
            cur2.close()
            conn2.close()
    
    return {"access_token": access_token, "token_type": "bearer", "user": user_data}'''

if old_login_success in b and "Blok tekshiruvi" not in b:
    b = b.replace(old_login_success, new_login_check, 1)
    done.append("login: blok tekshiruvi qo'shildi")
else:
    done.append("login: allaqachon qo'shilgan")

B.write_text(b, encoding="utf-8")

# ===== FRONTEND: Blok xatosini ko'rsatish =====
F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Login xatosida blok xabarini ko'rsatish
old_login_err = 'errBox.textContent = "Login yoki parol notoʼgʼri. Qayta urinib koʼring."; errBox.classList.remove("hidden");'
new_login_err = '''if (err.status === 403) {
            errBox.textContent = errData.detail || "Akkaunt bloklangan";
        } else {
            errBox.textContent = "Login yoki parol notoʼgʼri. Qayta urinib koʼring.";
        }
        errBox.classList.remove("hidden");'''

if old_login_err in c and "err.status === 403" not in c:
    c = c.replace(old_login_err, new_login_err, 1)
    done.append("frontend: blok xatosi ko'rsatish")
else:
    done.append("frontend: allaqachon qo'shilgan")

F.write_text(c, encoding="utf-8")

print("\n=== NATIJA ===")
for d in done:
    print("•", d)
