#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KitobBor — PDF Preview Generator (Production)
Zip'dan PDF'larni olib, 15% preview yaratadi, Supabase'ga yuklaydi.
"""

import os
import sys
import zipfile
import tempfile
import re
import logging
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from supabase import create_client, Client
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("pdf_processing.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Environment
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
STORAGE_BUCKET = os.getenv("STORAGE_BUCKET", "book-previews")

# Database
DB_HOST = os.getenv("DB_HOST", "db.your-project.supabase.co")
DB_NAME = os.getenv("DB_NAME", "postgres")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT", "5432")

# Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )

def extract_book_id_from_filename(filename: str) -> int:
    """Fayl nomidan book ID'ni ajratish: '№ 12 ...' -> 12"""
    match = re.search(r'№\s*(\d+)', filename)
    if match:
        return int(match.group(1))
    
    # Alternative: '# 8 ...' -> 8
    match = re.search(r'#\s*(\d+)', filename)
    if match:
        return int(match.group(1))
    
    return None

def extract_preview(input_pdf: Path, output_pdf: Path, percent: float = 0.15) -> bool:
    """PDF'dan birinchi 15% sahifani ajratish"""
    try:
        reader = PdfReader(str(input_pdf))
        total_pages = len(reader.pages)
        
        if total_pages == 0:
            logger.warning(f"Bo'sh PDF: {input_pdf.name}")
            return False
        
        preview_pages = max(1, int(total_pages * percent))
        
        writer = PdfWriter()
        for i in range(preview_pages):
            writer.add_page(reader.pages[i])
        
        with open(output_pdf, 'wb') as f:
            writer.write(f)
        
        logger.info(f"✅ {input_pdf.name}: {preview_pages}/{total_pages} sahifa ({percent*100}%)")
        return True
        
    except Exception as e:
        logger.error(f"❌ Xato {input_pdf.name}: {e}")
        return False

def upload_to_supabase(file_path: Path, book_id: int) -> str:
    """PDF'ni Supabase Storage'ga yuklash"""
    try:
        safe_name = f"book_{book_id}.pdf"
        
        # ✅ BYTES o'qib yuboramiz
        with open(file_path, 'rb') as f:
            file_bytes = f.read()
        
        response = supabase.storage.from_(STORAGE_BUCKET).upload(
            path=safe_name,
            file=file_bytes,  # bytes!
            file_options={"content-type": "application/pdf"}
        )
        
        public_url = supabase.storage.from_(STORAGE_BUCKET).get_public_url(safe_name)
        logger.info(f"📤 Yuklandi: {public_url}")
        return public_url
        
    except Exception as e:
        logger.error(f"❌ Yuklash xatosi: {e}")
        return None

def update_database(book_id: int, pdf_url: str):
    """Database'da pdf_url ni yangilash"""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "UPDATE books SET pdf_url = %s WHERE id = %s",
            (pdf_url, book_id)
        )
        conn.commit()
        cur.close()
        conn.close()
        logger.info(f"💾 Database yangilandi: Book {book_id}")
    except Exception as e:
        logger.error(f"❌ Database xatosi: {e}")

def process_zip(zip_path: Path):
    """Zip faylni qayta ishlash"""
    logger.info(f"📦 Zip fayl ochilmoqda: {zip_path}")
    logger.info(f"💾 Hajmi: {zip_path.stat().st_size / 1024 / 1024:.1f} MB")
    
    temp_dir = tempfile.mkdtemp()
    logger.info(f"📁 Vaqtinchalik papka: {temp_dir}")
    
    processed = 0
    failed = 0
    skipped = 0
    
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            pdf_files = [f for f in zip_ref.namelist() if f.lower().endswith('.pdf')]
            logger.info(f"📚 {len(pdf_files)} ta PDF topildi")
            
            for idx, pdf_name in enumerate(pdf_files, 1):
                logger.info(f"\n[{idx}/{len(pdf_files)}] {pdf_name}")
                
                try:
                    # Book ID'ni ajratish
                    book_id = extract_book_id_from_filename(pdf_name)
                    
                    if not book_id:
                        logger.warning(f"⚠️ Book ID topilmadi: {pdf_name}")
                        skipped += 1
                        continue
                    
                    # PDF'ni vaqtinchalik papkaga chiqarish
                    zip_ref.extract(pdf_name, temp_dir)
                    input_pdf = Path(temp_dir) / pdf_name
                    
                    # Preview yaratish
                    preview_pdf = Path(temp_dir) / f"preview_{book_id}.pdf"
                    if extract_preview(input_pdf, preview_pdf, 0.15):
                        # Supabase'ga yuklash
                        pdf_url = upload_to_supabase(preview_pdf, book_id)
                        
                        if pdf_url:
                            update_database(book_id, pdf_url)
                            processed += 1
                        else:
                            failed += 1
                    else:
                        failed += 1
                    
                    # Vaqtinchalik fayllarni o'chirish (RAM tejamkor)
                    input_pdf.unlink(missing_ok=True)
                    preview_pdf.unlink(missing_ok=True)
                    
                except Exception as e:
                    logger.error(f"❌ Xato {pdf_name}: {e}")
                    failed += 1
    
    finally:
        import shutil
        shutil.rmtree(temp_dir, ignore_errors=True)
    
    logger.info(f"\n{'='*60}")
    logger.info(f"✅ TUGALLANDI!")
    logger.info(f"📊 Muaffaqiyatli: {processed}")
    logger.info(f"❌ Xatolar: {failed}")
    logger.info(f"⚠️ O'tkazib yuborildi: {skipped}")
    logger.info(f"{'='*60}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Foydalanish: python3 process_pdfs_production.py <zip_file_path>")
        sys.exit(1)
    
    zip_path = Path(sys.argv[1])
    if not zip_path.exists():
        print(f"❌ Fayl topilmadi: {zip_path}")
        sys.exit(1)
    
    process_zip(zip_path)
