"""
KitobBor Backend API — Deploy versiya (Render + Supabase)
SRS talablariga to'liq mos: FR-01 to FR-12, NFR-01 to NFR-06
"""

from fastapi import FastAPI, HTTPException, Depends, Header, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr
from datetime import datetime, timedelta, timezone
from contextlib import asynccontextmanager
import asyncio
import os
import re
import hashlib
import logging
from typing import Optional, List

from backend.database import get_db_connection
from backend.security import (
    verify_password,
    create_access_token,
    get_current_user,
    require_admin
)
from psycopg2.extras import RealDictCursor

# ============================================================
# LOGGING
# ============================================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kitobbor")

# ============================================================
# 1. LIFESPAN (Background tasks)
# ============================================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Background TTL cleanup har 5 daqiqada"""
    async def cleanup_expired_reservations():
        while True:
            try:
                conn = get_db_connection()
                cur = conn.cursor()
                cur.execute("""
                    UPDATE reservations 
                    SET status = 'expired' 
                    WHERE status = 'active' AND expires_at < NOW()
                """)
                expired_count = cur.rowcount
                conn.commit()
                cur.close()
                conn.close()
                if expired_count > 0:
                    logger.info(f"🧹 {expired_count} ta muddati o'tgan bron bekor qilindi")
            except Exception as e:
                logger.error(f"❌ TTL cleanup xatosi: {e}")
            await asyncio.sleep(300)  # Har 5 daqiqa

    task = asyncio.create_task(cleanup_expired_reservations())
    yield
    task.cancel()

# ============================================================
# 2. FASTAPP YARATISH
# ============================================================
app = FastAPI(
    title="KitobBor API",
    version="2.0",
    description="Aqlli Universitet Kutubxonasi — NFC + Barcode + Smart Queue",
    lifespan=lifespan
)

# NFR-04: CORS faqat Vercel frontend uchun
ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS",
    "https://kitobbor.vercel.app,http://localhost:5500,http://127.0.0.1:5500"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# PDF fayllar uchun static folder
PDF_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend", "pdfs")
if os.path.exists(PDF_DIR):
    app.mount("/pdfs", StaticFiles(directory=PDF_DIR), name="pdfs")

# ============================================================
# 3. PYDANTIC MODELLAR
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

class BookCreateRequest(BaseModel):
    title: str
    author: str
    category: str = "Umumiy"
    location: str = "Zal: 1 | Javon: A | Tokcha: 1"
    barcode: Optional[str] = None
    pdf_url: Optional[str] = None

class ReserveRequest(BaseModel):
    book_id: int

class NFCLoginRequest(BaseModel):
    uid: str
    nfc_uid: str = ""

class QueueJoinRequest(BaseModel):
    book_id: int

class RoleUpdateRequest(BaseModel):
    role: str

class CheckoutRequest(BaseModel):
    barcode: str
    student_id: int
    mode: str = "student"

# ============================================================
# 4. AUTH (LOGIN + JWT)
# ============================================================
@app.post("/api/login", tags=["Auth"])
def login(data: LoginRequest):
    """FR-01: Login (JWT)"""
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
        raise HTTPException(status_code=401, detail="Login yoki parol noto'g'ri")

    token = create_access_token({
        "sub": str(user["id"]),
        "username": user["username"],
        "role": user["role"],
        "full_name": user["full_name"],
        "nfc_uid": user.get("nfc_uid", "")
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"],
            "full_name": user["full_name"],
            "nfc_uid": user.get("nfc_uid", "")
        }
    }

