#!/usr/bin/env python3
import os
from dotenv import load_dotenv

# .env fayl yo'lini aniq ko'rsatish
load_dotenv('/home/asadxoja/KitobBor/.env')

print("=" * 60)
print("🔍 TEST 1: SUPABASE STORAGE")
print("=" * 60)
print(f"URL: {os.getenv('SUPABASE_URL')}")
print(f"KEY boshi: {os.getenv('SUPABASE_KEY', '')[:25]}...")

from supabase import create_client
from io import BytesIO

try:
    s = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))
    s.storage.from_('book-previews').upload(
        path='test.txt',
        file=BytesIO(b'test ok'),
        file_options={'content-type': 'text/plain'}
    )
    print("✅ STORAGE YUKLASH OK")
    s.storage.from_('book-previews').remove(['test.txt'])
    print("✅ STORAGE O'CHIRISH OK")
except Exception as e:
    print(f"❌ STORAGE XATO: {e}")

print()
print("=" * 60)
print("🔍 TEST 2: DATABASE CONNECTION")
print("=" * 60)
print(f"HOST: {os.getenv('DB_HOST')}")
print(f"USER: {os.getenv('DB_USER')}")
print(f"DB:   {os.getenv('DB_NAME')}")

import psycopg2
try:
    conn = psycopg2.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        database=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        connect_timeout=10
    )
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM books')
    count = cur.fetchone()[0]
    print(f"✅ DATABASE OK! Kitoblar soni: {count}")
    cur.close()
    conn.close()
except Exception as e:
    print(f"❌ DB XATO: {e}")
    print()
    print("💡 Yechimlar:")
    print("   1. Supabase Dashboard → Settings → Database → 'Enable IPv4 add-on' bosing")
    print("   2. Parolni tekshiring")
