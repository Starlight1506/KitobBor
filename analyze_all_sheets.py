"""
Barcha 63 ta listni tahlil qilish
"""
import openpyxl

EXCEL_FILE = "akt_2026.xlsx"  # O'zgartirildi

wb = openpyxl.load_workbook(EXCEL_FILE, data_only=True)

print(f"📊 Jami listlar: {len(wb.sheetnames)}")
print(f"📋 List nomlari: {wb.sheetnames[:5]}... {wb.sheetnames[-5:]}")
print()

total_rows = 0
total_books = 0

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    rows = list(ws.iter_rows(values_only=True))
    
    # Sarlavha qatorini topish (odatda 5-qator)
    header_row = None
    data_start = None
    
    for i, row in enumerate(rows[:10], 1):
        if row and any(row):
            if "T/r" in str(row[0]) or "Inventar" in str(row[1] if len(row) > 1 else ""):
                header_row = i
                data_start = i + 1
                break
    
    if data_start:
        data_rows = [r for r in rows[data_start-1:] if r and r[0]]
        total_rows += len(data_rows)
        print(f"✅ {sheet_name}: {len(data_rows)} ta qator (sarlavha: {header_row}-qator)")
    else:
        print(f"⚠️ {sheet_name}: Sarlavha topilmadi")

print(f"\n📊 JAMI: {total_rows} ta kitob nusxasi")
