-- 1. Kitoblar jadvaliga shtrix-kod (ISBN/EAN-13) ustuni
ALTER TABLE books
ADD COLUMN IF NOT EXISTS barcode VARCHAR(64) UNIQUE;

CREATE INDEX IF NOT EXISTS idx_books_barcode ON books(barcode);

-- 2. Talabalar jadvaliga NFC sessiya vaqti (TTL - 5 daqiqa himoya)
ALTER TABLE students
ADD COLUMN IF NOT EXISTS nfc_verified_until TIMESTAMPTZ;
