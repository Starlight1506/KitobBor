from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import os, httpx

SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")
USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY)

if USE_SUPABASE:
    print(f"[DICT] ✅ Supabase URL: {SUPABASE_URL[:40]}...")
    print(f"[DICT] ✅ Supabase Key: {SUPABASE_KEY[:20]}...")
else:
    print("[DICT] ⚠️ SUPABASE_URL yoki SUPABASE_KEY yo'q")

router = APIRouter(prefix="/api/dictionaries", tags=["dictionaries"])

# ===== HTTPx Helper =====
def _headers(extra=None):
    h = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
    }
    if extra:
        h.update(extra)
    return h

def _url(table):
    return f"{SUPABASE_URL}/rest/v1/{table}"

def _get(table, select="*", filters=None, order=None, limit=None, count=False):
    if not USE_SUPABASE:
        return []
    params = {"select": select}
    headers = _headers()
    if count:
        headers["Prefer"] = "count=exact"
    if filters:
        for k, v in filters.items():
            params[k] = v
    if order:
        params["order"] = order
    if limit:
        params["limit"] = limit
    with httpx.Client(timeout=10) as client:
        resp = client.get(_url(table), params=params, headers=headers)
    if resp.status_code >= 400:
        print(f"[DICT] ❌ GET {table}: {resp.status_code} {resp.text[:200]}")
        return []
    if count:
        total = resp.headers.get("content-range", "0-0/0").split("/")[-1]
        return int(total) if total != "*" else 0
    return resp.json()

def _post(table, data):
    if not USE_SUPABASE:
        return {}
    headers = _headers({"Prefer": "return=representation"})
    with httpx.Client(timeout=10) as client:
        resp = client.post(_url(table), json=data, headers=headers)
    if resp.status_code >= 400:
        print(f"[DICT] ❌ POST {table}: {resp.status_code} {resp.text[:200]}")
        raise HTTPException(resp.status_code, resp.text[:200])
    rows = resp.json()
    return rows[0] if rows else {}

def _put(table, data, id_col="id", id_val=None):
    if not USE_SUPABASE:
        return {}
    headers = _headers({"Prefer": "return=representation"})
    url = f"{_url(table)}?{id_col}=eq.{id_val}"
    with httpx.Client(timeout=10) as client:
        resp = client.patch(url, json=data, headers=headers)
    if resp.status_code >= 400:
        print(f"[DICT] ❌ PUT {table}: {resp.status_code} {resp.text[:200]}")
        raise HTTPException(resp.status_code, resp.text[:200])
    rows = resp.json()
    return rows[0] if rows else {}

def _delete(table, id_col="id", id_val=None):
    if not USE_SUPABASE:
        return {"ok": True}
    headers = _headers()
    url = f"{_url(table)}?{id_col}=eq.{id_val}"
    with httpx.Client(timeout=10) as client:
        resp = client.delete(url, headers=headers)
    if resp.status_code >= 400:
        print(f"[DICT] ❌ DELETE {table}: {resp.status_code}")
    return {"ok": True}

# ===== Models =====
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

# ===== Endpoints =====
@router.get("/counts")
def get_counts():
    if not USE_SUPABASE:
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
            result[key] = _get(table, count=True)
            print(f"[DICT] ✅ {table}: {result[key]}")
        except Exception as e:
            print(f"[DICT] ❌ {table}: {e}")
            result[key] = 0
    return result

@router.get("/udk")
def list_udk(search: str = "", parent: Optional[str] = None, table_type: Optional[str] = None):
    if not USE_SUPABASE:
        return []
    filters = {}
    if parent is not None:
        filters["parent_code"] = f"eq.{parent}"
    elif table_type:
        filters["table_type"] = f"eq.{table_type}"
    if search:
        filters["or"] = f"(code.ilike.%{search}%,name_uz_cyrl.ilike.%{search}%,name_uz_latn.ilike.%{search}%)"
    data = _get("udk_codes", select="*", filters=filters, order="code.asc", limit=500)
    print(f"[DICT] UDK: {len(data)} natija")
    return data

@router.post("/udk")
def add_udk(b: UdkIn):
    if b.code == "4":
        raise HTTPException(400, "4-sinf REZERVDA — qo'shib bo'lmaydi!")
    data = b.dict(exclude_none=True)
    return _post("udk_codes", data)

@router.put("/udk/{row_id}")
def upd_udk(row_id: int, b: UdkIn):
    data = b.dict(exclude_none=True)
    return _put("udk_codes", data, id_val=row_id)

@router.delete("/udk/{row_id}")
def del_udk(row_id: int):
    return _delete("udk_codes", id_val=row_id)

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
    filters = {}
    if search:
        filters["or"] = f"(name.ilike.%{search}%,code.ilike.%{search}%)"
    return _get(TABLES[tab], select="*", filters=filters, order="id.asc")

@router.post("/{tab}")
def add_tab(tab: str, b: DictIn):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    return _post(TABLES[tab], b.dict(exclude_none=True))

@router.put("/{tab}/{row_id}")
def upd_tab(tab: str, row_id: int, b: DictIn):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    return _put(TABLES[tab], b.dict(exclude_none=True), id_val=row_id)

@router.delete("/{tab}/{row_id}")
def del_tab(tab: str, row_id: int):
    if tab not in TABLES:
        raise HTTPException(404, "Topilmadi")
    return _delete(TABLES[tab], id_val=row_id)
