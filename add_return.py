from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

RETURN_CODE = '''
# ============================================================
# FR-13: KITOB QAYTARISH + SMART QUEUE
# ============================================================
@app.get("/api/loans/my", tags=["Loans"])
def get_my_loans(current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        """SELECT l.*, b.title, b.author, b.location,
           (l.due_date IS NOT NULL AND l.due_date < NOW()::timestamp) AS is_overdue
           FROM loans l JOIN books b ON l.book_id = b.id
           WHERE l.student_id = %s ORDER BY l.checkout_date DESC""",
        (user_id,)
    )
    loans = cur.fetchall()
    cur.close()
    conn.close()
    return loans

@app.post("/api/loans/{loan_id}/return", tags=["Loans"])
def return_loan(loan_id: int, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM loans WHERE id = %s", (loan_id,))
    loan = cur.fetchone()
    if not loan:
        cur.close(); conn.close()
        raise HTTPException(404, "Olish topilmadi")
    if loan["returned_at"] is not None:
        cur.close(); conn.close()
        raise HTTPException(400, "Kitob allaqachon qaytarilgan")
    if current_user["role"] not in ["admin", "super_admin"] and loan["student_id"] != user_id:
        cur.close(); conn.close()
        raise HTTPException(403, "Sizda ruxsat yo'q")
    cur.execute(
        "UPDATE loans SET returned_at = NOW(), return_date = NOW(), status = 'returned' WHERE id = %s",
        (loan_id,)
    )
    book_id = loan["book_id"]
    cur.execute("UPDATE books SET available = TRUE WHERE id = %s", (book_id,))
    next_user = None
    try:
        cur.execute(
            "SELECT id, user_id FROM queue WHERE book_id = %s ORDER BY created_at ASC LIMIT 1",
            (book_id,)
        )
        nxt = cur.fetchone()
        if nxt:
            expires = datetime.now(timezone.utc) + timedelta(hours=2)
            cur.execute(
                "INSERT INTO reservations (user_id, book_id, expires_at, status) VALUES (%s, %s, %s, 'active')",
                (nxt["user_id"], book_id, expires)
            )
            cur.execute("DELETE FROM queue WHERE id = %s", (nxt["id"],))
            next_user = nxt["user_id"]
    except Exception:
        conn.rollback()
    conn.commit()
    cur.close()
    conn.close()
    msg = "Kitob muvaffaqiyatli qaytarildi!"
    if next_user:
        msg += " Navbatdagi talabaga avtomatik 2 soatlik bron berildi."
    return {"message": msg, "auto_reserved_user": next_user}

'''

marker = "# ============================================================\n# HEALTH"
if marker in c:
    c = c.replace(marker, RETURN_CODE + marker, 1)
    F.write_text(c, encoding="utf-8")
    print("[OK] Qaytarish + Smart Queue qo'shildi")
else:
    print("[WARN] HEALTH marker topilmadi")
