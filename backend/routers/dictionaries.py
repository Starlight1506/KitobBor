from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import os

try:
    from supabase import create_client, Client
    SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
    SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")
    print(f"[DICT] Supabase URL: {SUPABASE_URL[:30]}...")
    print(f"[DICT] Supabase Key: {SUPABASE_KEY[:20]}...")
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    USE_SUPABASE = True
    print("[DICT] ✅ Supabase client yaratildi")
except Exception as e:
    print(f"[DICT] ❌ Supabase error: {e}")
    USE_SUPABASE = False

router = APIRouter(prefix="/api/dictionaries", tags=["dictionaries"])

class UdkIn(BaseModel):
    code: str
    name_uz_cyrl: str
    name_uz_latn: str
    parent_code: Optional[str] = None
    table_type: str = "MAIN"
    description: Optional[str] = None

class DictIn(BaseModel):
    name: str
    code: Optional[str] = None
    udk_code: Optional[str] = None
    min_age: Optional[int] = None
    max_age: Optional[int] = None
    faculty_id: Optional[int] = None

@router.get("/counts")
def get_counts():
    if not USE_SUPABASE:
        print("[DICT] ⚠️ USE_SUPABASE=False, fallback qaytaryapman")
        return {"udk": 0, "faculties": 0, "directions": 0, "languages": 0, "nationalities": 0, "age_groups": 0}
    
    tables = {
        "udk": "udk_codes",
        "faculties": "faculties",
        "directions": "directions",
        "languages": "languages",
        "nationalities": "nationalities",
        "age_groups": "age_groups"
    }
    result = {}
    for key, table in tables.items():
        try:
            # To'g'ri sintaksis: select("*") va count="exact"
            resp = supabase.table(table).select("*", count="exact").execute()
            count = resp.count if hasattr(resp, 'count') else len(resp.data)
            result[key] = count
            print(f"[DICT] ✅ {table}: {count}")
        except Exception as e:
            print(f"[DICT] ❌ {table} xato: {e}")
            result[key] = 0
    return result

@router.get("/udk")
def list_udk(search: str = "", parent: Optional[str] = None, table_type: Optional[str] = None):
    if not USE_SUPABASE:
        return []
    try:
        query = supabase.table("udk_codes").select("*")
        if parent is not None:
            query = query.eq("parent_code", parent)
        elif table_type:
            query = query.eq("table_type", table_type)
        if search:
            query = query.or_(f"code.ilike.%{search}%,name_uz_cyrl.ilike.%{search}%,name_uz_latn.ilike.%{search}%")
        resp = query.order("code").limit(500).execute()
        print(f"[DICT] UDK query: {len(resp.data)} natija")
        return resp.data
    except Exception as e:
        print(f"[DICT] UDK xato: {e}")
        return []

@router.post("/udk")
def add_udk(b: UdkIn):
    if b.code == "4":
        raise HTTPException(400, "4-sinf REZERVDA — qo'shib bo'lmaydi!")
    if USE_SUPABASE:
        try:
            resp = supabase.table("udk_codes").insert(b.dict(exclude_none=True)).execute()
            return resp.data[0] if resp.data else {}
        except Exception as e:
            raise HTTPException(409, str(e))
    return {}

@router.put("/udk/{row_id}")
def upd_udk(row_id: int, b: UdkIn):
    if USE_SUPABASE:
        resp = supabase.table("udk_codes").update(b.dict(exclude_none=True)).eq("id", row_id).execute()
        return resp.data[0] if resp.data else {}
    return {}

@router.delete("/udk/{row_id}")
def del_udk(row_id: int):
    if USE_SUPABASE:
        supabase.table("udk_codes").delete().eq("id", row_id).execute()
    return {"ok": True}

TABLES = {
    "faculties": "faculties",
    "directions": "directions",
    "languages": "languages",
    "nationalities": "nationalities",
    "age_groups": "age_groups"
}

@router.get("/{tab}")
def list_tab(tab: str, search: str = ""):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    if USE_SUPABASE:
        try:
            query = supabase.table(TABLES[tab]).select("*")
            if search:
                query = query.or_(f"name.ilike.%{search}%,code.ilike.%{search}%")
            resp = query.order("id").execute()
            return resp.data
        except Exception as e:
            print(f"[DICT] {tab} xato: {e}")
            return []
    return []

@router.post("/{tab}")
def add_tab(tab: str, b: DictIn):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    if USE_SUPABASE:
        resp = supabase.table(TABLES[tab]).insert(b.dict(exclude_none=True)).execute()
        return resp.data[0] if resp.data else {}
    return {}

@router.put("/{tab}/{row_id}")
def upd_tab(tab: str, row_id: int, b: DictIn):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    if USE_SUPABASE:
        resp = supabase.table(TABLES[tab]).update(b.dict(exclude_none=True)).eq("id", row_id).execute()
        return resp.data[0] if resp.data else {}
    return {}

@router.delete("/{tab}/{row_id}")
def del_tab(tab: str, row_id: int):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    if USE_SUPABASE:
        supabase.table(TABLES[tab]).delete().eq("id", row_id).execute()
    return {"ok": True}