# ============================================================
# 5. RO'YXATDAN O'TISH
# ============================================================
@app.post("/api/register", tags=["Auth"])
def register(data: RegisterRequest):
    """Yangi foydalanuvchi"""
    # Validatsiya
    if len(data.password) < 6:
        raise HTTPException(status_code=400, detail="Parol kamida 6 belgi bo'lishi kerak")
    
    if not re.match(r'^[a-zA-Z0-9_]+$', data.username):
        raise HTTPException(status_code=400, detail="Username faqat harf, raqam va _ belgisidan iborat bo'lishi kerak")
    
    if len(data.username) < 3 or len(data.username) > 20:
        raise HTTPException(status_code=400, detail="Username 3-20 belgi orasida bo'lishi kerak")
    
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', data.email):
        raise HTTPException(status_code=400, detail="Email formati noto'g'ri")
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("SELECT id FROM users WHERE username = %s", (data.username.lower(),))
    if cur.fetchone():
        cur.close()
        conn.close()
        raise HTTPException(status_code=409, detail="Bu username allaqachon band")
    
    cur.execute("SELECT id FROM users WHERE email = %s", (data.email.lower(),))
    if cur.fetchone():
        cur.close()
        conn.close()
        raise HTTPException(status_code=409, detail="Bu email allaqachon ro'yxatdan o'tgan")
    
    # NFR-04: Faqat bcrypt ishlatish (SHA256 o'chirildi)
    try:
        from passlib.context import CryptContext
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        hashed_password = pwd_context.hash(data.password)
    except ImportError:
        raise HTTPException(status_code=500, detail="bcrypt kutubxonasi o'rnatilmagan")
    
    cur.execute(
        """
        INSERT INTO users (username, password, email, full_name, role, student_id)
        VALUES (%s, %s, %s, %s, 'user', %s)
        RETURNING id, username, full_name, role
        """,
        (data.username.lower(), hashed_password, data.email.lower(), data.full_name, data.student_id)
    )
    new_user = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    
    return {
        "message": "Muvaffaqiyatli ro'yxatdan o'tdingiz!",
        "user": {
            "id": new_user["id"],
            "username": new_user["username"],
            "full_name": new_user["full_name"],
            "role": new_user["role"]
        }
    }

# ============================================================
# 6. NFC ORQALI LOGIN
# ============================================================
@app.post("/api/nfc/login", tags=["Auth"])
def nfc_login(data: NFCLoginRequest):
    """NFC karta UID orqali avtomatik login"""
    uid = (data.uid or data.nfc_uid).strip().upper()
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT id, username, role, full_name, nfc_uid FROM users WHERE nfc_uid = %s",
        (uid,)
    )
    user = cur.fetchone()
    cur.close()
    conn.close()
    
    if not user:
        return {"status": "error", "message": "Bunday NFC karta ro'yxatdan o'tmagan"}
    
    token = create_access_token({
        "sub": str(user["id"]),
        "username": user["username"],
        "role": user["role"],
        "full_name": user["full_name"],
        "nfc_uid": uid
    })
    
    return {
        "status": "success",
        "token": token,
        "name": user["full_name"],
        "message": f"Xush kelibsiz, {user['full_name'].split()[0]}!"
    }

# ============================================================
# 7. TOKEN ORQALI FOYDALANUVCHI
# ============================================================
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
# 8. KITOBLAR (KATALOG)
# ============================================================
@app.get("/api/books", tags=["Books"])
def get_books():
    """FR-03: Kitoblar ro'yxati (TTL cleanup bilan)"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        SELECT b.*, r.expires_at, r.user_id AS reserved_by
        FROM books b
        LEFT JOIN reservations r ON b.id = r.book_id AND r.status = 'active'
        ORDER BY b.id DESC
    """)
    books = cur.fetchall()
    cur.close()
    conn.close()
    return books

@app.get("/api/books/search", tags=["Books"])
def search_books(q: str = ""):
    """FR-02: Fuzzy search (pg_trgm bilan)"""
    if not q.strip():
        return []
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    # pg_trgm similarity search
    cur.execute("""
        SELECT b.*, 
               GREATEST(
                   similarity(b.title, %s),
                   similarity(b.author, %s),
                   similarity(b.category, %s)
               ) as score
        FROM books b
        WHERE b.title % %s OR b.author % %s OR b.category % %s
        ORDER BY score DESC
        LIMIT 20
    """, (q, q, q, q, q, q))
    
    books = cur.fetchall()
    cur.close()
    conn.close()
    return books

