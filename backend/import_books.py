import os
import pandas as pd
from psycopg2.extras import execute_values
from backend.database import get_db_connection

EXCEL_FILE = "kitoblar.xlsx"  # Excel faylingiz nomi/manzili

def import_from_excel():
    # 1. Excel faylni o'qish va bo'sh kataklarni (NaN) tozalash
    df = pd.read_excel(EXCEL_FILE).fillna("")

    # Excel ustun nomlarini o'zingiznikiga moslang!
    # Masalan: Excel'da "Nomi", "Muallif", "Janr" bo'lsa, shularni yozing:
    rows = []
    for _, row in df.iterrows():
        title = str(row.get("title", "")).strip()
        author = str(row.get("author", "Noma'lum")).strip()
        category = str(row.get("category", "Umumiy")).strip()
        isbn = str(row.get("isbn", "")).strip() or None

        if title:  # Bo'sh qatorlarni tashlab ketish
            rows.append((title, author, category, isbn, True))

    if not rows:
        print("❌ Excel faylda yuklanadigan kitob topilmadi!")
        return

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        # 2. Eski test kitoblarni tozalash (ID ni 1 dan qayta boshlash)
        # CASCADE — agar test kitoblarga bog'langan test bronlar bo'lsa, ularni ham tozalaydi
        cur.execute("TRUNCATE TABLE books RESTART IDENTITY CASCADE;")
        print("🧹 Eski test kitoblar tozalandi.")

        # 3. Yangi kitoblarni bitta so'rovda (bulk insert) yuklash
        # DIQQAT: books jadvalidagi ustun nomlarini o'zingizning bazangizga moslang!
        query = """
            INSERT INTO books (title, author, category, isbn, is_available)
            VALUES %s
        """
        execute_values(cur, query, rows)
        conn.commit()
        print(f"✅ Muvaffaqiyatli! {len(rows)} ta kitob PostgreSQL'ga yuklandi.")

    except Exception as e:
        conn.rollback()
        print(f"❌ Xato yuz berdi (baza o'zgarmadi): {e}")
    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    import_from_excel()
