import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        raise RuntimeError("DATABASE_URL o'rnatilmagan! Render Environment'da tekshiring.")
    
    # Render'da postgresql:// ni postgresql:// ga o'zgartirish (ba'zan kerak)
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)
    
    return psycopg2.connect(db_url, cursor_factory=RealDictCursor)
