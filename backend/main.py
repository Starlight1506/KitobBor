from backend.routers import dictionaries
"""
KitobBor Backend API — Render + Supabase
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timedelta, timezone
from contextlib import asynccontextmanager
import asyncio
import os
import json
import urllib.request
import re
import logging
from typing import Optional

from backend.database import get_db_connection
from backend.security import (
    verify_password,
    hash_password,
    create_access_token,
    get_current_user,
    require_admin
)
from psycopg2.extras import RealDictCursor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kitobbor")

# ============================================================
# LIFESPAN — TTL CLEANUP
# ============================================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    async def cleanup():
        while True:
            try:
                conn = get_db_connection()
                cur = conn.cursor()
                cur.execute("""
                    UPDATE reservations
                    SET status = 'expired'
                    WHERE status = 'active' AND expires_at < NOW()
                """)
                conn.commit()
                cur.close()
                conn.close()
            except Exception as e:
                logger.error(f"TTL cleanup xatosi: {e}")
            await asyncio.sleep(300)

    task = asyncio.create_task(cleanup())
    yield
    task.cancel()

# ============================================================
# APP
# ============================================================
app = FastAPI(title="KitobBor API", version="2.0", lifespan=lifespan)

# ============================================================
# CORS — barcha vercel subdomain + localhost ga ruxsat
# ============================================================
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https://.*\.vercel\.app|http://localhost:\d+|http://127\.0\.0\.1:\d+",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# ============================================================
# MODELLAR
# ============================================================
class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    full_name: str
    username: str
    email: str
    password: str
    student_id: Optional[str] = None

class ReserveRequest(BaseModel):
    book_id: int

class NFCLoginRequest(BaseModel):
    nfc_uid: str

class QueueJoinRequest(BaseModel):
    book_id: int

class RoleUpdateRequest(BaseModel):
    role: str

class ÇeckoutRequest(BaseModel):
    barcode: str
    student_id: int
    mode: str = "student"

class BookCreateRequest(BaseModel):
    title: str
    author: str
    category: str = "Umumiy"
    location: str = "Zal: 1 | Javon: A | Tokcha: 1"
    barcode: Optional[str] = None

# ============================================================
# AUTH
# ============================================================
@app.post("/api/login", tags=["Auth"])
def login(data: LoginRequest):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT id, username, password, role, full_name, nfc_uid FROM users WHERE username = %s",
        (data.username.strip().lower(),)
    )
    user = cur.fetchone()
    cur.close()
    conn.close()

    if not user or not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Login yoki parol notoʼgʼri")

    token = create_access_token({
        "sub": str(user["id"]),
        "username": user["username"],
        "role": user["role"],
        "full_name": user["full_name"],
        "nfc_uid": user.get("nfc_uid") or ""
    })
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"],
            "full_name": user["full_name"],
            "nfc_uid": user.get("nfc_uid") or ""
        }
    }

@app.post("/api/register", tags=["Auth"])
def register(data: RegisterRequest):
    if len(data.password) < 6:
        raise HTTPException(400, "Parol kamida 6 belgi boʼlishi kerak")
    if not re.match(r'^[a-zA-Z0-9_]+$', data.username):
        raise HTTPException(400, "Username faqat harf, raqam va _ boʼlishi kerak")
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', data.email):
        raise HTTPException(400, "Email formati notoʼgʼri")

    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM users WHERE username = %s", (data.username.lower(),))
    if cur.fetchone():
        cur.close(); conn.close()
        raise HTTPException(409, "Bu username allaqachon band")
    cur.execute("SELECT id FROM users WHERE email = %s", (data.email.lower(),))
    if cur.fetchone():
        cur.close(); conn.close()
        raise HTTPException(409, "Bu email allaqachon roʼyxatdan oʼtgan")

    hashed = hash_password(data.password)
    cur.execute(
        """INSERT INTO users (username, password, email, full_name, role, student_id)
           VALUES (%s, %s, %s, %s, 'user', %s)
           RETURNING id, username, full_name, role""",
        (data.username.lower(), hashed, data.email.lower(), data.full_name, data.student_id)
    )
    new_user = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Muvaffaqiyatli roʼyxatdan oʼtdingiz!", "user": new_user}

@app.get("/api/auth/me", tags=["Auth"])
def get_me(current_user: dict = Depends(get_current_user)):
    return {
        "id": current_user.get("sub"),
        "username": current_user.get("username"),
        "role": current_user.get("role"),
        "full_name": current_user.get("full_name"),
        "nfc_uid": current_user.get("nfc_uid", "")
    }

# ============================================================
# KITOBLAR
# ============================================================
@app.get("/api/books", tags=["Books"])
def get_books(limit: int = 1000, offset: int = 0, category: str = None, search: str = None):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    where = "WHERE 1=1"
    params = []
    if category:
        where += " AND category = %s"
        params.append(category)
    if search:
        where += " AND (title ILIKE %s OR author ILIKE %s)"
        params.extend([f"%{search}%", f"%{search}%"])

    cur.execute(
        f"SELECT *, COALESCE(copies, 1) AS total_copies FROM books {where} ORDER BY id LIMIT %s OFFSET %s",
        params + [limit, offset]
    )
    books = cur.fetchall()

    res_map = {}
    try:
        cur.execute("""
            SELECT book_id, COUNT(*) as cnt FROM reservations
            WHERE status = 'active' AND expires_at > NOW()
            GROUP BY book_id
        """)
        res_map = {r["book_id"]: r["cnt"] for r in cur.fetchall()}
    except Exception:
        conn.rollback()

    loan_map = {}
    try:
        cur.execute("""
            SELECT book_id, COUNT(*) as cnt FROM loans
            WHERE returned_at IS NULL
            GROUP BY book_id
        """)
        loan_map = {r["book_id"]: r["cnt"] for r in cur.fetchall()}
    except Exception:
        conn.rollback()

    for b in books:
        total = b.get("total_copies") or 1
        reserved = res_map.get(b["id"], 0)
        loaned = loan_map.get(b["id"], 0)
        b["active_reservations"] = reserved
        b["active_loans"] = loaned
        b["available_copies"] = max(0, total - reserved - loaned)
        b["is_available"] = b["available_copies"] > 0
        b["available"] = b["is_available"]

    cur.close()
    conn.close()
    return {"books": books, "count": len(books)}

@app.post("/api/books", tags=["Books"])
def create_book(data: BookCreateRequest, admin: dict = Depends(require_admin)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    if data.barcode:
        cur.execute("SELECT id FROM books WHERE barcode = %s", (data.barcode,))
        if cur.fetchone():
            cur.close(); conn.close()
            raise HTTPException(409, "Bu barcode allaqachon mavjud")
    cur.execute(
        """INSERT INTO books (title, author, category, location, barcode, available, copies)
           VALUES (%s, %s, %s, %s, %s, TRUE, 1)
           RETURNING *""",
        (data.title, data.author, data.category, data.location, data.barcode)
    )
    book = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Kitob qoʼshildi", "book": book}

@app.patch("/api/books/{book_id}/toggle", tags=["Books"])
def toggle_book(book_id: int, admin: dict = Depends(require_admin)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("UPDATE books SET available = NOT available WHERE id = %s RETURNING id, available", (book_id,))
    book = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not book:
        raise HTTPException(404, "Kitob topilmadi")
    return {"message": "Holat oʼzgartirildi", "book": book}

# ============================================================
# BRON
# ============================================================
@app.post("/api/reserve", tags=["Reservations"])
def reserve_book(data: ReserveRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("SELECT id FROM reservations WHERE user_id = %s AND status = 'active'", (user_id,))
    if cur.fetchone():
        cur.close(); conn.close()
        raise HTTPException(400, "Sizda allaqachon faol bron mavjud")

    cur.execute("SELECT id FROM books WHERE id = %s FOR UPDATE", (data.book_id,))
    if not cur.fetchone():
        conn.rollback(); cur.close(); conn.close()
        raise HTTPException(404, "Kitob topilmadi")

    cur.execute("""
        SELECT COUNT(*) as cnt FROM reservations
        WHERE book_id = %s AND status = 'active' AND expires_at > NOW()
    """, (data.book_id,))
    reserved_count = cur.fetchone()["cnt"]

    cur.execute("SELECT COALESCE(copies, 1) as copies FROM books WHERE id = %s", (data.book_id,))
    copies = cur.fetchone()["copies"]

    if reserved_count >= copies:
        conn.rollback(); cur.close(); conn.close()
        raise HTTPException(400, "Kitob band. Navbatga yoziling.")

    expires = datetime.now(timezone.utc) + timedelta(hours=2)
    cur.execute(
        """INSERT INTO reservations (user_id, book_id, expires_at, status)
           VALUES (%s, %s, %s, 'active')
           RETURNING id, user_id, book_id, expires_at""",
        (user_id, data.book_id, expires)
    )
    res = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Kitob 2 soatga bron qilindi", "reservation": res}

@app.delete("/api/reserve/{book_id}", tags=["Reservations"])
def cancel_reservation(book_id: int, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "UPDATE reservations SET status = 'cancelled' WHERE book_id = %s AND user_id = %s AND status = 'active' RETURNING id",
        (book_id, user_id)
    )
    if not cur.fetchone():
        cur.close(); conn.close()
        raise HTTPException(404, "Faol bron topilmadi")
    conn.commit()
    cur.close()
    conn.close()
    # Kredit -10 va warnings +1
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
    
    return {"message": "Bron bekor qilindi", "credits_removed": 10}

# ============================================================
# NFC
# ============================================================
@app.post("/api/nfc/login", tags=["NFC"])
def nfc_login(data: NFCLoginRequest):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT id, username, role, full_name, nfc_uid FROM users WHERE nfc_uid = %s",
        (data.nfc_uid.strip(),)
    )
    user = cur.fetchone()
    cur.close()
    conn.close()
    if not user:
        raise HTTPException(404, "Bu NFC karta tizimda topilmadi")
    token = create_access_token({
        "sub": str(user["id"]),
        "username": user["username"],
        "role": user["role"],
        "full_name": user["full_name"],
        "nfc_uid": user.get("nfc_uid") or ""
    })
    return {
        "message": "NFC orqali muvaffaqiyatli kirdingiz",
        "access_token": token,
        "token_type": "bearer",
        "user": user
    }

@app.post("/api/nfc/confirm", tags=["NFC"])
def confirm_nfc_pickup(data: ReserveRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT id FROM reservations WHERE book_id = %s AND user_id = %s AND status = 'active'",
        (data.book_id, user_id)
    )
    res = cur.fetchone()
    if not res:
        cur.close(); conn.close()
        raise HTTPException(404, "Faol bron topilmadi")
    cur.execute("UPDATE reservations SET status = 'completed' WHERE id = %s", (res["id"],))
    cur.execute(
        """INSERT INTO loans (book_id, student_id, checkout_date, due_date, status)
           VALUES (%s, %s, NOW(), NOW() + INTERVAL '10 days', 'active')
           RETURNING id""",
        (data.book_id, user_id)
    )
    loan = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Kitob olindi! 10 kun ichida qaytaring.", "loan_id": loan["id"]}

# ============================================================
# LOANS / BARCODE
# ============================================================
@app.post("/api/loans/checkout", tags=["Loans"])
def checkout_book(data: ÇeckoutRequest, current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id, title, available FROM books WHERE barcode = %s", (data.barcode.strip(),))
    book = cur.fetchone()
    if not book:
        cur.close(); conn.close()
        raise HTTPException(404, f"Barcode ({data.barcode}) topilmadi")
    if not book["available"]:
        cur.close(); conn.close()
        raise HTTPException(400, "Kitob band")
    cur.execute(
        "INSERT INTO loans (book_id, student_id, checkout_date, due_date, status) VALUES (%s, %s, NOW(), NOW() + INTERVAL '10 days', 'active') RETURNING id",
        (book["id"], data.student_id)
    )
    loan = cur.fetchone()
    cur.execute("UPDATE books SET available = FALSE WHERE id = %s", (book["id"],))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Kitob muvaffaqiyatli olindi!", "loan_id": loan["id"]}

# ============================================================
# QUEUE
# ============================================================
@app.post("/api/queue/join", tags=["Queue"])
def join_queue(data: QueueJoinRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM queue WHERE book_id = %s AND user_id = %s", (data.book_id, user_id))
    if cur.fetchone():
        cur.close(); conn.close()
        raise HTTPException(400, "Siz allaqachon navbatdasiz!")
    cur.execute("SELECT COUNT(*) as cnt FROM queue WHERE book_id = %s", (data.book_id,))
    position = cur.fetchone()["cnt"] + 1
    cur.execute(
        "INSERT INTO queue (book_id, user_id, position) VALUES (%s, %s, %s) RETURNING id, position",
        (data.book_id, user_id, position)
    )
    result = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Navbatga yozildingiz!", "position": result["position"]}

@app.get("/api/queue/my", tags=["Queue"])
def get_my_queue(current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        """SELECT q.id, q.book_id, q.position, q.created_at, b.title, b.author, b.location
           FROM queue q JOIN books b ON q.book_id = b.id
           WHERE q.user_id = %s ORDER BY q.created_at ASC""",
        (user_id,)
    )
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result

@app.delete("/api/queue/{book_id}", tags=["Queue"])
def leave_queue(book_id: int, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("DELETE FROM queue WHERE book_id = %s AND user_id = %s", (book_id, user_id))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Navbatdan chiqdingiz."}

# ============================================================
# ADMIN
# ============================================================
@app.get("/api/admin/users", tags=["Admin"])
def get_all_users(admin: dict = Depends(require_admin)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id, username, full_name, email, role, student_id, created_at, nfc_uid FROM users ORDER BY created_at DESC")
    users = cur.fetchall()
    cur.close()
    conn.close()
    return users

@app.get("/api/admin/stats", tags=["Admin"])
def get_admin_stats(admin: dict = Depends(require_admin)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT COUNT(*) as total FROM books")
    total_books = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) as available FROM books WHERE available = TRUE")
    available_books = cur.fetchone()["available"]
    cur.execute("SELECT COUNT(*) as active FROM reservations WHERE status = 'active'")
    active_reservations = cur.fetchone()["active"]
    cur.execute("SELECT COUNT(*) as total FROM users")
    total_users = cur.fetchone()["total"]
    cur.close()
    conn.close()
    return {
        "total_books": total_books,
        "available_books": available_books,
        "active_reservations": active_reservations,
        "total_users": total_users
    }


# ============================================================
# FR-11: PROFIL BOSHQARUVI
# ============================================================
class ProfileUpdateRequest(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    student_id: Optional[str] = None

class PasswordÇangeRequest(BaseModel):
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
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', data.email):
            cur.close(); conn.close()
            raise HTTPException(400, "Email formati notoʼgʼri")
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
def change_password(data: PasswordÇangeRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    if len(data.new_password) < 6:
        raise HTTPException(400, "Yangi parol kamida 6 belgi boʼlishi kerak")
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT password FROM users WHERE id = %s", (user_id,))
    row = cur.fetchone()
    if not row:
        cur.close(); conn.close()
        raise HTTPException(404, "Foydalanuvchi topilmadi")
    if not verify_password(data.old_password, row["password"]):
        cur.close(); conn.close()
        raise HTTPException(401, "Eski parol notoʼgʼri")
    new_hash = hash_password(data.new_password)
    cur.execute("UPDATE users SET password = %s WHERE id = %s", (new_hash, user_id))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Parol muvaffaqiyatli oʼzgartirildi"}

@app.put("/api/profile/nfc", tags=["Profile"])
def bind_nfc(data: NFCBindRequest, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    uid = data.nfc_uid.strip()
    if not uid:
        raise HTTPException(400, "NFC UID boʼsh boʼlishi mumkin emas")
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
    """Kitobni qaytarish + avtomatik kredit + navbat xabari"""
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
        raise HTTPException(403, "Sizda ruxsat yoʼq")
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



# ============================================================
# TELEGRAM BOT
# ============================================================
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")

def send_telegram_message(chat_id: str, text: str, reply_markup: dict = None) -> bool:
    """Telegram bot orqali xabar yuborish (urllib - dependency yo'q)"""
    if not TELEGRAM_BOT_TOKEN:
        logger.warning("TELEGRAM_BOT_TOKEN o'rnatilmagan")
        return False
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        body = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
        if reply_markup:
            body["reply_markup"] = reply_markup
        payload = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        logger.error(f"Telegram xatosi: {e}")
        return False

@app.put("/api/profile/telegram", tags=["Profile"])
def bind_telegram(data: dict, current_user: dict = Depends(get_current_user)):
    """Telegram chat_id bog'lash"""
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
def test_telegram(current_user: dict = Depends(get_current_user)):
    """Telegram ulanishini test qilish"""
    user_id = int(current_user["sub"])
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT telegram_chat_id FROM users WHERE id = %s", (user_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row or not row["telegram_chat_id"]:
        raise HTTPException(400, "Avval Telegram chat_id ni bog'lang")
    success = send_telegram_message(
        row["telegram_chat_id"],
        "✅ <b>KitobBor</b> tizimiga muvaffaqiyatli ulandingiz!"
    )
    if success:
        return {"message": "Test xabar yuborildi!"}
    else:
        raise HTTPException(500, "Telegram xatosi. Bot token'ni tekshiring.")



# ============================================================
# TELEGRAM BOT MENU (Mini App)
# ============================================================
@app.post("/api/bot/webhook", tags=["Bot"])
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
            send_telegram_message(chat_id,
                "📚 <b>KitobBor'ga xush kelibsiz!</b>\n\n"
                "Bizda sizni nima kutmoqda:\n"
                "🔍 Kitob qidiruvi — ISBN, nom, muallif bo'yicha\n"
                "📚 11 ta janr bo'yicha katalog\n"
                "📖 2 soatlik onlayn bron\n"
                "📋 Band kitoblarga navbat tizimi\n"
                "💎 Kredit tizimi — har bir kitob uchun\n"
                "📱 NFC karta — kitobni 3 soniyada olish\n\n"
                "Quyidagi menyuni tanlang 👇")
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
            "🔍 <b>Kitob qidiruv</b>\n\nNom, muallif yoki ISBN yozing.\n"
            "Masalan:\n<code>/qidiruv python</code>\n<code>/qidiruv Qodiriy</code>")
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
        send_telegram_message(chat_id, f"😕 \"{query}\" bo'yicha kitob topilmadi.")
        return
    msg = f"🔍 \"{query}\" — {len(books)} ta topildi:\n\n"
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
        msg += f"📗 <b>{b['title']}</b>\n"
        msg += f"✍️ {b['author']}\n"
        msg += f"📍 {b.get('location') or b.get('shelf', '—')}\n"
        msg += f"{status}"
        if not avail:
            msg += f" · 👥 Navbatda: {qcnt} ta"
        msg += f"\n📖 Preview: https://kitobbor-tiu.vercel.app/?pdf={b['id']}\n\n"
    send_telegram_message(chat_id, msg[:4000])