@app.post("/api/books", tags=["Books"])
def add_book(data: BookCreateRequest, admin: dict = Depends(require_admin)):
    """FR-10: Yangi kitob qo'shish"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        """
        INSERT INTO books (title, author, category, location, available, barcode, pdf_url)
        VALUES (%s, %s, %s, %s, TRUE, %s, %s)
        RETURNING *
        """,
        (data.title, data.author, data.category, data.location, data.barcode, data.pdf_url)
    )
    new_book = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return new_book

@app.patch("/api/books/{book_id}/toggle", tags=["Books"])
def toggle_book_status(book_id: int, admin: dict = Depends(require_admin)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT available FROM books WHERE id = %s", (book_id,))
    book = cur.fetchone()
    if not book:
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Kitob topilmadi")

    new_status = not book["available"]
    cur.execute("UPDATE books SET available = %s WHERE id = %s RETURNING *", (new_status, book_id))
    updated = cur.fetchone()

    if new_status:
        cur.execute("UPDATE reservations SET status = 'cancelled' WHERE book_id = %s AND status = 'active'", (book_id,))

    conn.commit()
    cur.close()
    conn.close()
    return updated

@app.get("/api/books/barcode/{code}", tags=["Books"])
def get_book_by_barcode(code: str):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM books WHERE barcode = %s", (code.strip(),))
    book = cur.fetchone()
    cur.close()
    conn.close()
    
    if not book:
        raise HTTPException(status_code=404, detail=f"Shtrix-kod ({code}) bazada topilmadi")
    
    return {"status": "ok", "book": book}

# ============================================================
# 9. BRON QILISH (RACE CONDITION BILAN)
# ============================================================
@app.post("/api/reserve", tags=["Reservations"])
def reserve_book(data: ReserveRequest, current_user: dict = Depends(get_current_user)):
    """FR-04, AC-04.2, AC-04.3: Bron qilish (Race condition himoyasi bilan)"""
    user_id = int(current_user["sub"])
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    # AC-04.3: Bron limiti
    cur.execute("SELECT id FROM reservations WHERE user_id = %s AND status = 'active'", (user_id,))
    if cur.fetchone():
        cur.close()
        conn.close()
        raise HTTPException(status_code=400, detail="Sizda allaqachon faol bron mavjud. Bir vaqtda faqat 1 ta kitobni bron qilish mumkin.")
    
    # Kitob mavjudligi
    cur.execute("SELECT id, available FROM books WHERE id = %s", (data.book_id,))
    book = cur.fetchone()
    if not book:
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    
    if not book["available"]:
        cur.close()
        conn.close()
        raise HTTPException(status_code=400, detail="Kitob band. Navbatga yozilishingiz mumkin.")
    
    # NFR-03: Race condition himoyasi (FOR UPDATE lock)
    cur.execute("SELECT id, available FROM books WHERE id = %s FOR UPDATE", (data.book_id,))
    book = cur.fetchone()
    if not book["available"]:
        conn.rollback()
        cur.close()
        conn.close()
        raise HTTPException(status_code=400, detail="Kechirasiz, nusxa hozirgina boshqa kitobxon tomonidan band qilindi.")
    
    # Bron yaratish
    expires = datetime.now(timezone.utc) + timedelta(hours=2)
    cur.execute(
        """
        INSERT INTO reservations (user_id, book_id, expires_at, status)
        VALUES (%s, %s, %s, 'active')
        RETURNING id, user_id, book_id, expires_at
        """,
        (user_id, data.book_id, expires)
    )
    res = cur.fetchone()
    
    cur.execute("UPDATE books SET available = FALSE WHERE id = %s", (data.book_id,))
    
    conn.commit()
    cur.close()
    conn.close()
    
    return {"message": "Kitob 2 soatga bron qilindi", "reservation": res}

@app.delete("/api/reserve/{book_id}", tags=["Reservations"])
def cancel_reservation(book_id: int, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        UPDATE reservations SET status = 'cancelled' 
        WHERE book_id = %s AND user_id = %s AND status = 'active'
        RETURNING id
    """, (book_id, user_id))
    
    if not cur.fetchone():
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Faol bron topilmadi")
    
    cur.execute("UPDATE books SET available = TRUE WHERE id = %s", (book_id,))
    
    conn.commit()
    cur.close()
    conn.close()
    
    return {"message": "Bron bekor qilindi"}

