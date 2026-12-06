import pandas as pd
from psycopg2.extras import execute_values
from backend.database import get_db_connection

EXCEL_FILE = "kitoblar.xlsx"
DEDUPLICATE = True

def parse_author_title(text):
    text = str(text).strip()
    if "\n" in text:
        parts = [p.strip() for p in text.split("\n") if p.strip()]
        author = parts[0].rstrip(".")
        title = " ".join(parts[1:]).rstrip(".")
        return title or author, author
    if ". " in text:
        author, title = text.split(". ", 1)
        return title.strip().rstrip("."), author.strip()
    return text, "Noma'lum"

def import_from_excel():
    print(f"📖 {EXCEL_FILE} faylining barcha varaqlari o'qilmoqda...")
    all_sheets = pd.read_excel(EXCEL_FILE, sheet_name=None, header=None)

    books_data = []
    seen_titles = set()

    for sheet_name, df in all_sheets.items():
        if not str(sheet_name).upper().startswith("AKT"):
            continue

        for _, row in df.iloc[9:].iterrows():
            if len(row) < 4:
                continue

            inv_num = str(row.iloc[1]).strip() if pd.notna(row.iloc[1]) else ""
            raw_book = str(row.iloc[3]).strip() if pd.notna(row.iloc[3]) else ""

            if not raw_book or "Muallif" in raw_book or "Автор" in raw_book or raw_book == "nan":
                continue

            title, author = parse_author_title(raw_book)
            title_key = title.lower()

            if DEDUPLICATE and title_key in seen_titles:
                continue
            seen_titles.add(title_key)

            books_data.append({
                "title": title[:250],
                "author": author[:150],
                "category": str(sheet_name)[:100],
                "isbn": inv_num[:50] or None,
                "is_available": True,
            })

    if not books_data:
        print("❌ Kitoblar topilmadi!")
        return

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        # Bazadagi mavjud ustunlarni avtomatik aniqlash
        cur.execute("""
            SELECT column_name
            FROM information_schema.columns
            WHERE table_name = 'books';
        """)
        db_cols = {r["column_name"] for r in cur.fetchall()}
        target_cols = [c for c in ["title", "author", "category", "isbn", "is_available"] if c in db_cols]
        print(f"📋 Bazada topilgan ustunlar: {target_cols}")

        rows = [tuple(b[c] for c in target_cols) for b in books_data]

        cur.execute("TRUNCATE TABLE books RESTART IDENTITY CASCADE;")
        print("🧹 Eski test kitoblar tozalandi.")

        cols_sql = ", ".join(target_cols)
        query = f"INSERT INTO books ({cols_sql}) VALUES %s"
        execute_values(cur, query, rows)
        conn.commit()
        print(f"✅ Muvaffaqiyatli! {len(rows)} ta haqiqiy kitob PostgreSQL'ga yuklandi.")
    except Exception as e:
        conn.rollback()
        print(f"❌ Baza xatosi: {e}")
    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    import_from_excel()
