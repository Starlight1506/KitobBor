from pathlib import Path

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

PROFILE_CODE = '''
# ============================================================
# FR-11: PROFIL BOSHQARUVI
# ============================================================
class ProfileUpdateRequest(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    student_id: Optional[str] = None

class PasswordChangeRequest(BaseModel):
    old_password: str
    new_password: str

class NFCBindRequest(BaseModel):
    nfc_uid: str

@app.get("/api/profile", tags=["Profile"])
def get_profile(current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT id, username, full_name, email, role, student_id, nfc_uid FROM users WHERE id = %s",
        (user_id,)
    )
    profile = cur.fetchone()
    cur.close()
    conn.close()
    if not profile:
        raise HTTPException(404, "Profil topilmadi")
    return profile

@app.put("/api/profile", tags=["Profile"])
def update_profile(data: ProfileUpdateRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    if data.full_name is not None:
        cur.execute("UPDATE users SET full_name = %s WHERE id = %s", (data.full_name, user_id))
    if data.email is not None:
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$', data.email):
            cur.close(); conn.close()
            raise HTTPException(400, "Email formati noto'g'ri")
        cur.execute("UPDATE users SET email = %s WHERE id = %s", (data.email.lower(), user_id))
    if data.student_id is not None:
        cur.execute("UPDATE users SET student_id = %s WHERE id = %s", (data.student_id, user_id))
    conn.commit()
    cur.execute(
        "SELECT id, username, full_name, email, role, student_id, nfc_uid FROM users WHERE id = %s",
        (user_id,)
    )
    profile = cur.fetchone()
    cur.close()
    conn.close()
    return {"message": "Profil yangilandi", "profile": profile}

@app.put("/api/profile/password", tags=["Profile"])
def change_password(data: PasswordChangeRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    if len(data.new_password) < 6:
        raise HTTPException(400, "Yangi parol kamida 6 belgi bo'lishi kerak")
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT password FROM users WHERE id = %s", (user_id,))
    row = cur.fetchone()
    if not row:
        cur.close(); conn.close()
        raise HTTPException(404, "Foydalanuvchi topilmadi")
    if not verify_password(data.old_password, row["password"]):
        cur.close(); conn.close()
        raise HTTPException(401, "Eski parol noto'g'ri")
    new_hash = hash_password(data.new_password)
    cur.execute("UPDATE users SET password = %s WHERE id = %s", (new_hash, user_id))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Parol muvaffaqiyatli o'zgartirildi"}

@app.put("/api/profile/nfc", tags=["Profile"])
def bind_nfc(data: NFCBindRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    uid = data.nfc_uid.strip()
    if not uid:
        raise HTTPException(400, "NFC UID bo'sh bo'lishi mumkin emas")
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM users WHERE nfc_uid = %s AND id != %s", (uid, user_id))
    if cur.fetchone():
        cur.close(); conn.close()
        raise HTTPException(409, "Bu NFC karta boshqa foydalanuvchiga biriktirilgan")
    cur.execute("UPDATE users SET nfc_uid = %s WHERE id = %s", (uid, user_id))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "NFC karta muvaffaqiyatli biriktirildi", "nfc_uid": uid}

'''

# HEALTH markeridan oldin qo'shish
marker = "# ============================================================\n# HEALTH"
if marker in c:
    c = c.replace(marker, PROFILE_CODE + marker, 1)
    F.write_text(c, encoding="utf-8")
    print("[OK] 4 ta profil endpoint qo'shildi")
else:
    print("[WARN] HEALTH marker topilmadi")