# ============================================================
# 10. NFC CONFIRM
# ============================================================
@app.post("/api/nfc/confirm", tags=["NFC"])
def confirm_nfc_pickup(data: ReserveRequest, current_user: dict = Depends(get_current_user)):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "UPDATE reservations SET status = 'completed' WHERE book_id = %s AND status = 'active'",
        (data.book_id,)
    )
    cur.execute("UPDATE books SET available = FALSE WHERE id = %s", (data.book_id,))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "NFC orqali kitob topshirildi"}
<<<<<<< HEAD

# ============================================================
# 11. BARCODE CHECKOUT
# ============================================================
@app.post("/api/loans/checkout", tags=["Loans"])
def checkout_book(data: CheckoutRequest, current_user: dict = Depends(get_current_user)):
    """FR-07: Barcode orqali kitob berish"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("SELECT id, title, available FROM books WHERE barcode = %s", (data.barcode.strip(),))
    book = cur.fetchone()

    if not book:
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail=f"Barcode ({data.barcode}) bazada topilmadi")

    if not book["available"]:
        cur.close()
        conn.close()
        raise HTTPException(status_code=400, detail="Kitob band")

    cur.execute(
        "INSERT INTO loans (book_id, student_id, checkout_date) VALUES (%s, %s, NOW()) RETURNING id",
        (book["id"], data.student_id)
    )
    loan = cur.fetchone()

    cur.execute("UPDATE books SET available = FALSE WHERE id = %s", (book["id"],))

    conn.commit()
    cur.close()
    conn.close()

    return {"message": f"Kitob muvaffaqiyatli olindi!", "loan_id": loan["id"]}

# ============================================================
# 12. QUEUE (NAVBAAT)
# ============================================================
@app.post("/api/queue/join", tags=["Queue"])
def join_queue(data: QueueJoinRequest, current_user: dict = Depends(get_current_user)):
    """FR-06: Smart Queue"""
    user_id = int(current_user["sub"])

    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("SELECT id FROM reservations WHERE user_id = %s AND book_id = %s AND status = 'active'", (user_id, data.book_id))
    if cur.fetchone():
        cur.close()
        conn.close()
        raise HTTPException(status_code=400, detail="Sizda allaqachon shu kitob uchun bron mavjud!")

    cur.execute("SELECT id FROM queue WHERE book_id = %s AND user_id = %s", (data.book_id, user_id))
    if cur.fetchone():
        cur.close()
        conn.close()
        raise HTTPException(status_code=400, detail="Siz allaqachon navbatda turibsiz!")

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
    
    return {"message": "Navbatga muvaffaqiyatli yozildingiz!", "position": result["position"]}

@app.get("/api/queue/my", tags=["Queue"])
def get_my_queue(current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        SELECT q.id, q.book_id, q.position, q.created_at, b.title, b.author, b.location
        FROM queue q 
        JOIN books b ON q.book_id = b.id 
        WHERE q.user_id = %s 
        ORDER BY q.created_at ASC
    """, (user_id,))
    
    queue_list = cur.fetchall()
    cur.close()
    conn.close()
    return queue_list

