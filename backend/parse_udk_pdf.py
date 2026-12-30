#!/usr/bin/env python3
"""UDK.pdf (288 bet, O'zMilliy kutubxona 2023) -> udk_full_seed.json + SQL.
Foydalanish: pip install pdfplumber
  python3 parse_udk_pdf.py UDK.pdf
  python3 parse_udk_pdf.py UDK.pdf --apply   (DB'ga yuklash uchun DATABASE_URL kerak)
"""
import re, csv, json, sys, argparse
from pathlib import Path
import pdfplumber

CODE_RE = re.compile(
    r'^\s*((?:\d[\d.\-/]*|\(\d[^)]*\)|\(\d[^)]*\)?\(\d[^)]*\)|=\d[\d.]*|-\d[\d.]*|"[^"]+"|A/Z|А/Я|\*|::|:|/|\+|\[[^\]]*\]))\s{1,}(\S.*)$'
)
SKIP_WORDS = re.compile(r'^(удк|universal|decimal|classification|жадвал|таблиц|мундарижа|содержание|стр\.|bet|page)', re.I)

def norm_code(c):
    return c.strip().replace('’', "'").replace('“','"').replace('”','"')

def infer_parent(code, known):
    """004.43 -> 004.4 -> 004 -> 00 -> 0 (eng uzun mavjud prefiks)"""
    if not re.match(r'^\d', code): return None
    for cut in range(len(code)-1, 0, -1):
        p = code[:cut]
        if p in known: return p
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf"); ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    rows, unparsed, conflicts = {}, [], []
    page_no = 0
    with pdfplumber.open(a.pdf) as pdf:
        for page in pdf.pages:
            page_no += 1
            txt = page.extract_text() or ""
            for line in txt.splitlines():
                s = line.strip()
                if not s or SKIP_WORDS.search(s) or page_no <= 3:  # muqova/mundarija
                    continue
                m = CODE_RE.match(s)
                if m:
                    code, name = norm_code(m.group(1)), m.group(2).strip()
                    if len(name) < 2: continue
                    if code in rows:
                        if rows[code]["name_uz_cyrl"] != name:
                            conflicts.append({"code": code, "kept": rows[code]["name_uz_cyrl"], "ignored": name, "page": page_no})
                        continue
                    rows[code] = {"code": code, "name_uz_cyrl": name, "page": page_no}
                else:
                    unparsed.append({"page": page_no, "line": s})

    known = set(rows)
    for r in rows.values():
        r["parent_code"] = infer_parent(r["code"], known)
        r["table_type"] = "MAIN" if re.match(r'^[0-9]$', r["code"]) else "SPECIAL"
        r["name_uz_latn"] = r["name_uz_cyrl"]  # lotincha: admin keyin to'ldiradi (translit avtomatik emas — xato yo'l qo'ymaslik uchun)
        r["is_reserved"] = (r["code"] == "4")
        r["is_active"] = (r["code"] != "4")

    # VALIDATION — qat'iy nazorat
    mains = [c for c in rows if re.match(r'^[0-9]$', c)]
    assert "4" in rows and rows["4"]["is_reserved"], "XATO: 4-sinf rezerv sifatida topilmadi!"
    assert len(mains) >= 9, f"XATO: asosiy sinflar {len(mains)} ta (9+ bo'lishi shart)"
    assert len(rows) > 500, f"XATO: jami {len(rows)} yozuv — juda kam, PDF noto'g'ri o'qilgan"
    print(f"✓ Jami UDK yozuvlari: {len(rows)} | Asosiy sinflar: {len(mains)} | 4-sinf: REZERV ✓")
    print(f"⚠ Mos kelmagan qatorlar: {len(unparsed)} | Ziddiyatlar: {len(conflicts)}")

    Path("udk_full_seed.json").write_text(json.dumps(list(rows.values()), ensure_ascii=False, indent=1), encoding="utf-8")
    with open("udk_unparsed.csv","w",newline="",encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["page","line"]); w.writeheader(); w.writerows(unparsed)
    with open("udk_conflicts.csv","w",newline="",encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["code","kept","ignored","page"]); w.writeheader(); w.writerows(conflicts)

    sql = Path("udk_full_seed.sql").open("w", encoding="utf-8")
    for r in rows.values():
        pc = f"'{r['parent_code']}'" if r["parent_code"] else "NULL"
        esc = lambda t: t.replace("'","''")
        sql.write(f"INSERT INTO udk_codes (code,parent_code,table_type,name_uz_cyrl,name_uz_latn,is_reserved,is_active) "
                  f"VALUES ('{esc(r['code'])}',{pc},'{r['table_type']}','{esc(r['name_uz_cyrl'])}','{esc(r['name_uz_latn'])}',{str(r['is_reserved']).upper()},{str(r['is_active']).upper()}) "
                  f"ON CONFLICT (code) DO NOTHING;\n")
    sql.close()
    print("✓ udk_full_seed.json / udk_full_seed.sql / udk_unparsed.csv / udk_conflicts.csv yaratildi")
    print("→ ENDI: udk_unparsed.csv ni ko'zingiz bilan tekshiring, kerakli qatorlarni qo'lda SQL'ga qo'shing.")

    if a.apply:
        import os, psycopg2
        conn = psycopg2.connect(os.environ["DATABASE_URL"])
        cur = conn.cursor()
        cur.execute(Path("udk_full_seed.sql").read_text(encoding="utf-8"))
        conn.commit(); conn.close()
        print("✓ DB'ga yuklandi (ON CONFLICT DO NOTHING — seed qiymatlari himoyalangan)")

if __name__ == "__main__":
    main()
