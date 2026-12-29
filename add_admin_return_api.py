from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# Admin qaytarish endpoint'lari
api_code = '''

@app.get("/api/admin/returns/{nfc_uid}", tags=["Admin"])
def admin_get_returns(nfc_uid: str, current_user: dict = Depends(get_current_user)):
    """Talabaning faol bronlarini ko'rish (admin uchun)"""
    if current_user["role"] not in ["admin", "super_admin"]:
        raise HTTPException(403, "Faqat admin")
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM users WHERE nfc_uid = %s", (nfc_uid,))
    user = cur.fetchone()
    if not user:
        cur.close()
        conn.close()
        raise HTTPException(404, "Talaba topilmadi")
    
    cur.execute(
        "SELECT l.id as loan_id, b.title, b.author, l.checkout_date, l.due_date "
        "FROM loans l JOIN books b ON l.book_id = b.id "
        "WHERE l.student_id = %s AND l.returned_at IS NULL",
        (user["id"],)
    )
    loans = cur.fetchall()
    cur.close()
    conn.close()
    
    return {"loans": loans}

'''

# HEALTH marker'dan oldin qo'shish
health_marker = "# ============================================================\n# HEALTH"
if health_marker in c:
    c = c.replace(health_marker, api_code + health_marker, 1)
    print("[OK] Admin returns API qo'shildi")
else:
    c += api_code
    print("[OK] Admin returns API oxiriga qo'shildi")

F.write_text(c, encoding="utf-8")
print("✅ Admin returns API tayyor")