@app.delete("/api/queue/{book_id}", tags=["Queue"])
def leave_queue(book_id: int, current_user: dict = Depends(get_current_user)):
    user_id = int(current_user["sub"])
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("DELETE FROM queue WHERE book_id = %s AND user_id = %s", (book_id, user_id))
    conn.commit()
    
    cur.execute("""
        UPDATE queue SET position = subquery.new_pos 
        FROM (SELECT id, ROW_NUMBER() OVER (ORDER BY created_at) as new_pos FROM queue WHERE book_id = %s) as subquery 
        WHERE queue.id = subquery.id
    """, (book_id,))
    conn.commit()
    
    cur.close()
    conn.close()
    return {"message": "Navbatdan chiqdingiz."}

# ============================================================
# 13. SUPER ADMIN
# ============================================================
@app.get("/api/admin/users", tags=["Admin"])
def get_all_users(admin: dict = Depends(require_admin)):
    if admin.get("role") not in ["admin", "super_admin"]:
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT id, username, full_name, email, role, student_id, created_at, nfc_uid
        FROM users ORDER BY created_at DESC
    """)
    users = cur.fetchall()
    cur.close()
    conn.close()
    return users

@app.patch("/api/admin/users/{user_id}/role", tags=["Admin"])
def update_user_role(user_id: int, data: RoleUpdateRequest, admin: dict = Depends(require_admin)):
    if admin.get("role") != "super_admin":
        raise HTTPException(status_code=403, detail="Faqat Super Admin ruxsatga ega")
    
    if data.role not in ["user", "admin", "super_admin"]:
        raise HTTPException(status_code=400, detail="Noto'g'ri rol")
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "UPDATE users SET role = %s WHERE id = %s RETURNING id, username, role",
        (data.role, user_id)
    )
    updated = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    
    if not updated:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    
    return {"message": f"Rol o'zgartirildi: {updated['username']} -> {data.role}"}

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
    
    cur.execute("SELECT COUNT(*) as today FROM reservations WHERE DATE(created_at) = CURRENT_DATE")
    today_reservations = cur.fetchone()["today"]
    
    cur.close()
    conn.close()
    
    return {
        "total_books": total_books,
        "available_books": available_books,
        "active_reservations": active_reservations,
        "total_users": total_users,
        "today_reservations": today_reservations
    }

@app.get("/api/admin/audit-log", tags=["Admin"])
def get_audit_log(limit: int = 100, admin: dict = Depends(require_admin)):
    if admin.get("role") != "super_admin":
        raise HTTPException(status_code=403, detail="Faqat Super Admin ruxsatga ega")
    
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    # audit_log jadvali bo'lmasa, bo'sh ro'yxat qaytarish
    try:
        cur.execute("SELECT * FROM audit_log ORDER BY created_at DESC LIMIT %s", (limit,))
        logs = cur.fetchall()
    except Exception:
        logs = []
    
    cur.close()
    conn.close()
    return logs

# ============================================================
# 14. HEALTH CHECK
# ============================================================
@app.get("/", tags=["Health"])
def root():
    return {"message": "KitobBor Backend ishlab turibdi!", "status": "ok"}

@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}
=======
# FastAPI backend misoli
@app.post("/api/nfc/confirm")
async def confirm_nfc(payload: dict):
    uid = payload.get("uid")
    
    # 1. Bazadan UID orqali talabani topish
    student = database.get_student_by_nfc(uid)
    
    if not student:
        return {"status": "error", "message": "Bunday karta topilmadi"}
    
    # 2. Talaba uchun vaqtinchalik login token yaratish (masalan, JWT yoki oddiy string)
    # Bu token frontendga "men bu odamman" deb isbotlash uchun kerak
    temp_token = generate_temp_token(student.id) 
    
    # 3. Python skripti tushunadigan formatda qaytarish
    return {
        "status": "success",
        "token": temp_token,          # <<< BRAUZERNI OCHISH UCHUN SHU KERAK
        "name": student.full_name,    # <<< PYTHON TERMINALDA CHIQISHI UCHUN
        "message": f"Xush kelibsiz, {student.full_name.split()[0]}!" # <<< OLED DA CHIQISHI UCHUN
    }
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
