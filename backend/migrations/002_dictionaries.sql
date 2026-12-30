-- ============ LUG'ATLAR MODULI (UDK + Reference Data) ============
-- DATA INTEGRITY: UDK.pdf (O'zbekiston Milliy kutubxonasi, 2023) — o'zgarishsiz.
-- 4-SINF: 1961-yildan REZERVDA. is_reserved=TRUE, is_active=FALSE. Oddiy sinf EMAS!

CREATE TABLE IF NOT EXISTS udk_codes (
  id            SERIAL PRIMARY KEY,
  code          VARCHAR(64) UNIQUE NOT NULL,
  parent_code   VARCHAR(64) REFERENCES udk_codes(code) ON DELETE SET NULL,
  table_type    VARCHAR(20) NOT NULL DEFAULT 'MAIN'
                CHECK (table_type IN ('MAIN','Ia','Ib','Ic','Id','Ie','If','Ig','Ih','Ik','SPECIAL')),
  name_uz_cyrl  TEXT NOT NULL,
  name_uz_latn  TEXT NOT NULL,
  description   TEXT,
  is_reserved   BOOLEAN NOT NULL DEFAULT FALSE,
  is_active     BOOLEAN NOT NULL DEFAULT TRUE,
  created_at    TIMESTAMPTZ DEFAULT now(),
  updated_at    TIMESTAMPTZ DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_udk_parent ON udk_codes(parent_code);
CREATE INDEX IF NOT EXISTS idx_udk_type   ON udk_codes(table_type);
CREATE INDEX IF NOT EXISTS idx_udk_code   ON udk_codes(code);

CREATE TABLE IF NOT EXISTS faculties (
  id SERIAL PRIMARY KEY, code VARCHAR(32) UNIQUE NOT NULL, name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS directions (
  id SERIAL PRIMARY KEY,
  faculty_id INT REFERENCES faculties(id) ON DELETE CASCADE,
  code VARCHAR(32) NOT NULL, name TEXT NOT NULL,
  UNIQUE(faculty_id, code)
);
CREATE TABLE IF NOT EXISTS languages (
  id SERIAL PRIMARY KEY,
  udk_code VARCHAR(64) REFERENCES udk_codes(code) ON DELETE SET NULL,
  name TEXT UNIQUE NOT NULL
);
CREATE TABLE IF NOT EXISTS nationalities (
  id SERIAL PRIMARY KEY,
  udk_code VARCHAR(64) REFERENCES udk_codes(code) ON DELETE SET NULL,
  name TEXT UNIQUE NOT NULL
);
CREATE TABLE IF NOT EXISTS age_groups (
  id SERIAL PRIMARY KEY,
  udk_code VARCHAR(64) REFERENCES udk_codes(code) ON DELETE SET NULL,
  name TEXT UNIQUE NOT NULL, min_age INT, max_age INT
);

-- Kitoblarga UDK bog'lanishi (o'chirish himoyasi shu ustun orqali)
ALTER TABLE books ADD COLUMN IF NOT EXISTS udk_code VARCHAR(64)
  REFERENCES udk_codes(code) ON DELETE SET NULL;

-- ================= SEED: ASOSIY 9 SINF + 4-REZERV (UDK.pdf, o'zgarishsiz) =================
INSERT INTO udk_codes (code, table_type, name_uz_cyrl, name_uz_latn, is_reserved, is_active) VALUES
('0','MAIN','Фан ва билим. Ташкиллаштириш. Ахборот технологиялари. Ахборот. Ҳужжатлар. Кутубхона иши. Муассасалар. Публикациялар','Fan va bilim. Tashkillashtirish. Axborot texnologiyalari. Axborot. Hujjatlar. Kutubxona ishi. Muassasalar. Publikatsiyalar',FALSE,TRUE),
('1','MAIN','Фалсафа. Психология','Falsafa. Psixologiya',FALSE,TRUE),
('2','MAIN','Дин. Илоҳиёт','Din. Ilohiyot',FALSE,TRUE),
('3','MAIN','Ижтимоий фанлар','Ijtimoiy fanlar',FALSE,TRUE),
('4','MAIN','РЕЗЕРВ — 1961 йилдан банд эмас, келажагда фойдаланиш учун резерв қилиб қўйилган','REZERV — 1961-yildan band emas, kelajakda foydalanish uchun rezerv qilib qo''yilgan',TRUE,FALSE),
('5','MAIN','Математика ва табиий фанлар','Matematika va tabiiy fanlar',FALSE,TRUE),
('6','MAIN','Амалий фанлар. Тиббиёт. Технология','Amaliy fanlar. Tibbiyot. Texnologiya',FALSE,TRUE),
('7','MAIN','Санъат. Оммавий кўнгил очиш. Томоша. Спорт','San''at. Ommaviy ko''ngil ochish. Tomosha. Sport',FALSE,TRUE),
('8','MAIN','Тил. Тилшунослик. Лингвистика. Адабиёт','Til. Tilshunoslik. Lingvistika. Adabiyot',FALSE,TRUE),
('9','MAIN','География. Биографиялар. Тарих','Geografiya. Biografiyalar. Tarix',FALSE,TRUE)
ON CONFLICT (code) DO NOTHING;

-- ================= SEED: YORDAMCHI JADVALLAR (UDK.pdf, o'zgarishsiz) =================
INSERT INTO udk_codes (code, table_type, name_uz_cyrl, name_uz_latn) VALUES
-- Jadval Ia (bog'lash)
('+','Ia','Қўшиш / "ва"','Qo''shish / "va"'),
('/','Ia','Тарқалиш / "гача"','Tarqalish / "gacha"'),
-- Jadval Ib (nisbat)
(':','Ib','Оддий нисбат','Oddiy nisbat'),
('[...]','Ib','Гуруҳлаш','Guruhlash'),
('::','Ib','Кетма-кетликни мустаҳкамлаш','Ketma-ketlikni mustahkamlash'),
-- Jadval Ic (tillar)
('=512.133','Ic','Ўзбек тили','O''zbek tili'),
('=161.1','Ic','Рус тили','Rus tili'),
('=111','Ic','Инглиз тили','Ingliz tili'),
('=112.2','Ic','Немис адабий ёзма тили','Nemis adabiy yozma tili'),
('=133.1','Ic','Француз тили','Fransuz tili'),
('=411.21','Ic','Араб тили','Arab tili'),
('=512.121','Ic','Қорақалпоқ тили','Qoraqalpoq tili'),
('=512.122','Ic','Қозоқ тили','Qozoq tili'),
('=222.8','Ic','Тожик тили','Tojik tili'),
('=521','Ic','Япон тили','Yapon tili'),
('=531','Ic','Корейс тили','Koreys tili'),
('=581','Ic','Хитой тиллари','Xitoy tillari'),
('=93','Ic','Дастурлаш тиллари / Компьютер тиллари','Dasturlash tillari / Kompyuter tillari'),
-- Jadval Id (hujjat shakli)
('(02)','Id','Китоблар умумий тарзда','Kitoblar umumiy tarzda'),
('(031)','Id','Энциклопедиялар','Entsiklopediyalar'),
('(035)','Id','Маълумотномалар. Қўлланмалар','Ma''lumotnomalar. Qo''llanmalar'),
('(038)','Id','Луғатлар','Lug''atlar'),
('(043)','Id','Тезислар. Диссертациялар','Tezislar. Dissertatsiyalar'),
('(075.3)','Id','Ўрта мактаб учун дарсликлар','O''rta maktab uchun darsliklar'),
('(075.8)','Id','Олий ўқув юртлари, университетлар учун дарсликлар ва ўқув қўлланмалари','Oliy o''quv yurtlari, universitetlar uchun darsliklar va o''quv qo''llanmalari'),
-- Jadval Ie (joy)
('(100)','Ie','Бутун дунё. Халқаро','Butun dunyo. Xalqaro'),
('(575.1)','Ie','Ўзбекистон','O''zbekiston'),
('(575.1-25)','Ie','Тошкент','Toshkent'),
('(575.111)','Ie','Тошкент вилояти','Toshkent viloyati'),
('(575.141)','Ie','Самарқанд вилояти','Samarqand viloyati'),
('(575.146)','Ie','Бухоро вилояти','Buxoro viloyati'),
('(575.172)','Ie','Қорақалпоғистон','Qoraqalpog''iston'),
-- Jadval If (xalqlar/millatlar)
('(=512.133)','If','Ўзбеклар','O''zbeklar'),
('(=512.121)','If','Қорақалпоқлар','Qoraqalpoqlar'),
('(=161.1)','If','Руслар','Ruslar'),
('(=111)','If','Инглиз тилида сўзлашувчи халқлар','Ingliz tilida so''zlashuvchi xalqlar'),
('(=411.21)','If','Араблар','Arablar'),
-- Jadval Ig (vaqt)
('"20"','Ig','XXI аср','XXI asr'),
-- Jadval Ih (o'zlashtirilgan)
('*','Ih','Юлдузча','Yulduzcha'),
('A/Z','Ih','Алифболи бўлиниш','Alifboli bo''linish'),
-- Jadval Ik (yosh guruhlari)
('-053.2','Ik','Болалар ва гўдаклар умумий тарзда','Bolalar va go''daklar umumiy tarzda'),
('-053.4','Ik','Мактабгача ёшдаги болалар','Maktabgacha yoshdagi bolalar'),
('-053.5','Ik','Мактаб ёшидаги болалар','Maktab yoshidagi bolalar'),
('-053.6','Ik','Ўсмирлар. Тинэйжерлар','O''smirlar. Teynjerlar'),
('-053.8','Ik','Катталар','Kattalar'),
('-053.9','Ik','Қариялар','Qariyalar')
ON CONFLICT (code) DO NOTHING;

-- Bog'liq lug'at jadvallari (udk_codes bilan bir xil manba)
INSERT INTO languages (udk_code, name) VALUES
('=512.133','O''zbek tili'),('=161.1','Rus tili'),('=111','Ingliz tili'),('=112.2','Nemis adabiy yozma tili'),
('=133.1','Fransuz tili'),('=411.21','Arab tili'),('=512.121','Qoraqalpoq tili'),('=512.122','Qozoq tili'),
('=222.8','Tojik tili'),('=521','Yapon tili'),('=531','Koreys tili'),('=581','Xitoy tillari'),('=93','Dasturlash tillari')
ON CONFLICT (name) DO NOTHING;

INSERT INTO nationalities (udk_code, name) VALUES
('(=512.133)','O''zbeklar'),('=512.121','Qoraqalpoqlar'),('=161.1','Ruslar'),
('(=111)','Ingliz tilida so''zlashuvchi xalqlar'),('=411.21','Arablar')
ON CONFLICT (name) DO NOTHING;

INSERT INTO age_groups (udk_code, name, min_age, max_age) VALUES
('-053.2','Bolalar va go''daklar',0,17),
('-053.4','Maktabgacha yoshdagi bolalar',0,6),
('-053.5','Maktab yoshidagi bolalar',7,14),
('-053.6','O''smirlar. Teynjerlar',15,19),
('-053.8','Kattalar',20,59),
('-053.9','Qariyalar',60,NULL)
ON CONFLICT (name) DO NOTHING;
