from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api", tags=["Barcode Checkout"])


class CheckoutRequest(BaseModel):
    barcode: str
    student_id: int
    mode: str = "student"  # "student" (self-checkout) yoki "admin" (kutubxonachi)


def create_barcode_router(supabase):
    @router.get("/books/barcode/{code}")
    async def get_book_by_barcode(code: str):
        clean = code.strip()
        res = supabase.table("books").select("*").eq("barcode", clean).execute()
        if not res.data:
            raise HTTPException(status_code=404, detail=f"Shtrix-kod ({clean}) topilmadi")
        return {"status": "ok", "book": res.data[0]}

    @router.post("/loans/checkout")
    async def checkout_by_barcode(req: CheckoutRequest):
        clean_code = req.barcode.strip()

        # 1. Talabani tekshirish
        st_res = supabase.table("students").select("*").eq("id", req.student_id).execute()
        if not st_res.data:
            raise HTTPException(status_code=404, detail="Talaba topilmadi")
        student = st_res.data[0]

        # 2. Agar talaba o'z telefonidan olayotgan bo'lsa, NFC sessiya (TTL) ni tekshirish
        if req.mode == "student":
            verified_until = student.get("nfc_verified_until")
            if not verified_until:
                raise HTTPException(status_code=403, detail="Avval NFC kartangizni skanerga tekkizing")
            exp = datetime.fromisoformat(verified_until.replace("Z", "+00:00"))
            if datetime.now(timezone.utc) > exp:
                raise HTTPException(status_code=403, detail="NFC sessiya muddati tugadi. Kartani qayta tekkizing")

        # 3. Kitobni shtrix-kod orqali topish
        bk_res = supabase.table("books").select("*").eq("barcode", clean_code).execute()
        if not bk_res.data:
            raise HTTPException(status_code=404, detail=f"Kitob ({clean_code}) bazada topilmadi")
        book = bk_res.data[0]

        # 4. Kitobni rasmiylashtirish (loans jadvaliga yozish)
        loan_data = {
            "student_id": req.student_id,
            "book_id": book["id"],
            "status": "borrowed",
            "borrowed_at": datetime.now(timezone.utc).isoformat(),
        }
        loan_res = supabase.table("loans").insert(loan_data).execute()

        return {
            "status": "ok",
            "message": f"'{book.get('title', clean_code)}' muvaffaqiyatli rasmiylashtirildi!",
            "loan": loan_res.data[0] if loan_res.data else loan_data,
        }

    return router
