from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# Qaytarish endpoint'ini topish va avtomatik xabar qo'shish
old_return = '''@app.post("/api/loans/{loan_id}/return", tags=["Loans"])
def return_loan(loan_id: int, current_user: dict = Depends(get_current_user)):'''

new_return = '''@app.post("/api/loans/{loan_id}/return", tags=["Loans"])
def return_loan(loan_id: int, current_user: dict = Depends(get_current_user)):
    """Kitobni qaytarish + avtomatik kredit + navbat xabari"""'''

if old_return in c:
    c = c.replace(old_return, new_return, 1)
    print("[OK] return_loan izohi yangilandi")

# Qaytarish funksiyasining ichiga avtomatik xabar qo'shish
# "return {"message": "Kitob qaytarildi"}" dan oldin qo'shamiz
old_return_end = 'return {"message": "Kitob qaytarildi"}'

new_auto_notify = '''# Avtomatik kredit qo'shish
    conn2 = get_db_connection()
    cur2 = conn2.cursor(cursor_factory=RealDictCursor)
    cur2.execute("SELECT student_id FROM loans WHERE id = %s", (loan_id,))
    loan = cur2.fetchone()
    if loan:
        cur2.execute("UPDATE users SET credits = credits + 10 WHERE id = %s", (loan["student_id"],))
        conn2.commit()
    
    # Navbatdagi talabaga xabar yuborish
    cur2.execute("SELECT user_id FROM queue WHERE book_id = %s ORDER BY position ASC LIMIT 1", (book_id,))
    next_in_queue = cur2.fetchone()
    if next_in_queue:
        cur2.execute("SELECT telegram_chat_id FROM users WHERE id = %s", (next_in_queue["user_id"],))
        next_user = cur2.fetchone()
        if next_user and next_user["telegram_chat_id"]:
            send_telegram_message(
                next_user["telegram_chat_id"],
                f"📚 <b>Kitob bo'shadi!</b>\\\\n\\\\nSiz navbatda turgan kitob hozir mavjud.\\\\nBron qilish uchun saytga kiring."
            )
    cur2.close()
    conn2.close()
    
    return {"message": "Kitob qaytarildi"}'''

if old_return_end in c:
    c = c.replace(old_return_end, new_auto_notify, 1)
    print("[OK] Avtomatik kredit + navbat xabari qo'shildi")
else:
    print("[WARN] return_loan tugashi topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ FR-12 avtomatik xabar tayyor")