def _bot_catalog(chat_id, query):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    if not query:
        cur.execute("SELECT category, COUNT(*) as cnt FROM books GROUP BY category ORDER BY category")
        cats = cur.fetchall()
        cur.close()
        conn.close()
        msg = "📚 <b>Katalog — janrlar</b>:\n\n"
        for k in cats:
            msg += f"• {k['category']} ({k['cnt']} ta)\n"
        msg += "\nTanlash uchun yozing:\n<code>/katalog Tarix</code>"
        send_telegram_message(chat_id, msg)
        return
    cur.execute("SELECT * FROM books WHERE category ILIKE %s LIMIT 8", (f"%{query}%",))
    books = cur.fetchall()
    cur.close()
    conn.close()
    if not books:
        send_telegram_message(chat_id, f"😕 \"{query}\" janrida kitob topilmadi.")
        return
    msg = f"📚 <b>{query}</b> — {len(books)} ta kitob:\n\n"
    for b in books:
        msg += f"📗 {b['title']} — {b['author']}\n"
        msg += f"{'✅ Mavjud' if b.get('available', True) else '❌ Band'} · 📍 {b.get('shelf', '—')}\n\n"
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
    msg = "📖 <b>Faol bronlar</b>:\n\n" if active else "📋 <b>Bron tarixi</b>:\n\n"
    for l in loans:
        due = l["due_date"].strftime("%d.%m.%Y") if l.get("due_date") else "—"
        ret = l["returned_at"].strftime("%d.%m.%Y") if l.get("returned_at") else "—"
        msg += f"📗 {l['title']}\n"
        msg += f"📅 Olingan: {l['checkout_date'].strftime('%d.%m.%Y') if l.get('checkout_date') else '—'} · ⏰ Muddat: {due}"
        if not active:
            msg += f" · ✅ Qaytardi: {ret}"
        msg += "\n\n"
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
        msg = "👤 <b>Profil</b>\n\n"
        msg += f"📛 Ism: {user['full_name']}\n"
        msg += f"🔑 Login: @{user['username']}\n"
        msg += f"🆔 UID: {user.get('nfc_uid') or 'N/A'}\n\n"
        msg += f"💎 Kredit: <b>{user.get('credits', 100)}</b>\n"
        msg += f"🪙 Coin: <b>{user.get('coins', 0)}</b>\n"
        msg += f"⚠️ Ogohlantirish: {user.get('warnings', 0)}/3"
        send_telegram_message(chat_id, msg)
    elif data == "contact":
        send_telegram_message(chat_id,
            "📞 <b>Kontakt</b>\n\n"
            "📱 Tel: +998 90 671 50 06\n"
            "✈️ Telegram: @xoja1506\n\n"
            "Savollaringiz bo'lsa — yuqoridagi raqamlarga murojaat qiling.")

    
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
            "📚 <b>KitobBor</b> ga xush kelibsiz!\\n\\nQuyidagi menyudan foydalaning:",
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
            msg = f"👤 <b>Profil</b>\\n\\n"
            msg += f"Ism: {user['full_name']}\\n"
            msg += f"Login: @{user['username']}\\n"
            msg += f"UID: {user['nfc_uid'] or 'N/A'}\\n\\n"
            msg += f"💎 Kredit: <b>{user['credits']}</b>\\n"
            msg += f"🪙 Coin: <b>{user['coins']}</b>\\n"
            msg += f"⚠️ Ogohlantirish: {user['warnings']}/3"
            send_telegram_message(str(chat_id), msg)
        else:
            send_telegram_message(str(chat_id), "❌ Profil topilmadi. Avval saytda Telegram'ni ulang.")
        return {"ok": True}
    
    # /kontakt
    elif text == "/kontakt":
        msg = "📞 <b>Kontakt</b>\\n\\n"
        msg += "Tel: +998 90 671 50 6\\n"
        msg += "Telegram: @xoja1506\\n\\n"
        msg += "Savollaringiz bo'lsa, yuqoridagi raqamlarga murojaat qiling."
        send_telegram_message(str(chat_id), msg)
        return {"ok": True}
    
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
            "📚 <b>KitobBor</b> ga xush kelibsiz!\n\nQuyidagi menyudan foydalaning:",
            reply_markup=keyboard
        )
        return {"ok": True}
    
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
            msg = f"👤 <b>Profil</b>\n\n"
            msg += f"Ism: {user['full_name']}\n"
            msg += f"Login: @{user['username']}\n"
            msg += f"UID: {user['nfc_uid'] or 'N/A'}\n\n"
            msg += f"💎 Kredit: <b>{user['credits']}</b>\n"
            msg += f"🪙 Coin: <b>{user['coins']}</b>\n"
            msg += f"⚠️ Ogohlantirish: {user['warnings']}/3"
            send_telegram_message(str(chat_id), msg)
        else:
            send_telegram_message(str(chat_id), "❌ Profil topilmadi. Avval saytda Telegram'ni ulang.")
        return {"ok": True}
    
    # Kontakt
    if data == "contact":
        msg = "📞 <b>Kontakt</b>\n\n"
        msg += "Tel: +998 90 671 50 6\n"
        msg += "Telegram: @xoja1506\n\n"
        msg += "Savollaringiz bo'lsa, yuqoridagi raqamlarga murojaat qiling."
        send_telegram_message(str(chat_id), msg)
        return {"ok": True}
    
    # Qidiruv (placeholder)
    if data == "search":
        send_telegram_message(str(chat_id), "🔍 Qidiruv: Kitob nomini yozing (tez orada qo'shiladi)")
        return {"ok": True}
    
    # Katalog (placeholder)
    if data == "catalog":
        send_telegram_message(str(chat_id), "📚 Katalog: Janr tanlang (tez orada qo'shiladi)")
        return {"ok": True}
    
    # Faol bronlar (placeholder)
    if data == "active_loans":
        send_telegram_message(str(chat_id), "📖 Faol bronlar: (tez orada qo'shiladi)")
        return {"ok": True}
    
    # Bron tarixi (placeholder)
    if data == "loan_history":
        send_telegram_message(str(chat_id), "📋 Bron tarixi: (tez orada qo'shiladi)")
        return {"ok": True}
    
    return {"ok": True}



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


app.include_router(dictionaries.router)
