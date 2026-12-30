from fastapi import APIRouter, HTTPException, Header, Query
from pydantic import BaseModel
from typing import Optional, List
import psycopg2, psycopg2.extras, os

router = APIRouter(prefix="/api/dictionaries", tags=["dictionaries"])
DB = os.environ["DATABASE_URL"]

def q(sql, params=None, one=False, write=False):
    conn = psycopg2.connect(DB); cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute(sql, params or ())
    if write: conn.commit(); out = cur.fetchall()
    else: out = cur.fetchone() if one else cur.fetchall()
    conn.close(); return out

def require_admin(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Avtorizatsiya talab qilinadi")
    # TODO: mavjud get_current_user/role tekshiruvga ulash

# ---------- SCHEMAS ----------
class UdkIn(BaseModel):
    code: str; name_uz_cyrl: str; name_uz_latn: str
    parent_code: Optional[str] = None; table_type: str = "SPECIAL"
class DictIn(BaseModel):
    code: Optional[str] = None; name: str
    udk_code: Optional[str] = None; min_age: Optional[int] = None; max_age: Optional[int] = None
    faculty_id: Optional[int] = None

# ---------- COUNTS (badge lar) ----------
@router.get("/counts")
def counts(_: str = Header(None)):
    r = {}
    for k, t in [("udk","udk_codes"),("faculties","faculties"),("directions","directions"),
                 ("languages","languages"),("nationalities","nationalities"),("age_groups","age_groups")]:
        r[k] = q(f"SELECT COUNT(*) c FROM {t}", one=True)["c"]
    return r

# ---------- UDK ----------
@router.get("/udk")
def list_udk(search: str = "", parent: Optional[str] = None, limit: int = Query(500, le=2000), _: str = Header(None)):
    if parent is not None:
        return q("SELECT * FROM udk_codes WHERE parent_code=%s ORDER BY code", (parent,))
    if search:
        like = f"%{search}%"
        return q("""SELECT * FROM udk_codes WHERE code ILIKE %s OR name_uz_cyrl ILIKE %s OR name_uz_latn ILIKE %s
                    ORDER BY code LIMIT %s""", (like, like, like, limit))
    return q("SELECT * FROM udk_codes WHERE table_type='MAIN' OR parent_code IS NULL ORDER BY code LIMIT %s", (limit,))

@router.post("/udk")
def add_udk(b: UdkIn, _: str = Header(None)):
    if b.code == "4": raise HTTPException(400, "4-sinf REZERVDA — qo'shib bo'lmaydi!")
    try:
        return q("""INSERT INTO udk_codes (code,parent_code,table_type,name_uz_cyrl,name_uz_latn)
                    VALUES (%s,%s,%s,%s,%s) RETURNING *""", (b.code,b.parent_code,b.table_type,b.name_uz_cyrl,b.name_uz_latn), write=True, one=True)
    except psycopg2.errors.UniqueViolation:
        raise HTTPException(409, f"'{b.code}' allaqachon mavjud")

@router.put("/udk/{row_id}")
def upd_udk(row_id: int, b: UdkIn, _: str = Header(None)):
    return q("""UPDATE udk_codes SET name_uz_cyrl=%s,name_uz_latn=%s,parent_code=%s,updated_at=now()
                WHERE id=%s RETURNING *""", (b.name_uz_cyrl,b.name_uz_latn,b.parent_code,row_id), write=True, one=True)

@router.delete("/udk/{row_id}")
def del_udk(row_id: int, _: str = Header(None)):
    row = q("SELECT * FROM udk_codes WHERE id=%s", (row_id,), one=True)
    if not row: raise HTTPException(404, "Topilmadi")
    if row["is_reserved"]: raise HTTPException(400, "REZERV dagi sinf o'chirilmaydi!")
    used = q("SELECT COUNT(*) c FROM books WHERE udk_code=%s", (row["code"],), one=True)["c"]
    if used: raise HTTPException(409, f"Bu UDK ga {used} ta kitob biriktirilgan — o'chirish taqiqlangan")
    q("DELETE FROM udk_codes WHERE id=%s", (row_id,), write=True)
    return {"ok": True}

# ---------- GENERIC CRUD (qolgan 5 tab) ----------
TABLES = {"faculties":("faculties",["code","name"]), "directions":("directions",["code","name","faculty_id"]),
          "languages":("languages",["udk_code","name"]), "nationalities":("nationalities",["udk_code","name"]),
          "age_groups":("age_groups",["udk_code","name","min_age","max_age"])}

@router.get("/{tab}")
def list_tab(tab: str, search: str = "", _: str = Header(None)):
    if tab not in TABLES: raise HTTPException(404)
    t = TABLES[tab][0]
    if search:
        like = f"%{search}%"
        return q(f"SELECT * FROM {t} WHERE name ILIKE %s OR COALESCE(code,'') ILIKE %s ORDER BY id", (like, like))
    return q(f"SELECT * FROM {t} ORDER BY id")

@router.post("/{tab}")
def add_tab(tab: str, b: DictIn, _: str = Header(None)):
    if tab not in TABLES: raise HTTPException(404)
    t, cols = TABLES[tab]
    vals = {c: getattr(b, c) for c in cols}
    cols_s = ", ".join(vals); ph = ", ".join(["%s"]*len(vals))
    return q(f"INSERT INTO {t} ({cols_s}) VALUES ({ph}) RETURNING *", tuple(vals.values()), write=True, one=True)

@router.put("/{tab}/{row_id}")
def upd_tab(tab: str, row_id: int, b: DictIn, _: str = Header(None)):
    if tab not in TABLES: raise HTTPException(404)
    t, cols = TABLES[tab]
    sets = ", ".join(f"{c}=%s" for c in cols)
    vals = tuple(getattr(b, c) for c in cols)
    return q(f"UPDATE {t} SET {sets} WHERE id=%s RETURNING *", vals + (row_id,), write=True, one=True)

@router.delete("/{tab}/{row_id}")
def del_tab(tab: str, row_id: int, _: str = Header(None)):
    if tab not in TABLES: raise HTTPException(404)
    q(f"DELETE FROM {TABLES[tab][0]} WHERE id=%s", (row_id,), write=True)
    return {"ok": True}
