-- KitobBor: To'liq Import (63 ta list)
-- Yaratilgan: 2026-12-16T18:09:24.236924
-- Jami noyob kitoblar: 566
-- Jami nusxalar: 7509

BEGIN;

-- Eski test ma'lumotlarini o'chirish
DELETE FROM books WHERE barcode LIKE '9789943%';

-- Muallif va sarlavha (yozuv ikki satrli) Автор и за... (63 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Muallif va sarlavha (yozuv ikki satrli) Автор и заглавия (запись двухстрочная)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000001',
  'Zal: 1 | Javon: A | Tokcha: 1',
  TRUE,
  'Inventar raqami Инвентарный номер, Inventar raqami Инвентарный номер, Inventar raqami Инвентарный номер (+60 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Суд экспертидаси: саволларни шакллантиришнинг муҳи... (3 nusxa, 65,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Суд экспертидаси: саволларни шакллантиришнинг муҳим жиҳатлари',
  'Туримбетов Р',
  'Huquqshunoslik',
  '97899430000002',
  'Zal: 1 | Javon: A | Tokcha: 2',
  TRUE,
  '2026/1-1, 2026/1-2, 2026/1-3',
  0,
  65000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Жиноий-ҳуқуқий фанлар бўйича тестлар... (2 nusxa, 75,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Жиноий-ҳуқуқий фанлар бўйича тестлар',
  'Назаров М',
  'Huquqshunoslik',
  '97899430000003',
  'Zal: 1 | Javon: A | Tokcha: 3',
  TRUE,
  '2026/1-4, 2026/1-5',
  0,
  75000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Фуқаролик ишлари бўйича давлат божини белгилаш ва ... (2 nusxa, 50,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Фуқаролик ишлари бўйича давлат божини белгилаш ва ундириш тартиби',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000004',
  'Zal: 1 | Javon: A | Tokcha: 4',
  TRUE,
  '2026/1-6, 2026/1-7',
  0,
  50000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Фуқаролик ишлари бўйича суд амалиёти К.II... (2 nusxa, 65,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Фуқаролик ишлари бўйича суд амалиёти К.II',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000005',
  'Zal: 1 | Javon: A | Tokcha: 5',
  TRUE,
  '2026/1-8, 2026/1-9',
  0,
  65000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Фуқаролик ишлари бўйича судга мурожаат қилиш... (2 nusxa, 55,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Фуқаролик ишлари бўйича судга мурожаат қилиш',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000006',
  'Zal: 1 | Javon: A | Tokcha: 6',
  TRUE,
  '2026/1-10, 2026/1-11',
  0,
  55000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Интеллектуал мулк объектларини суд орқали ҳимоя қи... (2 nusxa, 68,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Интеллектуал мулк объектларини суд орқали ҳимоя қилиш: назария ва амалиёт',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000007',
  'Zal: 1 | Javon: A | Tokcha: 7',
  TRUE,
  '2026/1-12, 2026/1-13',
  0,
  68000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xaqnazarov Sh.X.Sudda ish yuritish tartibi... (2 nusxa, 65,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xaqnazarov Sh.X.Sudda ish yuritish tartibi',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000008',
  'Zal: 1 | Javon: A | Tokcha: 8',
  TRUE,
  '2026/1-14, 2026/1-15',
  0,
  65000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Амиров З.А.История становления международных судов... (2 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Амиров З.А.История становления международных судов и применение международно-правовых норм в национальных судах',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000009',
  'Zal: 1 | Javon: A | Tokcha: 9',
  TRUE,
  '2026/1-16, 2026/1-17',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Халқаро судларнинг шаклланиш тарихи ва миллий судл... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Халқаро судларнинг шаклланиш тарихи ва миллий судларда халқаро ҳуқуқ нормаларининг қўлланилиши',
  'Амиров З.А',
  'Huquqshunoslik',
  '97899430000010',
  'Zal: 1 | Javon: A | Tokcha: 10',
  TRUE,
  '2026/1-18',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Суд тизимида манфаатлар тўқнашуви ва коррупцияга қ... (1 nusxa, 60,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Суд тизимида манфаатлар тўқнашуви ва коррупцияга қарши курашиш',
  'Исоқов Ҳ.-М.И',
  'Huquqshunoslik',
  '97899430000011',
  'Zal: 1 | Javon: A | Tokcha: 11',
  TRUE,
  '2026/1-19',
  0,
  60000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Иқтисодий ишлар бўйича суд амалиёти... (1 nusxa, 48,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Иқтисодий ишлар бўйича суд амалиёти',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000012',
  'Zal: 1 | Javon: A | Tokcha: 12',
  TRUE,
  '2026/1-20',
  0,
  48000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Судлар фаолиятида ҳуқуқни қўллаш амалиёти... (1 nusxa, 35,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Судлар фаолиятида ҳуқуқни қўллаш амалиёти',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000013',
  'Zal: 1 | Javon: A | Tokcha: 13',
  TRUE,
  '2026/1-21',
  0,
  35000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Сулайманов О.Р.Суд ҳокимияти мустақиллигига оид ха... (1 nusxa, 40,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Сулайманов О.Р.Суд ҳокимияти мустақиллигига оид халқаро стандартлар',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000014',
  'Zal: 1 | Javon: A | Tokcha: 14',
  TRUE,
  '2026/1-22',
  0,
  40000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Маъмурий ишлар бўйича суд амалиёти... (1 nusxa, 35,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Маъмурий ишлар бўйича суд амалиёти',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000015',
  'Zal: 1 | Javon: A | Tokcha: 15',
  TRUE,
  '2026/1-23',
  0,
  35000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Маъмурий ишлар бўйича суд ҳужжатлари намуналари... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Маъмурий ишлар бўйича суд ҳужжатлари намуналари',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000016',
  'Zal: 1 | Javon: A | Tokcha: 16',
  TRUE,
  '2026/1-24',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Корпоратив низоларни судда кўришга оид айрим масал... (1 nusxa, 30,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Корпоратив низоларни судда кўришга оид айрим масалалар',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000017',
  'Zal: 1 | Javon: A | Tokcha: 17',
  TRUE,
  '2026/1-25',
  0,
  30000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Инсон ҳуқуқлари бўйича халқаро шартномалар тўплами... (1 nusxa, 28,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Инсон ҳуқуқлари бўйича халқаро шартномалар тўплами',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000018',
  'Zal: 1 | Javon: A | Tokcha: 18',
  TRUE,
  '2026/1-26',
  0,
  28000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Аёллар ва болаларнинг мулкий ҳуқуқ ва манфаатларин... (1 nusxa, 27,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Аёллар ва болаларнинг мулкий ҳуқуқ ва манфаатларини ҳуқуқий таъминлашнинг муаммолари',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000019',
  'Zal: 1 | Javon: A | Tokcha: 19',
  TRUE,
  '2026/1-27',
  0,
  27000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Gender tengligi va gender zo’ravonligi savol va ja... (1 nusxa, 57,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Gender tengligi va gender zo’ravonligi savol va javoblarda',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000020',
  'Zal: 1 | Javon: A | Tokcha: 20',
  TRUE,
  '2026/1-28',
  0,
  57000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Иқтисодий ишларни биринчи инстанция судларида кўри... (2 nusxa, 70,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Иқтисодий ишларни биринчи инстанция судларида кўриш тартиби',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000021',
  'Zal: 1 | Javon: A | Tokcha: 21',
  TRUE,
  '2026/1-29, 2026/1-30',
  0,
  70000.0
) ON CONFLICT (barcode) DO NOTHING;

-- The economist''s world... (8 nusxa, 50,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'The economist''s world',
  'Kurbanova N.P',
  'Huquqshunoslik',
  '97899430000022',
  'Zal: 1 | Javon: A | Tokcha: 22',
  TRUE,
  '2026/1-32, 2026/1-33, 2026/1-34 (+5 ta)',
  0,
  50000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Umarkhujaeva Khilola Sirojiddinovna English for E-... (5 nusxa, 50,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umarkhujaeva Khilola Sirojiddinovna English for E-Commerce',
  'Noma'lum',
  'Ingliz tili',
  '97899430000023',
  'Zal: 1 | Javon: A | Tokcha: 23',
  TRUE,
  '2026/1-40, 2026/1-41, 2026/1-42 (+2 ta)',
  0,
  50000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ochilov X.R. Jinoyat huquqi... (1 nusxa, 60,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ochilov X.R. Jinoyat huquqi',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000024',
  'Zal: 1 | Javon: A | Tokcha: 24',
  TRUE,
  '2026/1-45',
  0,
  60000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Umatova   English pharasal verbs for self - study ... (6 nusxa, 186,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umatova   English pharasal verbs for self - study and classroom USE',
  'M.B',
  'Ingliz tili',
  '97899430000025',
  'Zal: 1 | Javon: A | Tokcha: 25',
  TRUE,
  '2026/1-46, 2026/7-22, 2026/7-23 (+3 ta)',
  0,
  186000.0
) ON CONFLICT (barcode) DO NOTHING;

-- М. Социал  психология... (24 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'М. Социал  психология',
  'Умаров Б',
  'Huquqshunoslik',
  '97899430000026',
  'Zal: 1 | Javon: A | Tokcha: 26',
  TRUE,
  '2026/1-47, 2026/1-48, 2026/1-49 (+21 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Maktabgacha ta`limda badiiy matn bilan ishlash met... (24 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Maktabgacha ta`limda badiiy matn bilan ishlash metodikasi',
  'Husanboyeva Q',
  'Huquqshunoslik',
  '97899430000027',
  'Zal: 1 | Javon: A | Tokcha: 27',
  TRUE,
  '2026/1-71, 2026/1-72, 2026/1-73 (+21 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- M. Pyhton kutubxonalari... (22 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'M. Pyhton kutubxonalari',
  'Aripov M',
  'Huquqshunoslik',
  '97899430000028',
  'Zal: 1 | Javon: A | Tokcha: 28',
  TRUE,
  '2026/1-95, 2026/1-96, 2026/1-97 (+19 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- T., Raximova M. A. Web dasturlash... (34 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'T., Raximova M. A. Web dasturlash',
  'Maxarov T.A., Maxarov Q',
  'Axborot texnologiyalari',
  '97899430000029',
  'Zal: 1 | Javon: A | Tokcha: 29',
  TRUE,
  '2026/1-117, 2026/1-118, 2026/1-119 (+31 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Шарафутдинова Хадича  Психологик тренинг... (25 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Шарафутдинова Хадича  Психологик тренинг',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000030',
  'Zal: 1 | Javon: A | Tokcha: 30',
  TRUE,
  '2026/1-151, 2026/1-152, 2026/1-153 (+22 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- F. C++ tilida dasturlash bo`yicha masalalar to`pla... (38 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'F. C++ tilida dasturlash bo`yicha masalalar to`plami',
  'Madraximov Sh',
  'Axborot texnologiyalari',
  '97899430000031',
  'Zal: 1 | Javon: A | Tokcha: 31',
  TRUE,
  '2026/1-176, 2026/1-177, 2026/1-178 (+35 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Mansur Eshov, Dildora Yusupova  Boshqaruv tafakkur... (8 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mansur Eshov, Dildora Yusupova  Boshqaruv tafakkuri evolutsiyasi',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000032',
  'Zal: 1 | Javon: A | Tokcha: 32',
  TRUE,
  '2026/1-214, 2026/1-215, 2026/1-216 (+5 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Tili o`rganilayotgan mamlakatlar adabiyoti... (12 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tili o`rganilayotgan mamlakatlar adabiyoti',
  'Raximova Xilola Q',
  'Ona tili va adabiyot',
  '97899430000033',
  'Zal: 1 | Javon: A | Tokcha: 33',
  TRUE,
  '2026/1-220, 2026/1-221, 2026/1-222 (+9 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Business law : textbook... (5 nusxa, 66,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Business law : textbook',
  'Tadjibaeva M',
  'Huquqshunoslik',
  '97899430000034',
  'Zal: 1 | Javon: A | Tokcha: 34',
  TRUE,
  '2026/2-1, 2026/2-2, 2026/2-3 (+2 ta)',
  0,
  66600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Qiyosiy konstitutsiyaviy huquq : darslik... (55 nusxa, 109,850 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Qiyosiy konstitutsiyaviy huquq : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000035',
  'Zal: 1 | Javon: A | Tokcha: 35',
  TRUE,
  '2026/2-6, 2026/2-7, 2026/2-8 (+52 ta)',
  978-9910-554-07-0,
  109850.0
) ON CONFLICT (barcode) DO NOTHING;

-- Konstitutsiyaviy huquq : darslik... (5 nusxa, 177,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Konstitutsiyaviy huquq : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000036',
  'Zal: 1 | Javon: A | Tokcha: 36',
  TRUE,
  '2026/2-11, 2026/2-12, 2026/2-13 (+2 ta)',
  0,
  177000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Mehnat huquqi (umumiy qism) testlar to''plami : o'... (5 nusxa, 43,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mehnat huquqi (umumiy qism) testlar to''plami : o''quv qo''llanma',
  'Raximov M.A',
  'Huquqshunoslik',
  '97899430000037',
  'Zal: 1 | Javon: A | Tokcha: 37',
  TRUE,
  '2026/2-16, 2026/2-17, 2026/2-18 (+2 ta)',
  0,
  43500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Giyohvandlik vositalari bilan bog''liq jinoyatlarn... (5 nusxa, 12,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Giyohvandlik vositalari bilan bog''liq jinoyatlarni tergov qilish : o''quv qo''llanma',
  'Baratov A.Sh',
  'Huquqshunoslik',
  '97899430000038',
  'Zal: 1 | Javon: A | Tokcha: 38',
  TRUE,
  '2026/2-21, 2026/2-22, 2026/2-23 (+2 ta)',
  0,
  12300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fuqarolik jamiyati : o''quv qo''llanma... (5 nusxa, 105,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fuqarolik jamiyati : o''quv qo''llanma',
  'Kenjayev A',
  'Huquqshunoslik',
  '97899430000039',
  'Zal: 1 | Javon: A | Tokcha: 39',
  TRUE,
  '2026/2-26, 2026/2-27, 2026/2-28 (+2 ta)',
  0,
  105000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Shaxsga qarshi jinoyatlar : o''quv qo''llanma... (54 nusxa, 77,350 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Shaxsga qarshi jinoyatlar : o''quv qo''llanma',
  'Otajonov A.A',
  'Huquqshunoslik',
  '97899430000040',
  'Zal: 1 | Javon: A | Tokcha: 40',
  TRUE,
  '2026/2-31, 2026/2-32, 2026/2-33 (+51 ta)',
  978-9910-741-91-3,
  77350.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jinoyatlarni kvalifikatsiya qilish muammolari (max... (5 nusxa, 135,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jinoyatlarni kvalifikatsiya qilish muammolari (maxsus qism) : darslik',
  'Salayev N.S',
  'Huquqshunoslik',
  '97899430000041',
  'Zal: 1 | Javon: A | Tokcha: 41',
  TRUE,
  '2026/2-35, 2026/2-36, 2026/2-37 (+2 ta)',
  0,
  135500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Введение в гражданское право : учебник... (5 nusxa, 29,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Введение в гражданское право : учебник',
  'Иноятова С.Ф',
  'Huquqshunoslik',
  '97899430000042',
  'Zal: 1 | Javon: A | Tokcha: 42',
  TRUE,
  '2026/2-40, 2026/2-41, 2026/2-42 (+2 ta)',
  0,
  29500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Введение в гражданское право : учебник... (55 nusxa, 65,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Введение в гражданское право : учебник',
  'Караходжаева Д.М',
  'Huquqshunoslik',
  '97899430000043',
  'Zal: 1 | Javon: A | Tokcha: 43',
  TRUE,
  '2026/2-45, 2026/2-46, 2026/2-47 (+52 ta)',
  978-9910-788-40-6,
  65600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Юлдашев, А. Рахманов Исламское право учебник... (4 nusxa, 90,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Юлдашев, А. Рахманов Исламское право учебник',
  'Г',
  'Huquqshunoslik',
  '97899430000044',
  'Zal: 1 | Javon: A | Tokcha: 44',
  TRUE,
  '2026/2-50, 2026/2-51, 2026/2-52 (+1 ta)',
  0,
  90000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Юлдашев, А. Рахманов Исламское право учебник учебн... (1 nusxa, 90,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Юлдашев, А. Рахманов Исламское право учебник учебник',
  'Г',
  'Huquqshunoslik',
  '97899430000045',
  'Zal: 1 | Javon: A | Tokcha: 45',
  TRUE,
  '2026/2-54',
  0,
  90000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ш. Шарахметова, Л. М. Бурханова, К. Д. Савицкая  С... (5 nusxa, 111,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ш. Шарахметова, Л. М. Бурханова, К. Д. Савицкая  Семейное право  учебник',
  'У',
  'Huquqshunoslik',
  '97899430000046',
  'Zal: 1 | Javon: A | Tokcha: 46',
  TRUE,
  '2026/2-55, 2026/2-56, 2026/2-57 (+2 ta)',
  0,
  111000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Коллектив авторов  Семейное право  учебник... (5 nusxa, 31,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Коллектив авторов  Семейное право  учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000047',
  'Zal: 1 | Javon: A | Tokcha: 47',
  TRUE,
  '2026/2-60, 2026/2-61, 2026/2-62 (+2 ta)',
  0,
  31000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Mualiflar jamoasi  Iqtisodiy protsessual  huquq da... (5 nusxa, 153,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mualiflar jamoasi  Iqtisodiy protsessual  huquq darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000048',
  'Zal: 1 | Javon: A | Tokcha: 48',
  TRUE,
  '2026/2-65, 2026/2-66, 2026/2-67 (+2 ta)',
  0,
  153000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Mualiflar jamoasi  Xalqaro ommaviy huquq darslik... (5 nusxa, 263,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mualiflar jamoasi  Xalqaro ommaviy huquq darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000049',
  'Zal: 1 | Javon: A | Tokcha: 49',
  TRUE,
  '2026/2-70, 2026/2-71, 2026/2-72 (+2 ta)',
  0,
  263300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Коллектив авторов Уголовнопроцессуальное право (уг... (5 nusxa, 233,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Коллектив авторов Уголовнопроцессуальное право (уголовный процесс) учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000050',
  'Zal: 1 | Javon: A | Tokcha: 50',
  TRUE,
  '2026/2-75, 2026/2-76, 2026/2-77 (+2 ta)',
  0,
  233000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Гражданское право Часть I : учебник... (5 nusxa, 49,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Гражданское право Часть I : учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000051',
  'Zal: 1 | Javon: A | Tokcha: 51',
  TRUE,
  '2026/2-80, 2026/2-81, 2026/2-82 (+2 ta)',
  0,
  49000.0
) ON CONFLICT (barcode) DO NOTHING;

-- J. Gaziyev, A.A. Axrorov Ma''muriy huquq. O`quv qo... (5 nusxa, 99,400 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'J. Gaziyev, A.A. Axrorov Ma''muriy huquq. O`quv qo`llanma',
  'K',
  'Huquqshunoslik',
  '97899430000052',
  'Zal: 1 | Javon: A | Tokcha: 52',
  TRUE,
  '2026/2-85, 2026/2-86, 2026/2-87 (+2 ta)',
  0,
  99400.0
) ON CONFLICT (barcode) DO NOTHING;

-- T. Berdiyarov, D.Y. Xabibullayev Iqtisodiy  protse... (5 nusxa, 58,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'T. Berdiyarov, D.Y. Xabibullayev Iqtisodiy  protsessual huquq O`quv qo`llanma',
  'R',
  'Huquqshunoslik',
  '97899430000053',
  'Zal: 1 | Javon: A | Tokcha: 53',
  TRUE,
  '2026/2-90, 2026/2-91, 2026/2-92 (+2 ta)',
  0,
  58500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ченг Конкурентное право в развивающихся странах  у... (5 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ченг Конкурентное право в развивающихся странах  учебник',
  'Toмaс K',
  'Huquqshunoslik',
  '97899430000054',
  'Zal: 1 | Javon: A | Tokcha: 54',
  TRUE,
  '2026/2-95, 2026/2-96, 2026/2-97 (+2 ta)',
  0,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- A. Abdurashidov, Sh. X. Mamataliyeva Jinoyat prots... (5 nusxa, 95,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A. Abdurashidov, Sh. X. Mamataliyeva Jinoyat protssesida amaliy ko`nikmalarni rivojlantirish bo`yicha klinil seminarlar. O`quv qo`llanam',
  'A',
  'Huquqshunoslik',
  '97899430000055',
  'Zal: 1 | Javon: A | Tokcha: 55',
  TRUE,
  '2026/3-1, 2026/3-2, 2026/3-3 (+2 ta)',
  0,
  95000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jinoyat protsessida dalillar va isbot qolish : o''... (5 nusxa, 23,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jinoyat protsessida dalillar va isbot qolish : o''quv qo''llanma',
  'Maxmudov S',
  'Huquqshunoslik',
  '97899430000056',
  'Zal: 1 | Javon: A | Tokcha: 56',
  TRUE,
  '2026/3-6, 2026/3-7, 2026/3-8 (+2 ta)',
  0,
  23300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Inson huquqlari : darslik... (5 nusxa, 131,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Inson huquqlari : darslik',
  'Yuldasheva G',
  'Huquqshunoslik',
  '97899430000057',
  'Zal: 1 | Javon: A | Tokcha: 57',
  TRUE,
  '2026/3-11, 2026/3-12, 2026/3-13 (+2 ta)',
  0,
  131800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xalqaro moliya va bank huquqi : darslik... (5 nusxa, 14,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xalqaro moliya va bank huquqi : darslik',
  'Davlyatov V.X',
  'Huquqshunoslik',
  '97899430000058',
  'Zal: 1 | Javon: A | Tokcha: 58',
  TRUE,
  '2026/3-16, 2026/3-17, 2026/3-18 (+2 ta)',
  0,
  14000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Mulk huquqi va ashyoviy huquqlar (milliy va xoriji... (5 nusxa, 24,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mulk huquqi va ashyoviy huquqlar (milliy va xorijiy tajriba asosida) : o''quv qo''llanma',
  'Asadov Sh.F',
  'Huquqshunoslik',
  '97899430000059',
  'Zal: 1 | Javon: A | Tokcha: 59',
  TRUE,
  '2026/3-21, 2026/3-22, 2026/3-23 (+2 ta)',
  0,
  24000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ekologiya huquqi (umumiy qism) : o''quv qo''llanma... (5 nusxa, 22,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ekologiya huquqi (umumiy qism) : o''quv qo''llanma',
  'Narzullayev O.X',
  'Huquqshunoslik',
  '97899430000060',
  'Zal: 1 | Javon: A | Tokcha: 60',
  TRUE,
  '2026/3-26, 2026/3-27, 2026/3-28 (+2 ta)',
  0,
  22700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Menejment, iqtisodiyot va ijtimoiy siyosat : darsl... (5 nusxa, 36,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Menejment, iqtisodiyot va ijtimoiy siyosat : darslik',
  'Tuxtasinov N.I',
  'Jahon iqtisodiyoti',
  '97899430000061',
  'Zal: 1 | Javon: A | Tokcha: 61',
  TRUE,
  '2026/3-31, 2026/3-32, 2026/3-33 (+2 ta)',
  0,
  36800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xalqaro migratsiya huquqi : o''quv qo''llanma... (55 nusxa, 40,750 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xalqaro migratsiya huquqi : o''quv qo''llanma',
  'Rasulov J',
  'Huquqshunoslik',
  '97899430000062',
  'Zal: 1 | Javon: A | Tokcha: 62',
  TRUE,
  '2026/3-36, 2026/3-37, 2026/3-38 (+52 ta)',
  978-9910-554-650,
  40750.0
) ON CONFLICT (barcode) DO NOTHING;

-- Kiberjinoyatchilik : o''quv qo''llanma... (5 nusxa, 51,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kiberjinoyatchilik : o''quv qo''llanma',
  'Niyozova S.S',
  'Axborot texnologiyalari',
  '97899430000063',
  'Zal: 1 | Javon: A | Tokcha: 63',
  TRUE,
  '2026/3-41, 2026/3-42, 2026/3-43 (+2 ta)',
  0,
  51000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Oila huquqi : o''quv qo''llanma... (5 nusxa, 17,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Oila huquqi : o''quv qo''llanma',
  'Babajanova D.I',
  'Huquqshunoslik',
  '97899430000064',
  'Zal: 1 | Javon: A | Tokcha: 64',
  TRUE,
  '2026/3-46, 2026/3-47, 2026/3-48 (+2 ta)',
  0,
  17000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Pirmatov O.Sh. Notariat : darslik... (5 nusxa, 27,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Pirmatov O.Sh. Notariat : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000065',
  'Zal: 1 | Javon: A | Tokcha: 65',
  TRUE,
  '2026/3-51, 2026/3-52, 2026/3-53 (+2 ta)',
  0,
  27600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xalqaro ekologiya huquqi fanidan amaliy kazuslar t... (5 nusxa, 51,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xalqaro ekologiya huquqi fanidan amaliy kazuslar to''plami : o''quv qo''llanma',
  'Nishonov A.U',
  'Huquqshunoslik',
  '97899430000066',
  'Zal: 1 | Javon: A | Tokcha: 66',
  TRUE,
  '2026/3-56, 2026/3-57, 2026/3-58 (+2 ta)',
  0,
  51000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Davlat va huquq nazariyasi modulidan praktikum : o... (5 nusxa, 27,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Davlat va huquq nazariyasi modulidan praktikum : o''quv-uslubiy qo''llanma',
  'Hayitov Sh.R',
  'Huquqshunoslik',
  '97899430000067',
  'Zal: 1 | Javon: A | Tokcha: 67',
  TRUE,
  '2026/3-61, 2026/3-62, 2026/3-63 (+2 ta)',
  0,
  27000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fuqarolik protsessual huquqi : o''quv qo''llanma... (5 nusxa, 15,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fuqarolik protsessual huquqi : o''quv qo''llanma',
  'Esanova Z.N',
  'Huquqshunoslik',
  '97899430000068',
  'Zal: 1 | Javon: A | Tokcha: 68',
  TRUE,
  '2026/3-66, 2026/3-67, 2026/3-68 (+2 ta)',
  0,
  15000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Iste''molchilarning huquqlarini internet tarmog''i... (5 nusxa, 24,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Iste''molchilarning huquqlarini internet tarmog''ida himoya qilish : o''quv qo''llanma',
  'Babayev Dj.I',
  'Huquqshunoslik',
  '97899430000069',
  'Zal: 1 | Javon: A | Tokcha: 69',
  TRUE,
  '2026/3-71, 2026/3-72, 2026/3-73 (+2 ta)',
  0,
  24000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jinoiy javobgarlikdan va jazodan ozod qilish : o''... (5 nusxa, 22,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jinoiy javobgarlikdan va jazodan ozod qilish : o''quv qo''llanma',
  'Altiyev R.S',
  'Huquqshunoslik',
  '97899430000070',
  'Zal: 1 | Javon: A | Tokcha: 70',
  TRUE,
  '2026/3-76, 2026/3-77, 2026/3-78 (+2 ta)',
  0,
  22200.0
) ON CONFLICT (barcode) DO NOTHING;

-- М.  Гражданское право :  учебное пособие        ( ... (5 nusxa, 49,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'М.  Гражданское право :  учебное пособие        ( общая часть)',
  'Бурханова Л',
  'Huquqshunoslik',
  '97899430000071',
  'Zal: 1 | Javon: A | Tokcha: 71',
  TRUE,
  '2026/3-81, 2026/3-82, 2026/3-83 (+2 ta)',
  0,
  49000.0
) ON CONFLICT (barcode) DO NOTHING;

-- С Гулямов Киберправо : учебник... (5 nusxa, 121,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'С Гулямов Киберправо : учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000072',
  'Zal: 1 | Javon: A | Tokcha: 72',
  TRUE,
  '2026/3-86, 2026/3-87, 2026/3-88 (+2 ta)',
  0,
  121200.0
) ON CONFLICT (barcode) DO NOTHING;

-- М.  Бурханова , У.Ш.  Шарахметова, Э. Х. Эгамберди... (1 nusxa, 63,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'М.  Бурханова , У.Ш.  Шарахметова, Э. Х. Эгамбердиева  Наследственное и семейное право : учебник',
  'Л',
  'Huquqshunoslik',
  '97899430000073',
  'Zal: 1 | Javon: A | Tokcha: 73',
  TRUE,
  '2026/3-91',
  0,
  63000.0
) ON CONFLICT (barcode) DO NOTHING;

-- М.  Бурханова , У.Ш.  Шарахметова, Э. Х. Эгамберди... (4 nusxa, 63,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'М.  Бурханова , У.Ш.  Шарахметова, Э. Х. Эгамбердиева  Наследственное и семейное право  : учебник',
  'Л',
  'Huquqshunoslik',
  '97899430000074',
  'Zal: 1 | Javon: A | Tokcha: 74',
  TRUE,
  '2026/3-92, 2026/3-93, 2026/3-94 (+1 ta)',
  0,
  63000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Davlat tilida ish yuritish / Akademik yozuv : dars... (5 nusxa, 25,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Davlat tilida ish yuritish / Akademik yozuv : darslik',
  'Ziyamuxamedova Sh',
  'Huquqshunoslik',
  '97899430000075',
  'Zal: 1 | Javon: A | Tokcha: 75',
  TRUE,
  '2026/3-96, 2026/3-97, 2026/3-98 (+2 ta)',
  0,
  25000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Davlat va huquq nazariyasi : darslik... (5 nusxa, 82,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Davlat va huquq nazariyasi : darslik',
  'Saydullayev Sh.A',
  'Huquqshunoslik',
  '97899430000076',
  'Zal: 1 | Javon: A | Tokcha: 76',
  TRUE,
  '2026/3-101, 2026/3-102, 2026/3-103 (+2 ta)',
  0,
  82000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Huquqiy ko''nikmalar va metodologiya : darslik... (5 nusxa, 51,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Huquqiy ko''nikmalar va metodologiya : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000077',
  'Zal: 1 | Javon: A | Tokcha: 77',
  TRUE,
  '2026/3-106, 2026/3-107, 2026/3-108 (+2 ta)',
  0,
  51300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Beznes huquqi : o''quv qo''llanma... (5 nusxa, 14,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Beznes huquqi : o''quv qo''llanma',
  'Tadjibayeva M.R',
  'Huquqshunoslik',
  '97899430000078',
  'Zal: 1 | Javon: A | Tokcha: 78',
  TRUE,
  '2026/3-111, 2026/3-112, 2026/3-113 (+2 ta)',
  0,
  14000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fuqarolik huquqiga kirish : o''quv qo''llanma... (5 nusxa, 22,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fuqarolik huquqiga kirish : o''quv qo''llanma',
  'Yuldashev J.I',
  'Huquqshunoslik',
  '97899430000079',
  'Zal: 1 | Javon: A | Tokcha: 79',
  TRUE,
  '2026/3-116, 2026/3-117, 2026/3-118 (+2 ta)',
  0,
  22500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Oila huquqi (savol-javoblar, kazuslar to''plami) :... (5 nusxa, 28,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Oila huquqi (savol-javoblar, kazuslar to''plami) : o''quv qo''llanma',
  'Topildiyev B',
  'Huquqshunoslik',
  '97899430000080',
  'Zal: 1 | Javon: A | Tokcha: 80',
  TRUE,
  '2026/3-121, 2026/3-122, 2026/3-123 (+2 ta)',
  0,
  28500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Гражданское право (общая часть) : учебное пособие... (5 nusxa, 11,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Гражданское право (общая часть) : учебное пособие',
  'Мусаев Э.Т',
  'Huquqshunoslik',
  '97899430000081',
  'Zal: 1 | Javon: A | Tokcha: 81',
  TRUE,
  '2026/3-126, 2026/3-127, 2026/3-128 (+2 ta)',
  0,
  11000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Huquqiy ko''nikmalar va metodologiyasi : o''quv qo... (5 nusxa, 15,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Huquqiy ko''nikmalar va metodologiyasi : o''quv qo''llanma',
  'Xusainova F.T',
  'Huquqshunoslik',
  '97899430000082',
  'Zal: 1 | Javon: A | Tokcha: 82',
  TRUE,
  '2026/3-131, 2026/3-132, 2026/3-133 (+2 ta)',
  0,
  15300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Конституционный контроль и конституционное судопро... (5 nusxa, 18,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Конституционный контроль и конституционное судопроизводство : учебное пособие',
  'Караходжаева О.Р',
  'Huquqshunoslik',
  '97899430000083',
  'Zal: 1 | Javon: A | Tokcha: 83',
  TRUE,
  '2026/3-136, 2026/3-137, 2026/3-138 (+2 ta)',
  0,
  18000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Экономическое процессуальное право Республики Узбе... (3 nusxa, 71,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Экономическое процессуальное право Республики Узбекистан. Общая часть Т.1 : учебник',
  'Ибратова Ф.Б',
  'Huquqshunoslik',
  '97899430000084',
  'Zal: 1 | Javon: A | Tokcha: 84',
  TRUE,
  '2026/3-141, 2026/3-142, 2026/3-143',
  0,
  71200.0
) ON CONFLICT (barcode) DO NOTHING;

-- Международное уголовное право : учебник... (2 nusxa, 28,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Международное уголовное право : учебник',
  'Умарханова Д.Ш',
  'Huquqshunoslik',
  '97899430000085',
  'Zal: 1 | Javon: A | Tokcha: 85',
  TRUE,
  '2026/3-144, 2026/3-145',
  0,
  28000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fuqarolik huquqiga kirish darslik... (5 nusxa, 178,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fuqarolik huquqiga kirish darslik',
  'Oqyulov O',
  'Huquqshunoslik',
  '97899430000086',
  'Zal: 1 | Javon: A | Tokcha: 86',
  TRUE,
  '2026/3-146, 2026/3-147, 2026/3-148 (+2 ta)',
  0,
  178000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jahon tarixi (Eng yangi davr) : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jahon tarixi (Eng yangi davr) : darslik',
  'Nuriddinov E.Z',
  'Tarix',
  '97899430000087',
  'Zal: 1 | Javon: A | Tokcha: 87',
  TRUE,
  '2026/4-1, 2026/4-2, 2026/4-3 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ta''lim texnologiyalari : o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ta''lim texnologiyalari : o''quv qo''llanma',
  'Anorqulova G.M',
  'Huquqshunoslik',
  '97899430000088',
  'Zal: 1 | Javon: A | Tokcha: 88',
  TRUE,
  '2026/4-6, 2026/4-7, 2026/4-8 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Web dasturlash. HTML, CSS, JavaScript : o''quv qo'... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Web dasturlash. HTML, CSS, JavaScript : o''quv qo''llanma',
  'Maxarov T.A',
  'Axborot texnologiyalari',
  '97899430000089',
  'Zal: 1 | Javon: A | Tokcha: 89',
  TRUE,
  '2026/4-11, 2026/4-12, 2026/4-13 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Umumiy sotsiologiya : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umumiy sotsiologiya : darslik',
  'Yunusov K.A',
  'Huquqshunoslik',
  '97899430000090',
  'Zal: 1 | Javon: A | Tokcha: 90',
  TRUE,
  '2026/4-16, 2026/4-17, 2026/4-18 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Kiberxavfsizlik asoslari : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kiberxavfsizlik asoslari : darslik',
  'Ganiyev S.K',
  'Axborot texnologiyalari',
  '97899430000091',
  'Zal: 1 | Javon: A | Tokcha: 91',
  TRUE,
  '2026/4-21, 2026/4-22, 2026/4-23 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Masofaviy ta''limda striming texnologiyalaridan fo... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Masofaviy ta''limda striming texnologiyalaridan foydalanish usullari : ilmiy-uslubiy qo''llanma',
  'Norimova G.A',
  'Huquqshunoslik',
  '97899430000092',
  'Zal: 1 | Javon: A | Tokcha: 92',
  TRUE,
  '2026/4-26, 2026/4-27, 2026/4-28 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Jismoniy tarbiya va sport : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jismoniy tarbiya va sport : darslik',
  'Dushabayev D.Sh',
  'Huquqshunoslik',
  '97899430000093',
  'Zal: 1 | Javon: A | Tokcha: 93',
  TRUE,
  '2026/4-31, 2026/4-32, 2026/4-33 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- 3D modellashtirish texnologiyalari : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '3D modellashtirish texnologiyalari : darslik',
  'Kurbanov S.K',
  'Huquqshunoslik',
  '97899430000094',
  'Zal: 1 | Javon: A | Tokcha: 94',
  TRUE,
  '2026/4-36, 2026/4-37, 2026/4-38 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Jahon sivilizatsiyalari tarixi : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jahon sivilizatsiyalari tarixi : darslik',
  'Urakov D.J',
  'Tarix',
  '97899430000095',
  'Zal: 1 | Javon: A | Tokcha: 95',
  TRUE,
  '2026/4-41, 2026/4-42, 2026/4-43 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ish yuritish analitikasi : o''quv qo''llanma... (5 nusxa, 196,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ish yuritish analitikasi : o''quv qo''llanma',
  'Otakuzieva Z.M',
  'Huquqshunoslik',
  '97899430000096',
  'Zal: 1 | Javon: A | Tokcha: 96',
  TRUE,
  '2026/4-46, 2026/4-47, 2026/4-48 (+2 ta)',
  0,
  196000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Pedagogika. Psixologiya : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Pedagogika. Psixologiya : darslik',
  'Qodirov X.O',
  'Pedagogika',
  '97899430000097',
  'Zal: 1 | Javon: A | Tokcha: 97',
  TRUE,
  '2026/4-51, 2026/4-52, 2026/4-53 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- O''zbekistonning eng yangi tarixi : o''quv qo''lla... (5 nusxa, 201,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O''zbekistonning eng yangi tarixi : o''quv qo''llanma',
  'Xomitov R',
  'Tarix',
  '97899430000098',
  'Zal: 1 | Javon: A | Tokcha: 98',
  TRUE,
  '2026/4-56, 2026/4-57, 2026/4-58 (+2 ta)',
  0,
  201600.0
) ON CONFLICT (barcode) DO NOTHING;

-- English for computer engineering professionals... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for computer engineering professionals',
  'Razzokova G.R',
  'Axborot texnologiyalari',
  '97899430000099',
  'Zal: 1 | Javon: A | Tokcha: 99',
  TRUE,
  '2026/4-61, 2026/4-62, 2026/4-63 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Boshlang''ich sinflarda  ona tili o''qitish metodi... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Boshlang''ich sinflarda  ona tili o''qitish metodikasi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000100',
  'Zal: 1 | Javon: A | Tokcha: 100',
  TRUE,
  '2026/4-66, 2026/4-67, 2026/4-68 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- English for computers : o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for computers : o''quv qo''llanma',
  'Xujaniyazova G.Yu',
  'Axborot texnologiyalari',
  '97899430000101',
  'Zal: 1 | Javon: A | Tokcha: 101',
  TRUE,
  '2026/4-71, 2026/4-72, 2026/4-73 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ijtimoiy pedagogika : o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ijtimoiy pedagogika : o''quv qo''llanma',
  'Isayeva G.P',
  'Pedagogika',
  '97899430000102',
  'Zal: 1 | Javon: A | Tokcha: 102',
  TRUE,
  '2026/4-76, 2026/4-77, 2026/4-78 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Badelbayeva Yu.O.        English... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Badelbayeva Yu.O.        English',
  'Noma'lum',
  'Ingliz tili',
  '97899430000103',
  'Zal: 1 | Javon: A | Tokcha: 103',
  TRUE,
  '2026/4-81, 2026/4-82, 2026/4-83 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- English for digital economy... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for digital economy',
  'Muxitdinova M.R',
  'Ingliz tili',
  '97899430000104',
  'Zal: 1 | Javon: A | Tokcha: 104',
  TRUE,
  '2026/4-86, 2026/4-87, 2026/4-88 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- English for computer engineering  2 qism... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for computer engineering  2 qism',
  'Razzokova G.R',
  'Axborot texnologiyalari',
  '97899430000105',
  'Zal: 1 | Javon: A | Tokcha: 105',
  TRUE,
  '2026/4-91, 2026/4-92, 2026/4-93 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Boshlang''ich ta''lim pedagogikasi : o''quv qo''ll... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Boshlang''ich ta''lim pedagogikasi : o''quv qo''llanma',
  'Avliyaqulov T.X',
  'Pedagogika',
  '97899430000106',
  'Zal: 1 | Javon: A | Tokcha: 106',
  TRUE,
  '2026/4-96, 2026/4-97, 2026/4-98 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- C++. Obyektga yo''naltirilgan dasturlash : o''quv ... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C++. Obyektga yo''naltirilgan dasturlash : o''quv qo''llanma',
  'Madraximov Sh.F',
  'Axborot texnologiyalari',
  '97899430000107',
  'Zal: 1 | Javon: A | Tokcha: 107',
  TRUE,
  '2026/5-1, 2026/5-2, 2026/5-3 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- База данных : учебник... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'База данных : учебник',
  'Хужакулов Т.А',
  'Huquqshunoslik',
  '97899430000108',
  'Zal: 1 | Javon: A | Tokcha: 108',
  TRUE,
  '2026/5-6, 2026/5-7, 2026/5-8 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Философия : учебное пособие... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Философия : учебное пособие',
  'Кенжаев Ш',
  'Huquqshunoslik',
  '97899430000109',
  'Zal: 1 | Javon: A | Tokcha: 109',
  TRUE,
  '2026/5-11, 2026/5-12, 2026/5-13 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Экология ҳуқуқи : дарслик... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Экология ҳуқуқи : дарслик',
  'Нигматов А',
  'Huquqshunoslik',
  '97899430000110',
  'Zal: 1 | Javon: A | Tokcha: 110',
  TRUE,
  '2026/5-16, 2026/5-17, 2026/5-18 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Communicative english. Kommunikativ ingliz tili : ... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Communicative english. Kommunikativ ingliz tili : o''quv-uslubiy qo''llanma',
  'Eshchanov M.U',
  'Ingliz tili',
  '97899430000111',
  'Zal: 1 | Javon: A | Tokcha: 111',
  TRUE,
  '2026/5-21, 2026/5-22, 2026/5-23 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Intellektual axborot texnologiyalari : o''quv qo''... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Intellektual axborot texnologiyalari : o''quv qo''llanma',
  'Kadirov M.M',
  'Huquqshunoslik',
  '97899430000112',
  'Zal: 1 | Javon: A | Tokcha: 112',
  TRUE,
  '2026/5-26, 2026/5-27, 2026/5-28 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- English for it students... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for it students',
  'Saidvaliyeva D.R',
  'Ingliz tili',
  '97899430000113',
  'Zal: 1 | Javon: A | Tokcha: 113',
  TRUE,
  '2026/5-31, 2026/5-32, 2026/5-33 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Umumiy pedagogika : o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umumiy pedagogika : o''quv qo''llanma',
  'Maxammatova M.J',
  'Pedagogika',
  '97899430000114',
  'Zal: 1 | Javon: A | Tokcha: 114',
  TRUE,
  '2026/5-36, 2026/5-37, 2026/5-38 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Jahon tarixi. Eng yangi davr (1946-2021-yillar) : ... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jahon tarixi. Eng yangi davr (1946-2021-yillar) : o''quv qo''llanma',
  'Nuriddinov E',
  'Tarix',
  '97899430000115',
  'Zal: 1 | Javon: A | Tokcha: 115',
  TRUE,
  '2026/5-41, 2026/5-42, 2026/5-43 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Boshlang''ich ta''lim fanlari nazariyasi (matemati... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Boshlang''ich ta''lim fanlari nazariyasi (matematika) : darslik',
  'Zokirov F.M',
  'Matematika',
  '97899430000116',
  'Zal: 1 | Javon: A | Tokcha: 116',
  TRUE,
  '2026/5-46, 2026/5-47, 2026/5-48 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Pedagogika nazariyasi va tarixi : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Pedagogika nazariyasi va tarixi : darslik',
  'Egamberdiyeva F',
  'Pedagogika',
  '97899430000117',
  'Zal: 1 | Javon: A | Tokcha: 117',
  TRUE,
  '2026/5-51, 2026/5-52, 2026/5-53 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- C++ tilida dasturlash bo''yicha masalalar to''plam... (5 nusxa, 178,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C++ tilida dasturlash bo''yicha masalalar to''plami : o''quv qo''llanma',
  'Madraximov Sh.F',
  'Axborot texnologiyalari',
  '97899430000118',
  'Zal: 1 | Javon: A | Tokcha: 118',
  TRUE,
  '2026/5-56, 2026/5-57, 2026/5-58 (+2 ta)',
  0,
  178000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Boshlang''ich ta''limda tarbiya fani : o''quv qo''... (5 nusxa, 175,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Boshlang''ich ta''limda tarbiya fani : o''quv qo''llanma',
  'Mamadjanova D.B',
  'Huquqshunoslik',
  '97899430000119',
  'Zal: 1 | Javon: A | Tokcha: 119',
  TRUE,
  '2026/5-61, 2026/5-62, 2026/5-63 (+2 ta)',
  0,
  175000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Kompyuter tarmoqlari: o`quv qo`llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kompyuter tarmoqlari: o`quv qo`llanma',
  'Sotvoldiyev D.M',
  'Axborot texnologiyalari',
  '97899430000120',
  'Zal: 1 | Javon: A | Tokcha: 120',
  TRUE,
  '2026/5-66, 2026/5-67, 2026/5-68 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Maktabgacha oligofrenopedagogika: o`quv qo`llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Maktabgacha oligofrenopedagogika: o`quv qo`llanma',
  'Nurkeldiyeva D.A',
  'Pedagogika',
  '97899430000121',
  'Zal: 1 | Javon: A | Tokcha: 121',
  TRUE,
  '2026/5-71, 2026/5-72, 2026/5-73 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Boshlang`ich ta`limda bolalar adabiyoti: o`quv qo`... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Boshlang`ich ta`limda bolalar adabiyoti: o`quv qo`llanma',
  'Juraxanova S.A',
  'Ona tili va adabiyot',
  '97899430000122',
  'Zal: 1 | Javon: A | Tokcha: 122',
  TRUE,
  '2026/5-76, 2026/5-77, 2026/5-78 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Туленова Г.Ж. Философия: Учебник... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Туленова Г.Ж. Философия: Учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000123',
  'Zal: 1 | Javon: A | Tokcha: 123',
  TRUE,
  '2026/5-81, 2026/5-82, 2026/5-83 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Inson Falsafasi: Darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Inson Falsafasi: Darslik',
  'Shermuxamedova N',
  'Falsafa',
  '97899430000124',
  'Zal: 1 | Javon: A | Tokcha: 124',
  TRUE,
  '2026/5-86, 2026/5-87, 2026/5-88 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- 3D texnologiyalar: o`quv qo`llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '3D texnologiyalar: o`quv qo`llanma',
  'Ganiyev A.A',
  'Huquqshunoslik',
  '97899430000125',
  'Zal: 1 | Javon: A | Tokcha: 125',
  TRUE,
  '2026/5-91, 2026/5-92, 2026/5-93 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Amaliy elektronika: o`quv qo`llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Amaliy elektronika: o`quv qo`llanma',
  'Turdiyev U.Sh',
  'Huquqshunoslik',
  '97899430000126',
  'Zal: 1 | Javon: A | Tokcha: 126',
  TRUE,
  '2026/5-96, 2026/5-97, 2026/5-98 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Шарипов Д.Кю WEB - Дизайн: Учебное пособие... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Шарипов Д.Кю WEB - Дизайн: Учебное пособие',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000127',
  'Zal: 1 | Javon: A | Tokcha: 127',
  TRUE,
  '2026/6-1, 2026/6-2, 2026/6-3 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Nanotexnalogiylar asoslari: o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nanotexnalogiylar asoslari: o''quv qo''llanma',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000128',
  'Zal: 1 | Javon: A | Tokcha: 128',
  TRUE,
  '2026/6-6, 2026/6-7, 2026/6-8 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ekologiya  asoslari: Darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ekologiya  asoslari: Darslik',
  'Nigmatov A',
  'Huquqshunoslik',
  '97899430000129',
  'Zal: 1 | Javon: A | Tokcha: 129',
  TRUE,
  '2026/6-11, 2026/6-12, 2026/6-13 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Umarkhujaeva Khilola Sirojiddinovna English for E-... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umarkhujaeva Khilola Sirojiddinovna English for E-Commerce: o''quv qo''llanma',
  'Noma'lum',
  'Ingliz tili',
  '97899430000130',
  'Zal: 1 | Javon: A | Tokcha: 130',
  TRUE,
  '2026/6-16, 2026/6-17, 2026/6-18 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Falsafaga kirish: Darslik... (5 nusxa, 201,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Falsafaga kirish: Darslik',
  'Shermuxamedova N.A',
  'Falsafa',
  '97899430000131',
  'Zal: 1 | Javon: A | Tokcha: 131',
  TRUE,
  '2026/6-21, 2026/6-22, 2026/6-23 (+2 ta)',
  0,
  201600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Allamuratov Z. J. Raximov M.F. Sun`iy yo`ldosh tas... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Allamuratov Z. J. Raximov M.F. Sun`iy yo`ldosh tasvirlarga ishlov berish',
  'Kuchkarov T.A',
  'Huquqshunoslik',
  '97899430000132',
  'Zal: 1 | Javon: A | Tokcha: 132',
  TRUE,
  '2026/6-26, 2026/6-27, 2026/6-28 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- В. Турғунова Н. А. Основы дефектологии... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'В. Турғунова Н. А. Основы дефектологии',
  'Плиева Р',
  'Huquqshunoslik',
  '97899430000133',
  'Zal: 1 | Javon: A | Tokcha: 133',
  TRUE,
  '2026/6-31, 2026/6-32, 2026/6-33 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- А.  Усманова М. Ш.  Пахриддинова С. Культура речи... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'А.  Усманова М. Ш.  Пахриддинова С. Культура речи',
  'Халиков А',
  'Huquqshunoslik',
  '97899430000134',
  'Zal: 1 | Javon: A | Tokcha: 134',
  TRUE,
  '2026/6-36, 2026/6-37, 2026/6-38 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Kenjaboyev A. E. Kasbiy pedagogika... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kenjaboyev A. E. Kasbiy pedagogika',
  'Noma'lum',
  'Pedagogika',
  '97899430000135',
  'Zal: 1 | Javon: A | Tokcha: 135',
  TRUE,
  '2026/6-41, 2026/6-42, 2026/6-43 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- K. kudratov, X.I. Jabborov, A.A. Temirov, X. Tuxta... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'K. kudratov, X.I. Jabborov, A.A. Temirov, X. Tuxtamatov Ma`lumotlar bazasi va axborot tizimlari',
  'K',
  'Huquqshunoslik',
  '97899430000136',
  'Zal: 1 | Javon: A | Tokcha: 136',
  TRUE,
  '2026/6-46, 2026/6-47, 2026/6-48 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- F. Madraximov Sun`iy intellekt tizimlari... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'F. Madraximov Sun`iy intellekt tizimlari',
  'Sh',
  'Huquqshunoslik',
  '97899430000137',
  'Zal: 1 | Javon: A | Tokcha: 137',
  TRUE,
  '2026/6-51, 2026/6-52, 2026/6-53 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- E. Delov Masofaviy ta`lim texnologiyalari  (o`zbek... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'E. Delov Masofaviy ta`lim texnologiyalari  (o`zbek,rus, ingliz)',
  'T',
  'Ingliz tili',
  '97899430000138',
  'Zal: 1 | Javon: A | Tokcha: 138',
  TRUE,
  '2026/6-56, 2026/6-57, 2026/6-58 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Sh. Xorijiy mamlakatlar lingvistik nazariyasi... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sh. Xorijiy mamlakatlar lingvistik nazariyasi',
  'Turayeva U',
  'Huquqshunoslik',
  '97899430000139',
  'Zal: 1 | Javon: A | Tokcha: 139',
  TRUE,
  '2026/6-61, 2026/6-62, 2026/6-63 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Kunisheva N. Geosiyosat asoslari... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kunisheva N. Geosiyosat asoslari',
  'Raxmatullayev A',
  'Huquqshunoslik',
  '97899430000140',
  'Zal: 1 | Javon: A | Tokcha: 140',
  TRUE,
  '2026/6-66, 2026/6-67, 2026/6-68 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- A. Norimova Ingliz tili darslarida innovatsion tex... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A. Norimova Ingliz tili darslarida innovatsion texnologiyalar asosida online  vebsayytlardan foydalanish',
  'G',
  'Ingliz tili',
  '97899430000141',
  'Zal: 1 | Javon: A | Tokcha: 141',
  TRUE,
  '2026/6-71, 2026/6-72, 2026/6-73 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Yo`ldoshev ,   S. Muhamedova,  O`. Sharipova, R. M... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Yo`ldoshev ,   S. Muhamedova,  O`. Sharipova, R. Majidova  Tilshunoslik asoslari',
  'I',
  'Ona tili va adabiyot',
  '97899430000142',
  'Zal: 1 | Javon: A | Tokcha: 142',
  TRUE,
  '2026/6-76, 2026/6-77, 2026/6-78 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Tolipov O`tkir Pedagogik texnologiyalar va pedagog... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tolipov O`tkir Pedagogik texnologiyalar va pedagogik mahorat: o''quv qo''llanma',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000143',
  'Zal: 1 | Javon: A | Tokcha: 143',
  TRUE,
  '2026/6-81, 2026/6-82, 2026/6-83 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Kompyuter grafikasi: o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kompyuter grafikasi: o''quv qo''llanma',
  'Nuraliyev F.M',
  'Huquqshunoslik',
  '97899430000144',
  'Zal: 1 | Javon: A | Tokcha: 144',
  TRUE,
  '2026/6-86, 2026/6-87, 2026/6-88 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Tarmoq xavfsizligi: o''quv qo''llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tarmoq xavfsizligi: o''quv qo''llanma',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000145',
  'Zal: 1 | Javon: A | Tokcha: 145',
  TRUE,
  '2026/6-91, 2026/6-92, 2026/6-93 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Методика преподавания русского языка: учебное посо... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Методика преподавания русского языка: учебное пособие',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000146',
  'Zal: 1 | Javon: A | Tokcha: 146',
  TRUE,
  '2026/6-96, 2026/6-97, 2026/6-98 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- English-Russian-Uzbek explanatory dictionary of mu... (2 nusxa, 201,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English-Russian-Uzbek explanatory dictionary of multimedia terms',
  'Safarova F.I',
  'Ingliz tili',
  '97899430000147',
  'Zal: 1 | Javon: A | Tokcha: 147',
  TRUE,
  '2026/7-1, 2026/7-2',
  0,
  201600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Badelbayeva Yu.O. English... (4 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Badelbayeva Yu.O. English',
  'Noma'lum',
  'Ingliz tili',
  '97899430000148',
  'Zal: 1 | Javon: A | Tokcha: 148',
  TRUE,
  '2026/7-3, 2026/7-4, 2026/7-5 (+1 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Оила педагогикаси: дарслик... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Оила педагогикаси: дарслик',
  'Мухсиева А',
  'Huquqshunoslik',
  '97899430000149',
  'Zal: 1 | Javon: A | Tokcha: 149',
  TRUE,
  '2026/7-7, 2026/7-8, 2026/7-9 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- S. Inklyuziv ta`lim: o`quv qo`llanma... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'S. Inklyuziv ta`lim: o`quv qo`llanma',
  'O`roqova Sh',
  'Huquqshunoslik',
  '97899430000150',
  'Zal: 1 | Javon: A | Tokcha: 150',
  TRUE,
  '2026/7-12, 2026/7-13, 2026/7-14 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Raqamli va axborot texnologiyalari... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Raqamli va axborot texnologiyalari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000151',
  'Zal: 1 | Javon: A | Tokcha: 151',
  TRUE,
  '2026/7-17, 2026/7-18, 2026/7-19 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- A. Anarova Axborot kommunikatsiya tizimlarida bizn... (5 nusxa, 177,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A. Anarova Axborot kommunikatsiya tizimlarida biznes strategiya',
  'Sh',
  'Huquqshunoslik',
  '97899430000152',
  'Zal: 1 | Javon: A | Tokcha: 152',
  TRUE,
  '2026/7-27, 2026/7-28, 2026/7-29 (+2 ta)',
  0,
  177000.0
) ON CONFLICT (barcode) DO NOTHING;

-- English for multimedia speciialits... (4 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for multimedia speciialits',
  'Safarova F.I',
  'Ingliz tili',
  '97899430000153',
  'Zal: 1 | Javon: A | Tokcha: 153',
  TRUE,
  '2026/7-32, 2026/7-33, 2026/7-34 (+1 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- A. English for specific purposes... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A. English for specific purposes',
  'Ibragimova N',
  'Ingliz tili',
  '97899430000154',
  'Zal: 1 | Javon: A | Tokcha: 154',
  TRUE,
  '2026/7-36, 2026/7-37, 2026/7-38 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- R. English for digital economy... (5 nusxa, 201,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'R. English for digital economy',
  'Muxitdinova M',
  'Ingliz tili',
  '97899430000155',
  'Zal: 1 | Javon: A | Tokcha: 155',
  TRUE,
  '2026/7-41, 2026/7-42, 2026/7-43 (+2 ta)',
  0,
  201600.0
) ON CONFLICT (barcode) DO NOTHING;

-- R. English for it students... (3 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'R. English for it students',
  'Saidaliyeva D',
  'Ingliz tili',
  '97899430000156',
  'Zal: 1 | Javon: A | Tokcha: 156',
  TRUE,
  '2026/7-46, 2026/7-47, 2026/7-48',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Raximov Dilshodjon Turdiali o`g`li Yo`l qurilish t... (4 nusxa, 338 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Raximov Dilshodjon Turdiali o`g`li Yo`l qurilish tashkilotlarining moliyaviy barqarorligini ta`minlash yo`llari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000157',
  'Zal: 1 | Javon: A | Tokcha: 157',
  TRUE,
  '2026/8-1, 2026/9-1, 2026/9-33 (+1 ta)',
  0,
  338.44
) ON CONFLICT (barcode) DO NOTHING;

-- Begmatova Shaxlo Faxriddin qizi Qimmatli qog''ozla... (3 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Begmatova Shaxlo Faxriddin qizi Qimmatli qog''ozlar bilan bog''liq operatsiyalarni soliqqa tortishni takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000158',
  'Zal: 1 | Javon: A | Tokcha: 158',
  TRUE,
  '2026/8-2, 2026/9-11, 2026/9-12',
  0,
  336.761
) ON CONFLICT (barcode) DO NOTHING;

-- Abdukayumov Abduvaxid Abduvasikovich Tijorat bankl... (3 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Abdukayumov Abduvaxid Abduvasikovich Tijorat banklarining qimmatli qog''ozlar bozoridagi operasiyalarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000159',
  'Zal: 1 | Javon: A | Tokcha: 159',
  TRUE,
  '2026/8-3, 2026/8-19, 2026/9-4',
  0,
  336.761
) ON CONFLICT (barcode) DO NOTHING;

-- Tashpulatov Giyos Toxirovich Baholovchi tashkilotl... (3 nusxa, 333 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tashpulatov Giyos Toxirovich Baholovchi tashkilotlar reytingi va renkingi metodologiyasini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000160',
  'Zal: 1 | Javon: A | Tokcha: 160',
  TRUE,
  '2026/8-4, 2026/9-3, 2026/9-36',
  0,
  332.62
) ON CONFLICT (barcode) DO NOTHING;

-- Jubanova Bayramgul Aymuratovna Tadbirkorlik sub''y... (5 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jubanova Bayramgul Aymuratovna Tadbirkorlik sub''yektlarining innovatsion loyihalarini moliyalashtirish metodologiyasini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000161',
  'Zal: 1 | Javon: A | Tokcha: 161',
  TRUE,
  '2026/8-5, 2026/9-9, 2026/9-10 (+2 ta)',
  0,
  335.7165
) ON CONFLICT (barcode) DO NOTHING;

-- Tugalov Bobur Qarshiboy o''g''li Tijorat banklari ... (5 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tugalov Bobur Qarshiboy o''g''li Tijorat banklari faoliyatidagi kredit va valyuta risklarini boshqarish amaliyotini takomillashtirish',
  'Noma'lum',
  'Tarix',
  '97899430000162',
  'Zal: 1 | Javon: A | Tokcha: 162',
  TRUE,
  '2026/8-6, 2026/9-7, 2026/9-8 (+2 ta)',
  0,
  336.713
) ON CONFLICT (barcode) DO NOTHING;

-- Irgasheva Nigora Akbarovna Tijorat banklari tomoni... (3 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Irgasheva Nigora Akbarovna Tijorat banklari tomonidan kichik biznes subyektlarini kreditlash amaliyotini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000163',
  'Zal: 1 | Javon: A | Tokcha: 163',
  TRUE,
  '2026/8-7, 2026/9-6, 2026/9-35',
  0,
  336.717
) ON CONFLICT (barcode) DO NOTHING;

-- Tohirov Muhammad Bobur Tohir o''g''li Ipoteka kred... (4 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tohirov Muhammad Bobur Tohir o''g''li Ipoteka kreditlarini davlat tomonidan qo''llab-quvvatlash yo''llari',
  'Noma'lum',
  'Tarix',
  '97899430000164',
  'Zal: 1 | Javon: A | Tokcha: 164',
  TRUE,
  '2026/8-8, 2026/9-13, 2026/9-50 (+1 ta)',
  0,
  336.717
) ON CONFLICT (barcode) DO NOTHING;

-- Djalilov Gayrat Kaxramanovich Banklarning moliyavi... (2 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Djalilov Gayrat Kaxramanovich Banklarning moliyaviybarqarorligini ta`minlashning ustuvor yo`nalishlari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000165',
  'Zal: 1 | Javon: A | Tokcha: 165',
  TRUE,
  '2026/8-9, 2026/9-2',
  0,
  336.71
) ON CONFLICT (barcode) DO NOTHING;

-- Bobojonov Xursand Qadamovich Tijorat banklarida an... (2 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Bobojonov Xursand Qadamovich Tijorat banklarida anderrayting jarayonlarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000166',
  'Zal: 1 | Javon: A | Tokcha: 166',
  TRUE,
  '2026/8-10, 2026/9-5',
  0,
  336.713
) ON CONFLICT (barcode) DO NOTHING;

-- Эргашева Фарангиз Шерзод кизи "Кординация капитала... (1 nusxa, 368 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Эргашева Фарангиз Шерзод кизи "Кординация капитала и резервов в обеспечении финансовой устойчивости страховых компаний"',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000167',
  'Zal: 1 | Javon: A | Tokcha: 167',
  TRUE,
  '2026/8-11',
  0,
  368.03
) ON CONFLICT (barcode) DO NOTHING;

-- Rabbimo Jahongir Eshboyevich Tijorat banklarida op... (2 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Rabbimo Jahongir Eshboyevich Tijorat banklarida operatsion risklarni baholash yo`llari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000168',
  'Zal: 1 | Javon: A | Tokcha: 168',
  TRUE,
  '2026/8-12, 2026/9-16',
  0,
  336.713
) ON CONFLICT (barcode) DO NOTHING;

-- Foziljonov Ibrohimjon Sotvoldixo''ja o''g''li Korx... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Foziljonov Ibrohimjon Sotvoldixo''ja o''g''li Korxonalar moliyaviy barqarorligini ta''minlashda pul oqimlarini boshqarish metodologiyasini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000169',
  'Zal: 1 | Javon: A | Tokcha: 169',
  TRUE,
  '2026/8-13',
  0,
  336.722
) ON CONFLICT (barcode) DO NOTHING;

-- Ergashev Uyg''un Jabborovich Kameral soliq nazorat... (1 nusxa, 338 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ergashev Uyg''un Jabborovich Kameral soliq nazoratini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000170',
  'Zal: 1 | Javon: A | Tokcha: 170',
  TRUE,
  '2026/8-14',
  0,
  338.22
) ON CONFLICT (barcode) DO NOTHING;

-- Umarov Jasur Tursunovich O''zbekistonda davlat xar... (1 nusxa, 338 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umarov Jasur Tursunovich O''zbekistonda davlat xaridlari tizimini tartibga solishning metodologik asoslarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000171',
  'Zal: 1 | Javon: A | Tokcha: 171',
  TRUE,
  '2026/8-15',
  0,
  338.13
) ON CONFLICT (barcode) DO NOTHING;

-- Akbarov Husniddinjon Mo''ysin o''g''li Tijorat ban... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Akbarov Husniddinjon Mo''ysin o''g''li Tijorat banklarida valyuta operatsiyalari metodologiyasini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000172',
  'Zal: 1 | Javon: A | Tokcha: 172',
  TRUE,
  '2026/8-16',
  0,
  336.77
) ON CONFLICT (barcode) DO NOTHING;

-- G''afurov Olimjon G''olib o''g''li Milliy valyuta ... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'G''afurov Olimjon G''olib o''g''li Milliy valyuta barqarorligini ta''minlashning asosiy  yo''nalishlari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000173',
  'Zal: 1 | Javon: A | Tokcha: 173',
  TRUE,
  '2026/8-17',
  0,
  336.7
) ON CONFLICT (barcode) DO NOTHING;

-- Kuziev Ravshan Ramazanovich Erkin iqtisodiy hududl... (1 nusxa, 338 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kuziev Ravshan Ramazanovich Erkin iqtisodiy hududlar faoliyatini moliyaviy vositalar orqali rivojlantirishning konseptual asoslari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000174',
  'Zal: 1 | Javon: A | Tokcha: 174',
  TRUE,
  '2026/8-18',
  0,
  338.4
) ON CONFLICT (barcode) DO NOTHING;

-- Тажибаева Кызларгул Ажиниязовна Методология оценки... (4 nusxa, 6 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Тажибаева Кызларгул Ажиниязовна Методология оценки финансового состояния предприятия и пути его улучшения',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000175',
  'Zal: 1 | Javon: A | Tokcha: 175',
  TRUE,
  '2026/8-20, 2026/9-37, 2026/9-38 (+1 ta)',
  0,
  5.52
) ON CONFLICT (barcode) DO NOTHING;

-- Юлдашева Дилара Асеналиевна Совершенствование подх... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Юлдашева Дилара Асеналиевна Совершенствование подходов оценки эффективности собственного капитала хозяйствующего субъекта',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000176',
  'Zal: 1 | Javon: A | Tokcha: 176',
  TRUE,
  '2026/8-21',
  0,
  336.647
) ON CONFLICT (barcode) DO NOTHING;

-- Пулатов Улугбек Хапизович Перспективы развития и п... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Пулатов Улугбек Хапизович Перспективы развития и повышение эффективности фондового рынка Узбекистана',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000177',
  'Zal: 1 | Javon: A | Tokcha: 177',
  TRUE,
  '2026/8-22',
  0,
  336.761
) ON CONFLICT (barcode) DO NOTHING;

-- Djumaniyazov Ikram Karimbayevich Tijorat banklarid... (4 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Djumaniyazov Ikram Karimbayevich Tijorat banklarida kredit operatsiyalarining samaradorligini ta''minlash yo''llari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000178',
  'Zal: 1 | Javon: A | Tokcha: 178',
  TRUE,
  '2026/8-23, 2026/8-26, 2026/9-40 (+1 ta)',
  0,
  336.5
) ON CONFLICT (barcode) DO NOTHING;

-- Alimov Baxtiyor Murodovich Raqamli iqqtisodiyot sh... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Alimov Baxtiyor Murodovich Raqamli iqqtisodiyot sharoitida aksiyadorlik banklari risklarni boshqarishni transformatsiya qilishni takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000179',
  'Zal: 1 | Javon: A | Tokcha: 179',
  TRUE,
  '2026/8-24',
  0,
  336.58
) ON CONFLICT (barcode) DO NOTHING;

-- Valiyev Umid Gulamovich O`zbekistonda yoshlar tadb... (2 nusxa, 335 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Valiyev Umid Gulamovich O`zbekistonda yoshlar tadbirkorligini moliyalashtirish mexanizmlarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000180',
  'Zal: 1 | Javon: A | Tokcha: 180',
  TRUE,
  '2026/8-25, 2026/9-45',
  0,
  334.72
) ON CONFLICT (barcode) DO NOTHING;

-- Ubaydullayev No''monjon Isroilovich O`zbekistonda ... (3 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ubaydullayev No''monjon Isroilovich O`zbekistonda yashil iqtisodiyotni rivojlantirishda fiksal siyosatdan foydalanish yo`nalishlari',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000181',
  'Zal: 1 | Javon: A | Tokcha: 181',
  TRUE,
  '2026/8-27, 2026/9-52, 2026/9-53',
  0,
  336.143
) ON CONFLICT (barcode) DO NOTHING;

-- Davlatov Murodbek Saparbayevich Mahalliy budjetlar... (5 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Davlatov Murodbek Saparbayevich Mahalliy budjetlar xarajatlarini boshqarish mexanizmini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000182',
  'Zal: 1 | Javon: A | Tokcha: 182',
  TRUE,
  '2026/8-28, 2026/9-48, 2026/9-49 (+2 ta)',
  0,
  336.14
) ON CONFLICT (barcode) DO NOTHING;

-- Alimov Baxtiyor Murodovich Raqamli trasformatsiyal... (4 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Alimov Baxtiyor Murodovich Raqamli trasformatsiyalash sharoitida bank risklari boshqarishni takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000183',
  'Zal: 1 | Javon: A | Tokcha: 183',
  TRUE,
  '2026/8-29, 2026/9-44, 2026/9-54 (+1 ta)',
  0,
  336.71
) ON CONFLICT (barcode) DO NOTHING;

-- Юсупов Шохзод Махматмуродович Тижорат банкларида к... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Юсупов Шохзод Махматмуродович Тижорат банкларида кредит портфелини самарали бошқаришнинг бозор механизмларини такомиллаштириш',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000184',
  'Zal: 1 | Javon: A | Tokcha: 184',
  TRUE,
  '2026/8-30',
  0,
  336.713
) ON CONFLICT (barcode) DO NOTHING;

-- Хайдарова Нигинахон Шухрат кизи Преспееееетивы при... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Хайдарова Нигинахон Шухрат кизи Преспееееетивы применения финансовых технологий на финансовом рынке Узбекистана',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000185',
  'Zal: 1 | Javon: A | Tokcha: 185',
  TRUE,
  '2026/8-31',
  0,
  336.76
) ON CONFLICT (barcode) DO NOTHING;

-- Nasimov Fazliddin Sirojevich Budjet tashkilotlarid... (1 nusxa, 658 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nasimov Fazliddin Sirojevich Budjet tashkilotlarida ichki auditni takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000186',
  'Zal: 1 | Javon: A | Tokcha: 186',
  TRUE,
  '2026/8-32',
  0,
  657.6
) ON CONFLICT (barcode) DO NOTHING;

-- Yuldashev Nuriddin Toshmurzayevich O''zbekistonda ... (1 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Yuldashev Nuriddin Toshmurzayevich O''zbekistonda hayot sug''urtasi salohiyatini oshrish va rivojlantirish yo''nalishlari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000187',
  'Zal: 1 | Javon: A | Tokcha: 187',
  TRUE,
  '2026/8-33',
  0,
  336.0
) ON CONFLICT (barcode) DO NOTHING;

-- Умматов Бекзод Хамзаевич Совершенствование финансо... (2 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Умматов Бекзод Хамзаевич Совершенствование финансово-кредитного  механизма  регулирования рынков высоколиквидной  и монопольной продукции',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000188',
  'Zal: 1 | Javon: A | Tokcha: 188',
  TRUE,
  '2026/8-34, 2026/9-62',
  0,
  336.0
) ON CONFLICT (barcode) DO NOTHING;

-- Хalilov Bekzod Axmatovich   Korxonalarning axborot... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Хalilov Bekzod Axmatovich   Korxonalarning axborot xavfsizligini  ta''minlashda raqamli texnologiyalardan  foydalanish samaradorligini oshirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000189',
  'Zal: 1 | Javon: A | Tokcha: 189',
  TRUE,
  '2026/8-35',
  0,
  336.71
) ON CONFLICT (barcode) DO NOTHING;

-- Muxtorov Boburmirzo Bahodir o''g''li  Raqamli plat... (1 nusxa, 340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Muxtorov Boburmirzo Bahodir o''g''li  Raqamli platformalarning xalqaro savdoga ta''siri',
  'Noma'lum',
  'Tarix',
  '97899430000190',
  'Zal: 1 | Javon: A | Tokcha: 190',
  TRUE,
  '2026/8-36',
  0,
  339.5
) ON CONFLICT (barcode) DO NOTHING;

-- Rasulov Doniyor Dilmurod o''g''li O''zbekistonda i... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Rasulov Doniyor Dilmurod o''g''li O''zbekistonda ipoteka kreditlarini moliyalashtirish mexanizmini takomillashtirish yo''llari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000191',
  'Zal: 1 | Javon: A | Tokcha: 191',
  TRUE,
  '2026/8-37',
  0,
  336.77
) ON CONFLICT (barcode) DO NOTHING;

-- Xushvaqtov Nodirbek Nomoz o''g''li Raqamli transfo... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xushvaqtov Nodirbek Nomoz o''g''li Raqamli transformatsiya va inson kapitalining banklar samaradorligiga ta''siri',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000192',
  'Zal: 1 | Javon: A | Tokcha: 192',
  TRUE,
  '2026/8-38',
  0,
  336.713
) ON CONFLICT (barcode) DO NOTHING;

-- Axmadjonova Gulmira Xabibulla qizi O''zbekistonda ... (1 nusxa, 340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Axmadjonova Gulmira Xabibulla qizi O''zbekistonda barqaror iqtisodiy rivojlanishni ta''minlashda yashil moliyalashtirishning roli',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000193',
  'Zal: 1 | Javon: A | Tokcha: 193',
  TRUE,
  '2026/8-39',
  0,
  339.5
) ON CONFLICT (barcode) DO NOTHING;

-- Mirzaraximova Aziza Azimdjanovna Tijorat banklari ... (1 nusxa, 339 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mirzaraximova Aziza Azimdjanovna Tijorat banklari tomonidan aloqa sohasini moliyalashtirish amaliyotini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000194',
  'Zal: 1 | Javon: A | Tokcha: 194',
  TRUE,
  '2026/8-40',
  0,
  339.0
) ON CONFLICT (barcode) DO NOTHING;

-- Babaxanova Dildora Rustamovna Tijorat banklari mol... (1 nusxa, 339 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Babaxanova Dildora Rustamovna Tijorat banklari moliyaviy faoliyati samaradorligini oshirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000195',
  'Zal: 1 | Javon: A | Tokcha: 195',
  TRUE,
  '2026/8-41',
  0,
  339.0
) ON CONFLICT (barcode) DO NOTHING;

-- Хасанова Садокат Баходир кизи Совершенствование ст... (1 nusxa, 339 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Хасанова Садокат Баходир кизи Совершенствование стратегии управления затратами и ценообразованием на предприятиях текстильной промышленности',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000196',
  'Zal: 1 | Javon: A | Tokcha: 196',
  TRUE,
  '2026/8-42',
  0,
  338.512
) ON CONFLICT (barcode) DO NOTHING;

-- Ergasheva Farangiz Sherzod qizi Sug''urta kompaniy... (3 nusxa, 368 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ergasheva Farangiz Sherzod qizi Sug''urta kompaniyalari moliyaviy barqarorligini ta''minlashda kapital va zaxiralarni muvofiqlashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000197',
  'Zal: 1 | Javon: A | Tokcha: 197',
  TRUE,
  '2026/9-14, 2026/9-21, 2026/9-41',
  0,
  368.03
) ON CONFLICT (barcode) DO NOTHING;

-- Yuldasheva Dilara Asenaliyevna Xo''jalik yurituvch... (1 nusxa, 330 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Yuldasheva Dilara Asenaliyevna Xo''jalik yurituvchi subyektning o''z kapitalidan foydalanish samaradorligini baholash yondashuvlarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000198',
  'Zal: 1 | Javon: A | Tokcha: 198',
  TRUE,
  '2026/9-15',
  0,
  330.142
) ON CONFLICT (barcode) DO NOTHING;

-- Sadikov Shoxrux Shuxratovich Oliy ta`lim muassasal... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sadikov Shoxrux Shuxratovich Oliy ta`lim muassasalarni raqamli promo qilishda sun`iy intellektdan foydalanish metodologiyasini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000199',
  'Zal: 1 | Javon: A | Tokcha: 199',
  TRUE,
  '2026/9-19',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ergashev Uyg`un Jabborovich Kameral soliq nazorati... (2 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ergashev Uyg`un Jabborovich Kameral soliq nazoratini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000200',
  'Zal: 1 | Javon: A | Tokcha: 200',
  TRUE,
  '2026/9-22, 2026/9-23',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Zakirov Ansabxon Akaidinovich  Mahalliy ishlab chi... (3 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Zakirov Ansabxon Akaidinovich  Mahalliy ishlab chiqaruvchilarning mahsulotlarini xalqaro darajada muvofiqligini baholashning moliyaviy asoslarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000201',
  'Zal: 1 | Javon: A | Tokcha: 201',
  TRUE,
  '2026/9-24, 2026/9-25, 2026/9-26',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Umarov Jasur Tursunovich O`zbekistonda davlat xari... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Umarov Jasur Tursunovich O`zbekistonda davlat xaridlari tizimini tartibga solishning metodologik asoslarini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000202',
  'Zal: 1 | Javon: A | Tokcha: 202',
  TRUE,
  '2026/9-27',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Xusanov Baxodir Sheraliyevich Aholini ijtimoiy ta'... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xusanov Baxodir Sheraliyevich Aholini ijtimoiy ta''minotini tartibga solishning moliyaviy mexanizmini takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000203',
  'Zal: 1 | Javon: A | Tokcha: 203',
  TRUE,
  '2026/9-28, 2026/9-29, 2026/9-30 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Xaydarova Niginaxon Shuxrat qizi O`zbekiston moliy... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xaydarova Niginaxon Shuxrat qizi O`zbekiston moliya bozorida moliya texnologiyalarini qo`llashning istiqbollari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000204',
  'Zal: 1 | Javon: A | Tokcha: 204',
  TRUE,
  '2026/9-46',
  0,
  336.76
) ON CONFLICT (barcode) DO NOTHING;

-- Yusupov Shoxzod Maxmutmurodovich Tijorat banklari ... (1 nusxa, 337 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Yusupov Shoxzod Maxmutmurodovich Tijorat banklari kredit portfeli sifatini oshirish yo`llari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000205',
  'Zal: 1 | Javon: A | Tokcha: 205',
  TRUE,
  '2026/9-47',
  0,
  336.713
) ON CONFLICT (barcode) DO NOTHING;

-- Nasimov Fazliddin Sirojevich Budjet taskilotlarida... (3 nusxa, 658 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nasimov Fazliddin Sirojevich Budjet taskilotlarida ichki auditni takomillashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000206',
  'Zal: 1 | Javon: A | Tokcha: 206',
  TRUE,
  '2026/9-58, 2026/9-59, 2026/9-60',
  0,
  657.6
) ON CONFLICT (barcode) DO NOTHING;

-- Yuldashev Nuriddin Toshmurzayevich O''zbekistonda ... (1 nusxa, 336 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Yuldashev Nuriddin Toshmurzayevich O''zbekistonda hayot sug''urtasi salohiyatini oshirish va rivojlantirish yo''nalishlari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000207',
  'Zal: 1 | Javon: A | Tokcha: 207',
  TRUE,
  '2026/9-61',
  0,
  336.0
) ON CONFLICT (barcode) DO NOTHING;

-- Tursunov Fariddin Mustafoyevich   Masofaviy  bank ... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tursunov Fariddin Mustafoyevich   Masofaviy  bank xizmatlari samaradorligini ta`minlash yo`llari',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000208',
  'Zal: 1 | Javon: A | Tokcha: 208',
  TRUE,
  '2026/9-63',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Нурия Челлен Қалб иффати... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Нурия Челлен Қалб иффати',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000209',
  'Zal: 1 | Javon: A | Tokcha: 209',
  TRUE,
  '2026/10-1',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Агата Кристи Шарқий экспрессдаги қотиллик... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Агата Кристи Шарқий экспрессдаги қотиллик',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000210',
  'Zal: 1 | Javon: A | Tokcha: 210',
  TRUE,
  '2026/10-2',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Lev Nikolay Tolstoy Urush va Tinchlik... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Lev Nikolay Tolstoy Urush va Tinchlik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000211',
  'Zal: 1 | Javon: A | Tokcha: 211',
  TRUE,
  '2026/10-3',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Убайдулла Мингбоев Покланиш палласи... (3 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Убайдулла Мингбоев Покланиш палласи',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000212',
  'Zal: 1 | Javon: A | Tokcha: 212',
  TRUE,
  '2026/10-4, 2026/10-5, 2026/10-6',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Axunova Gulchehra Nazarovna Shamsiyeva Nargizaxon ... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Axunova Gulchehra Nazarovna Shamsiyeva Nargizaxon Nosirxo`ja qizi Global marketing',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000213',
  'Zal: 1 | Javon: A | Tokcha: 213',
  TRUE,
  '2026/10-9',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- P. Kurbanova The economist`s world... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'P. Kurbanova The economist`s world',
  'N',
  'Huquqshunoslik',
  '97899430000214',
  'Zal: 1 | Javon: A | Tokcha: 214',
  TRUE,
  '2026/10-10',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- The Warsaw East Law... (2 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'The Warsaw East Law',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000215',
  'Zal: 1 | Javon: A | Tokcha: 215',
  TRUE,
  '2026/10-11, 2026/10-12',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Axmedova Muqaddasxon Tursunovna       Moliya huquq... (5 nusxa, 67 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Axmedova Muqaddasxon Tursunovna       Moliya huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000216',
  'Zal: 1 | Javon: A | Tokcha: 216',
  TRUE,
  '2026/10-13, 2026/10-14, 2026/10-15 (+2 ta)',
  0,
  67.4
) ON CONFLICT (barcode) DO NOTHING;

-- Ахмедова Муқаддасхон Турсуновна Амир Темур давлати... (5 nusxa, 66 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ахмедова Муқаддасхон Турсуновна Амир Темур давлатида хавфсизликни таъминлашнинг ташкилий-ҳуқуқий асослари (монография)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000217',
  'Zal: 1 | Javon: A | Tokcha: 217',
  TRUE,
  '2026/10-18, 2026/10-19, 2026/10-20 (+2 ta)',
  0,
  66.2
) ON CONFLICT (barcode) DO NOTHING;

-- Йўлдошев Жаҳонгир Тўрабоевич Молия бозорлари ва ин... (10 nusxa, 74 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Йўлдошев Жаҳонгир Тўрабоевич Молия бозорлари ва институтлари фанидан практикум (ўқув қўлланма)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000218',
  'Zal: 1 | Javon: A | Tokcha: 218',
  TRUE,
  '2026/10-23, 2026/10-24, 2026/10-25 (+7 ta)',
  0,
  74.3
) ON CONFLICT (barcode) DO NOTHING;

-- Сувонов Ўктам Соя ва ёруғлик орасидаги ҳаёт : гиёҳ... (5 nusxa, 78 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Сувонов Ўктам Соя ва ёруғлик орасидаги ҳаёт : гиёҳвандлик муаммосига ички ва ташқи қарашлар',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000219',
  'Zal: 1 | Javon: A | Tokcha: 219',
  TRUE,
  '2026/10-33, 2026/10-34, 2026/10-35 (+2 ta)',
  0,
  77.8
) ON CONFLICT (barcode) DO NOTHING;

-- Globallashuv asoslari : darslik... (1 nusxa, 57 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Globallashuv asoslari : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000220',
  'Zal: 1 | Javon: A | Tokcha: 220',
  TRUE,
  '2026/10-38',
  0,
  57.2
) ON CONFLICT (barcode) DO NOTHING;

-- Saurov Ravshonbek Davlat xizmatlari ko''rsatish in... (1 nusxa, 35 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Saurov Ravshonbek Davlat xizmatlari ko''rsatish institutlarining ijtimoiy funksiyalari : monografiya',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000221',
  'Zal: 1 | Javon: A | Tokcha: 221',
  TRUE,
  '2026/10-39',
  0,
  35.2
) ON CONFLICT (barcode) DO NOTHING;

-- Ilmiy tadqiqot metodologiyasi : darslik... (1 nusxa, 47 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ilmiy tadqiqot metodologiyasi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000222',
  'Zal: 1 | Javon: A | Tokcha: 222',
  TRUE,
  '2026/10-40',
  0,
  47.2
) ON CONFLICT (barcode) DO NOTHING;

-- Ijtimoiy falsafa : darslik... (1 nusxa, 46 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ijtimoiy falsafa : darslik',
  'Xajiyeva M.S',
  'Falsafa',
  '97899430000223',
  'Zal: 1 | Javon: A | Tokcha: 223',
  TRUE,
  '2026/10-41',
  0,
  46.1
) ON CONFLICT (barcode) DO NOTHING;

-- Финансовый механизм регулирования социального обес... (1 nusxa, 30 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Финансовый механизм регулирования социального обеспечения населения : теория и практика (монография)',
  'Хусанов Б.Ш',
  'Huquqshunoslik',
  '97899430000224',
  'Zal: 1 | Javon: A | Tokcha: 224',
  TRUE,
  '2026/10-42',
  0,
  30.2
) ON CONFLICT (barcode) DO NOTHING;

-- Gender-huquqiy ekspertiza o''tkazish bo''yicha o''... (1 nusxa, 112 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Gender-huquqiy ekspertiza o''tkazish bo''yicha o''quv qo''llanma',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000225',
  'Zal: 1 | Javon: A | Tokcha: 225',
  TRUE,
  '2026/10-43',
  0,
  112.0
) ON CONFLICT (barcode) DO NOTHING;

-- Озод ватан саодати Ж.1... (1 nusxa, 20 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Озод ватан саодати Ж.1',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000226',
  'Zal: 1 | Javon: A | Tokcha: 226',
  TRUE,
  '2026/10-44',
  0,
  20.3
) ON CONFLICT (barcode) DO NOTHING;

-- Аъзам Эркин Танланган асарлар Ж.5... (1 nusxa, 30 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Аъзам Эркин Танланган асарлар Ж.5',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000227',
  'Zal: 1 | Javon: A | Tokcha: 227',
  TRUE,
  '2026/10-45',
  0,
  30.3
) ON CONFLICT (barcode) DO NOTHING;

-- Брион Марсель Амир Темур... (1 nusxa, 20 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Брион Марсель Амир Темур',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000228',
  'Zal: 1 | Javon: A | Tokcha: 228',
  TRUE,
  '2026/10-46',
  0,
  20.0
) ON CONFLICT (barcode) DO NOTHING;

-- Tven Mark Yanki va qirol Artur... (1 nusxa, 30 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tven Mark Yanki va qirol Artur',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000229',
  'Zal: 1 | Javon: A | Tokcha: 229',
  TRUE,
  '2026/10-47',
  0,
  30.3
) ON CONFLICT (barcode) DO NOTHING;

-- Хуа Юй Яшамоқ... (1 nusxa, 107 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Хуа Юй Яшамоқ',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000230',
  'Zal: 1 | Javon: A | Tokcha: 230',
  TRUE,
  '2026/10-48',
  0,
  106.624
) ON CONFLICT (barcode) DO NOTHING;

-- Шомурод Ғулом Буюклар қадри... (1 nusxa, 44 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Шомурод Ғулом Буюклар қадри',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000231',
  'Zal: 1 | Javon: A | Tokcha: 231',
  TRUE,
  '2026/10-49',
  0,
  44.3
) ON CONFLICT (barcode) DO NOTHING;

-- Мирзо Акбар Сўнгги нидо... (1 nusxa, 20 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Мирзо Акбар Сўнгги нидо',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000232',
  'Zal: 1 | Javon: A | Tokcha: 232',
  TRUE,
  '2026/10-50',
  0,
  20.0
) ON CONFLICT (barcode) DO NOTHING;

-- Холмуҳаммад Аҳадқули ўғли Ҳақиқий омад калити ёхуд... (1 nusxa, 55 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Холмуҳаммад Аҳадқули ўғли Ҳақиқий омад калити ёхуд савдогарлар устози 2',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000233',
  'Zal: 1 | Javon: A | Tokcha: 233',
  TRUE,
  '2026/10-51',
  0,
  55.3
) ON CONFLICT (barcode) DO NOTHING;

-- Ҳошимов Набижон Келгинди... (1 nusxa, 25 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ҳошимов Набижон Келгинди',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000234',
  'Zal: 1 | Javon: A | Tokcha: 234',
  TRUE,
  '2026/10-52',
  0,
  25.0
) ON CONFLICT (barcode) DO NOTHING;

-- Тоқаев Кемел Махфий из... (1 nusxa, 30 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Тоқаев Кемел Махфий из',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000235',
  'Zal: 1 | Javon: A | Tokcha: 235',
  TRUE,
  '2026/10-53',
  0,
  30.0
) ON CONFLICT (barcode) DO NOTHING;

-- Oybek  Qutlug'' qon... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Oybek  Qutlug'' qon',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000236',
  'Zal: 1 | Javon: A | Tokcha: 236',
  TRUE,
  '2026/10-54',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- O  А Юсупов  Налогообложение физических лиц. Учебн... (1 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O  А Юсупов  Налогообложение физических лиц. Учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000237',
  'Zal: 1 | Javon: A | Tokcha: 237',
  TRUE,
  '2026/10-55',
  0,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- S A Abduvaliyev Tijorat banklari investitsiya  fao... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'S A Abduvaliyev Tijorat banklari investitsiya  faoliyatini rivojlantirish  metodologiyasini  takomilashtirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000238',
  'Zal: 1 | Javon: A | Tokcha: 238',
  TRUE,
  '2026/10-56',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- S A Abduvaliyev Tijorat banklari investitsiya  fao... (4 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'S A Abduvaliyev Tijorat banklari investitsiya  faoliyatini rivojlantirish  metodologiyasini  takomilashtirish  Monografiya',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000239',
  'Zal: 1 | Javon: A | Tokcha: 239',
  TRUE,
  '2026/10-57, 2026/10-58, 2026/10-59 (+1 ta)',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- N R Ismatov Bank kredit portfeli riskini baholash ... (4 nusxa, 75,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'N R Ismatov Bank kredit portfeli riskini baholash va boshqarishning metodoligik asoslari Monografiya',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000240',
  'Zal: 1 | Javon: A | Tokcha: 240',
  TRUE,
  '2026/10-61, 2026/10-62, 2026/10-63 (+1 ta)',
  0,
  75000.0
) ON CONFLICT (barcode) DO NOTHING;

-- A. Abdiyeva MARKETING  darslik... (1 nusxa, 100,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A. Abdiyeva MARKETING  darslik',
  'D',
  'Huquqshunoslik',
  '97899430000241',
  'Zal: 1 | Javon: A | Tokcha: 241',
  TRUE,
  '2026/10-65',
  0,
  100000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Sharipov Innovatsion bank xizmatlarini rivojlantir... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sharipov Innovatsion bank xizmatlarini rivojlantirish istiqbollari monografuya',
  'T.M',
  'Huquqshunoslik',
  '97899430000242',
  'Zal: 1 | Javon: A | Tokcha: 242',
  TRUE,
  '2026/10-66',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- R. Ismatov  Bank kreditlari foiziga ta''sir etuvch... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'R. Ismatov  Bank kreditlari foiziga ta''sir etuvchi omillarni baholashing ustuvor yo`nashilari monografiya',
  'N',
  'Huquqshunoslik',
  '97899430000243',
  'Zal: 1 | Javon: A | Tokcha: 243',
  TRUE,
  '2026/10-67',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Нормухамедов Синдикалашган кредитлар орқали инвест... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Нормухамедов Синдикалашган кредитлар орқали инвестицион лойҳаларни молиялаштиришни ривожлантириш monografiya',
  'С.Р',
  'Huquqshunoslik',
  '97899430000244',
  'Zal: 1 | Javon: A | Tokcha: 244',
  TRUE,
  '2026/10-68',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- O. Axmedova Tijorat banklarda komplayens - nazorat... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O. Axmedova Tijorat banklarda komplayens - nazorat tizimini takomillashtirish yo`llari   monografiya',
  'X',
  'Huquqshunoslik',
  '97899430000245',
  'Zal: 1 | Javon: A | Tokcha: 245',
  TRUE,
  '2026/10-69',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Axrorov Moliyaviy tizin va inqirozlar O`quv qollan... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Axrorov Moliyaviy tizin va inqirozlar O`quv qollanma',
  'Z',
  'Huquqshunoslik',
  '97899430000246',
  'Zal: 1 | Javon: A | Tokcha: 246',
  TRUE,
  '2026/10-70',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Korxonalar moliyaviy barqarorligini ta`minlashda p... (1 nusxa, 45,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Korxonalar moliyaviy barqarorligini ta`minlashda pul oqimlarini boshqarish metodologiyasini takomillashtirish monografiya',
  'Foziljonov I',
  'Huquqshunoslik',
  '97899430000247',
  'Zal: 1 | Javon: A | Tokcha: 247',
  TRUE,
  '2026/10-71',
  0,
  45000.0
) ON CONFLICT (barcode) DO NOTHING;

-- P. Kurbanova  S. O. Sapayeva  Business english for... (1 nusxa, 95,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'P. Kurbanova  S. O. Sapayeva  Business english for professionals',
  'N',
  'Jahon iqtisodiyoti',
  '97899430000248',
  'Zal: 1 | Javon: A | Tokcha: 248',
  TRUE,
  '2026/10-72',
  0,
  95000.0
) ON CONFLICT (barcode) DO NOTHING;

-- А. Юсупов Налоговое право Учебник... (1 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'А. Юсупов Налоговое право Учебник',
  'О',
  'Huquqshunoslik',
  '97899430000249',
  'Zal: 1 | Javon: A | Tokcha: 249',
  TRUE,
  '2026/10-73',
  0,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Абдужаббор Обидов Сийрат... (1 nusxa, 25,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Абдужаббор Обидов Сийрат',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000250',
  'Zal: 1 | Javon: A | Tokcha: 250',
  TRUE,
  '2026/10-74',
  0,
  25000.0
) ON CONFLICT (barcode) DO NOTHING;

-- " Milliy qadriyatlar va ma''naviy merosning jamiya... (1 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '" Milliy qadriyatlar va ma''naviy merosning jamiyati taraqqiyotidagi o`rni" mavzusidagi respublika ilmiy amaliy anjuman materiallar to`plami',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000251',
  'Zal: 1 | Javon: A | Tokcha: 251',
  TRUE,
  '2026/10-75',
  0,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- "Tong yulduzi" yoritgan olam birinchi kitob... (1 nusxa, 250,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '"Tong yulduzi" yoritgan olam birinchi kitob',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000252',
  'Zal: 1 | Javon: A | Tokcha: 252',
  TRUE,
  '2026/10-76',
  0,
  250000.0
) ON CONFLICT (barcode) DO NOTHING;

-- "Тонг юлдузи" ёритган олам биринчи китоб... (1 nusxa, 250,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '"Тонг юлдузи" ёритган олам биринчи китоб',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000253',
  'Zal: 1 | Javon: A | Tokcha: 253',
  TRUE,
  '2026/10-77',
  0,
  250000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Bolalaik kunlarimda … ikkinchi kitob... (1 nusxa, 250,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Bolalaik kunlarimda … ikkinchi kitob',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000254',
  'Zal: 1 | Javon: A | Tokcha: 254',
  TRUE,
  '2026/10-78',
  0,
  250000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Мирзиёев Ватан ва ҳалқ ҳақида ўйлар... (1 nusxa, 300,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Мирзиёев Ватан ва ҳалқ ҳақида ўйлар',
  'Ш',
  'Huquqshunoslik',
  '97899430000255',
  'Zal: 1 | Javon: A | Tokcha: 255',
  TRUE,
  '2026/10-79',
  0,
  300000.0
) ON CONFLICT (barcode) DO NOTHING;

-- V.S.Volkenshteyn «Umumiy fizika kursidan masalalar... (5 nusxa, 88,352 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'V.S.Volkenshteyn «Umumiy fizika kursidan masalalar to‘plami»',
  'Noma'lum',
  'Fizika',
  '97899430000256',
  'Zal: 1 | Javon: A | Tokcha: 256',
  TRUE,
  '2026/11-1, 2026/11-2, 2026/11-3 (+2 ta)',
  0,
  88352.0
) ON CONFLICT (barcode) DO NOTHING;

-- Introduction to Maple... (10 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Introduction to Maple',
  'Heck A',
  'Axborot texnologiyalari',
  '97899430000257',
  'Zal: 1 | Javon: A | Tokcha: 257',
  TRUE,
  '2026/11-6, 2026/11-7, 2026/11-8 (+7 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Kathy Sierra, Bert Bates Trisha Gee. “Head First J... (10 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kathy Sierra, Bert Bates Trisha Gee. “Head First Java”',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000258',
  'Zal: 1 | Javon: A | Tokcha: 258',
  TRUE,
  '2026/11-16, 2026/11-17, 2026/11-18 (+7 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- “Modern C++ Programming Cookbook: Master modern C+... (20 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Modern C++ Programming Cookbook: Master modern C++ including the latest features of C++23 with 140+ practical recipes, 3rd Edition.”',
  'Marius Bancila',
  'Axborot texnologiyalari',
  '97899430000259',
  'Zal: 1 | Javon: A | Tokcha: 259',
  TRUE,
  '2026/11-26, 2026/11-27, 2026/11-28 (+17 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Reed Mark                                C++ progr... (5 nusxa, 73,196 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Reed Mark                                C++ programming the ultimate beginners guide to learn C++ programming step-by-step                                   kitob asli shu nomda kelgan Mark Reed. “C++: 2 books in 1 - The Ultimate Beginners Guide to Master C++ Programming Quickly with NoPrior Experience (Computer Programming).”',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000260',
  'Zal: 1 | Javon: A | Tokcha: 260',
  TRUE,
  '2026/11-46            , 2026/11-47, 2026/11-48 (+2 ta)',
  0,
  73196.0
) ON CONFLICT (barcode) DO NOTHING;

-- Management Information Systems: Managing the Digit... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Management Information Systems: Managing the Digital Firm., 17th ed. Part-II',
  'Kenneth C. Laudon, Jane P. Laudon',
  'Jahon iqtisodiyoti',
  '97899430000261',
  'Zal: 1 | Javon: A | Tokcha: 261',
  TRUE,
  '2026/11-51, 2026/11-52, 2026/11-53 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Management Information Systems: Managing the Digit... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Management Information Systems: Managing the Digital Firm., 17th ed. Part-I',
  'Kenneth C. Laudon, Jane P. Laudon',
  'Jahon iqtisodiyoti',
  '97899430000262',
  'Zal: 1 | Javon: A | Tokcha: 262',
  TRUE,
  '2026/11-56, 2026/11-57, 2026/11-58 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Elements of Discrete Mathematics. De Gruyter... (5 nusxa, 74,784 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Elements of Discrete Mathematics. De Gruyter',
  'Volker Diekert, Manfred Kufleitner, Gerhard Rosenberger, Ulrich Hertrampf',
  'Matematika',
  '97899430000263',
  'Zal: 1 | Javon: A | Tokcha: 263',
  TRUE,
  '2026/11-61, 2026/11-62, 2026/11-63 (+2 ta)',
  0,
  74784.0
) ON CONFLICT (barcode) DO NOTHING;

-- Discrete Mathematics an open introduction fourth e... (5 nusxa, 146,388 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Discrete Mathematics an open introduction fourth edition',
  'Oscar Levin',
  'Matematika',
  '97899430000264',
  'Zal: 1 | Javon: A | Tokcha: 264',
  TRUE,
  '2026/11-66, 2026/11-67, 2026/11-68 (+2 ta)',
  0,
  146388.0
) ON CONFLICT (barcode) DO NOTHING;

-- Cybersecurity Ethics: An Introduction.... (5 nusxa, 75,208 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Cybersecurity Ethics: An Introduction.',
  'Manjikian, Mary',
  'Axborot texnologiyalari',
  '97899430000265',
  'Zal: 1 | Javon: A | Tokcha: 265',
  TRUE,
  '2026/11-71, 2026/11-72, 2026/11-73 (+2 ta)',
  0,
  75208.0
) ON CONFLICT (barcode) DO NOTHING;

-- Encyclopedia of Cryptography, Security and Privacy... (25 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Encyclopedia of Cryptography, Security and Privacy.',
  'Jajodia, Sushil, Pierangela Samarati, and Moti Yung',
  'Axborot texnologiyalari',
  '97899430000266',
  'Zal: 1 | Javon: A | Tokcha: 266',
  TRUE,
  '2026/11-76, 2026/11-77, 2026/11-78 (+22 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Security Engineering: A Guide to Building Dependab... (20 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Security Engineering: A Guide to Building Dependable Distributed Systems.',
  'Anderson, Ross',
  'Axborot texnologiyalari',
  '97899430000267',
  'Zal: 1 | Javon: A | Tokcha: 267',
  TRUE,
  '2026/12-1, 2026/12-2, 2026/12-3 (+17 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Data Structures and Algorithms in Python... (10 nusxa, 100,778 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Data Structures and Algorithms in Python',
  'Michael T. Goodrich, Roberto Tamassia, Michael H. Goldwasser',
  'Axborot texnologiyalari',
  '97899430000268',
  'Zal: 1 | Javon: A | Tokcha: 268',
  TRUE,
  '2026/12-21, 2026/12-22, 2026/12-23 (+7 ta)',
  0,
  100778.0
) ON CONFLICT (barcode) DO NOTHING;

-- Myers. Data Structures and Algorithms in Java... (10 nusxa, 83,052 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Myers. Data Structures and Algorithms in Java',
  'Dan S',
  'Axborot texnologiyalari',
  '97899430000269',
  'Zal: 1 | Javon: A | Tokcha: 269',
  TRUE,
  '2026/12-31, 2026/12-32, 2026/12-33 (+7 ta)',
  0,
  83052.0
) ON CONFLICT (barcode) DO NOTHING;

-- Introduction to Linear Algebra... (10 nusxa, 61,640 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Introduction to Linear Algebra',
  'Gilbert Strang',
  'Matematika',
  '97899430000270',
  'Zal: 1 | Javon: A | Tokcha: 270',
  TRUE,
  '2026/12-41, 2026/12-42, 2026/12-43 (+7 ta)',
  0,
  61640.0
) ON CONFLICT (barcode) DO NOTHING;

-- A Course in Linear Algebra... (10 nusxa, 73,830 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A Course in Linear Algebra',
  'Raju K. George, Abhijith Ajayakumar',
  'Matematika',
  '97899430000271',
  'Zal: 1 | Javon: A | Tokcha: 271',
  TRUE,
  '2026/12-51, 2026/12-52, 2026/12-53 (+7 ta)',
  0,
  73830.0
) ON CONFLICT (barcode) DO NOTHING;

-- MapleSoft. Maple User Manual... (5 nusxa, 91,744 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'MapleSoft. Maple User Manual',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000272',
  'Zal: 1 | Javon: A | Tokcha: 272',
  TRUE,
  '2026/12-61, 2026/12-62, 2026/12-63 (+2 ta)',
  0,
  91744.0
) ON CONFLICT (barcode) DO NOTHING;

-- J. Introduction to MATLAB for Engineers... (10 nusxa, 76,162 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'J. Introduction to MATLAB for Engineers',
  'Palm, W',
  'Axborot texnologiyalari',
  '97899430000273',
  'Zal: 1 | Javon: A | Tokcha: 273',
  TRUE,
  '2026/12-66, 2026/12-67, 2026/12-68 (+7 ta)',
  0,
  76162.0
) ON CONFLICT (barcode) DO NOTHING;

-- “Professional JavaScript for Web Developers (Tech ... (25 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Professional JavaScript for Web Developers (Tech Today) 5th Edition”',
  'Matt Frisbie',
  'Axborot texnologiyalari',
  '97899430000274',
  'Zal: 1 | Javon: A | Tokcha: 274',
  TRUE,
  '2026/12-76, 2026/12-77, 2026/12-78 (+22 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Database Security: Problems and Solutions. Dulles,... (5 nusxa, 70,332 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Database Security: Problems and Solutions. Dulles, VA; Boston, MA; New Delhi: Mercury Learning and Information.',
  'Diaz, Christopher',
  'Axborot texnologiyalari',
  '97899430000275',
  'Zal: 1 | Javon: A | Tokcha: 275',
  TRUE,
  '2026/13-1, 2026/13-2, 2026/13-3 (+2 ta)',
  0,
  70332.0
) ON CONFLICT (barcode) DO NOTHING;

-- Barbara Illowsky, De Anza College, Susan Dean, De ... (15 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Barbara Illowsky, De Anza College, Susan Dean, De Anza College Introductory Statistics 2e. OpenStax, Rice University. Digital version',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000276',
  'Zal: 1 | Javon: A | Tokcha: 276',
  TRUE,
  '2026/13-6, 2026/13-7, 2026/13-8 (+12 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Silberschaatz Abraham Operating system concepts Pa... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Silberschaatz Abraham Operating system concepts Part-I',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000277',
  'Zal: 1 | Javon: A | Tokcha: 277',
  TRUE,
  '2026/13-21, 2026/13-22, 2026/13-23 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Silberschaatz Abraham Operating system concepts Pa... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Silberschaatz Abraham Operating system concepts Part-II',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000278',
  'Zal: 1 | Javon: A | Tokcha: 278',
  TRUE,
  '2026/13-26, 2026/13-27, 2026/13-28 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Silberschaatz Abraham Operating system concepts Pa... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Silberschaatz Abraham Operating system concepts Part-III',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000279',
  'Zal: 1 | Javon: A | Tokcha: 279',
  TRUE,
  '2026/13-31, 2026/13-32, 2026/13-33 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Silberschaatz Abraham Operating system concepts Pa... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Silberschaatz Abraham Operating system concepts Part-IV',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000280',
  'Zal: 1 | Javon: A | Tokcha: 280',
  TRUE,
  '2026/13-36, 2026/13-37, 2026/13-38 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ata Elahi  Computer Systems - Digital Design, Fund... (5 nusxa, 80,084 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ata Elahi  Computer Systems - Digital Design, Fundamentals of Computer Architecture and ARM Assembly Language. (2022, Springer)',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000281',
  'Zal: 1 | Javon: A | Tokcha: 281',
  TRUE,
  '2026/13-41, 2026/13-42, 2026/13-43 (+2 ta)',
  0,
  80084.0
) ON CONFLICT (barcode) DO NOTHING;

-- “Fundamentals of Software Architecture:An Engineer... (5 nusxa, 119,464 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Fundamentals of Software Architecture:An Engineering Approach (Second Edition)”',
  'Mark Richards & Neal Ford',
  'Axborot texnologiyalari',
  '97899430000282',
  'Zal: 1 | Javon: A | Tokcha: 282',
  TRUE,
  '2026/13-46, 2026/13-47, 2026/13-48 (+2 ta)',
  0,
  119464.0
) ON CONFLICT (barcode) DO NOTHING;

-- Modern Computer Architecture and Organization. Pac... (10 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Modern Computer Architecture and Organization. Packt Publishing, 2nd Edition.',
  'Jim Ledin',
  'Axborot texnologiyalari',
  '97899430000283',
  'Zal: 1 | Javon: A | Tokcha: 283',
  TRUE,
  '2026/13-51, 2026/13-52, 2026/13-53 (+7 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- An Introduction to Statistical Learning with Appli... (10 nusxa, 79,024 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'An Introduction to Statistical Learning with Applications in R',
  'Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani',
  'Huquqshunoslik',
  '97899430000284',
  'Zal: 1 | Javon: A | Tokcha: 284',
  TRUE,
  '2026/13-61, 2026/13-62, 2026/13-63 (+7 ta)',
  0,
  79024.0
) ON CONFLICT (barcode) DO NOTHING;

-- (Eds.). 2022y. Green economy and sustainable devel... (5 nusxa, 91,532 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '(Eds.). 2022y. Green economy and sustainable development (Special Issue Reprint from Energies). MDPI.',
  'Zhironkin, S., & Cehlar, M',
  'Huquqshunoslik',
  '97899430000285',
  'Zal: 1 | Javon: A | Tokcha: 285',
  TRUE,
  '2026/13-71, 2026/13-72, 2026/13-73 (+2 ta)',
  0,
  91532.0
) ON CONFLICT (barcode) DO NOTHING;

-- Barron · John G. Del Greco Probability and Statist... (5 nusxa, 79,872 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Barron · John G. Del Greco Probability and Statistics for STEM A Course in One Semester Second Edition',
  'Emmanuel N',
  'Huquqshunoslik',
  '97899430000286',
  'Zal: 1 | Javon: A | Tokcha: 286',
  TRUE,
  '2026/13-76, 2026/13-77, 2026/13-78 (+2 ta)',
  0,
  79872.0
) ON CONFLICT (barcode) DO NOTHING;

-- Christopher M.Bishop, Hugh Bishop  Deep Learning (... (10 nusxa, 92,036 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Christopher M.Bishop, Hugh Bishop  Deep Learning (Fundaments and Consepts) Microsoft Research Cambridge, UK Wayve Technologies Ltd London',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000287',
  'Zal: 1 | Javon: A | Tokcha: 287',
  TRUE,
  '2026/13-81, 2026/13-82, 2026/13-83 (+7 ta)',
  0,
  92036.0
) ON CONFLICT (barcode) DO NOTHING;

-- Stylistics. A resource book for students... (5 nusxa, 73,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Stylistics. A resource book for students',
  'Simpson, P',
  'Huquqshunoslik',
  '97899430000288',
  'Zal: 1 | Javon: A | Tokcha: 288',
  TRUE,
  '2026/13-91, 2026/13-92, 2026/13-93 (+2 ta)',
  0,
  73300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Graph Theory and Additive Combinatorics. Cambridge... (5 nusxa, 87,716 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Graph Theory and Additive Combinatorics. Cambridge, 2023, MA: MIT Press',
  'Zhao Y',
  'Huquqshunoslik',
  '97899430000289',
  'Zal: 1 | Javon: A | Tokcha: 289',
  TRUE,
  '2026/13-96, 2026/13-97, 2026/13-98 (+2 ta)',
  0,
  87716.0
) ON CONFLICT (barcode) DO NOTHING;

-- Artificial
Intelligence: A Modern
Approach, Fourth... (20 nusxa, 69,298 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Artificial
Intelligence: A Modern
Approach, Fourth Global
Edition [4th Ed] (Instructor
Res. n. 1 of 2, Solution
Manual, Solutions). 2021,
Published by Pearson
Education Limited.',
  'Stuart Russell and Peter
Norvig',
  'Pedagogika',
  '97899430000290',
  'Zal: 1 | Javon: A | Tokcha: 290',
  TRUE,
  '2026/14-1, 2026/14-2, 2026/14-3 (+17 ta)',
  0,
  69298.0
) ON CONFLICT (barcode) DO NOTHING;

-- SQL Server
2022 Query Performance
Tuning: Troubles... (10 nusxa, 98,970 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'SQL Server
2022 Query Performance
Tuning: Troubleshoot and
Optimize Query
Performance.',
  'Grant Fritchey',
  'Huquqshunoslik',
  '97899430000291',
  'Zal: 1 | Javon: A | Tokcha: 291',
  TRUE,
  '2026/14-21, 2026/14-22, 2026/14-23 (+7 ta)',
  0,
  98970.0
) ON CONFLICT (barcode) DO NOTHING;

-- Addy Osmani “Learning
JavaScript Design
Patterns”... (5 nusxa, 64,820 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Addy Osmani “Learning
JavaScript Design
Patterns”',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000292',
  'Zal: 1 | Javon: A | Tokcha: 292',
  TRUE,
  '2026/14-31, 2026/14-32, 2026/14-33 (+2 ta)',
  0,
  64820.0
) ON CONFLICT (barcode) DO NOTHING;

-- Building Microservices.
 2021.
O''Reilly Media.... (10 nusxa, 77,377 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Building Microservices.
 2021.
O''Reilly Media.',
  'Sam Newman',
  'Huquqshunoslik',
  '97899430000293',
  'Zal: 1 | Javon: A | Tokcha: 293',
  TRUE,
  '2026/14-36, 2026/14-37, 2026/14-38 (+7 ta)',
  0,
  77377.0
) ON CONFLICT (barcode) DO NOTHING;

-- Alexander Benedikt
Kuttig.”Professional React
Nati... (5 nusxa, 72,028 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Alexander Benedikt
Kuttig.”Professional React
Native”',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000294',
  'Zal: 1 | Javon: A | Tokcha: 294',
  TRUE,
  '2026/14-46, 2026/14-47, 2026/14-48 (+2 ta)',
  0,
  72028.0
) ON CONFLICT (barcode) DO NOTHING;

-- Hands-on
Machine Learning with
Scikit-Learn, Keras... (10 nusxa, 64,060 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Hands-on
Machine Learning with
Scikit-Learn, Keras, and
TensorFlow Concepts,
Tools, and Techniques to
Build Intelligent Systems.
2023, Published by
O’Reilly Media',
  'Aurelion Geron',
  'Huquqshunoslik',
  '97899430000295',
  'Zal: 1 | Javon: A | Tokcha: 295',
  TRUE,
  '2026/14-51, 2026/14-52, 2026/14-53 (+7 ta)',
  0,
  64060.0
) ON CONFLICT (barcode) DO NOTHING;

-- “Modern
Full-Stack React Projects”... (5 nusxa, 137,060 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Modern
Full-Stack React Projects”',
  'Daniel Bugl',
  'Huquqshunoslik',
  '97899430000296',
  'Zal: 1 | Javon: A | Tokcha: 296',
  TRUE,
  '2026/14-61, 2026/14-62, 2026/14-63 (+2 ta)',
  0,
  137060.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fabrizio Riguzzi
“Foundations of
Probabilistic Log... (10 nusxa, 78,088 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fabrizio Riguzzi
“Foundations of
Probabilistic Logic
Programming”',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000297',
  'Zal: 1 | Javon: A | Tokcha: 297',
  TRUE,
  '2026/14-66, 2026/14-67, 2026/14-68 (+7 ta)',
  0,
  78088.0
) ON CONFLICT (barcode) DO NOTHING;

-- Abdukhafizova. Law
in Context... (5 nusxa, 73,936 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Abdukhafizova. Law
in Context',
  'N.A',
  'Huquqshunoslik',
  '97899430000298',
  'Zal: 1 | Javon: A | Tokcha: 298',
  TRUE,
  '2026/14-76, 2026/14-77, 2026/14-78 (+2 ta)',
  0,
  73936.0
) ON CONFLICT (barcode) DO NOTHING;

-- Andrew Hoffman “Web
Application Security:
Exploita... (10 nusxa, 78,388 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Andrew Hoffman “Web
Application Security:
Exploitation and
Countermeasures for
Modern Web Applications”',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000299',
  'Zal: 1 | Javon: A | Tokcha: 299',
  TRUE,
  '2026/14-81, 2026/14-82, 2026/14-83 (+7 ta)',
  0,
  78388.0
) ON CONFLICT (barcode) DO NOTHING;

-- 2024.
Understanding
Cryptography: From
Established... (10 nusxa, 73,838 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '2024.
Understanding
Cryptography: From
Established Symmetric
and Asymmetric Ciphers
to Post-Quantum
Algorithms. 2nd ed. Berlin,
Germany',
  'Paar, Christof, Jan Pelzl and Tim Güneysu',
  'Axborot texnologiyalari',
  '97899430000300',
  'Zal: 1 | Javon: A | Tokcha: 300',
  TRUE,
  '2026/14-91, 2026/14-92, 2026/14-93 (+7 ta)',
  0,
  73838.0
) ON CONFLICT (barcode) DO NOTHING;

-- “Node.js Cookbook”... (10 nusxa, 55,836 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Node.js Cookbook”',
  'Bethany Griggs, Manuel Spigolon',
  'Huquqshunoslik',
  '97899430000301',
  'Zal: 1 | Javon: A | Tokcha: 301',
  TRUE,
  '2026/15-1, 2026/15-2, 2026/15-3 (+7 ta)',
  0,
  55836.0
) ON CONFLICT (barcode) DO NOTHING;

-- “Beginning Software Engineering”... (10 nusxa, 91,532 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Beginning Software Engineering”',
  'Rod Stephens',
  'Axborot texnologiyalari',
  '97899430000302',
  'Zal: 1 | Javon: A | Tokcha: 302',
  TRUE,
  '2026/15-11, 2026/15-12, 2026/15-13 (+7 ta)',
  0,
  91532.0
) ON CONFLICT (barcode) DO NOTHING;

-- 2022. Modern Cryptography, Volume 1: A Classical I... (5 nusxa, 92,168 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '2022. Modern Cryptography, Volume 1: A Classical Introduction to Informational and Mathematical Principles.',
  'Zheng, Zhiyong',
  'Matematika',
  '97899430000303',
  'Zal: 1 | Javon: A | Tokcha: 303',
  TRUE,
  '2026/15-21, 2026/15-22, 2026/15-23 (+2 ta)',
  0,
  92168.0
) ON CONFLICT (barcode) DO NOTHING;

-- Chasnov  Applied Linear Algebra and Differential E... (15 nusxa, 16,730 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Chasnov  Applied Linear Algebra and Differential Equations, Hong Kong University of Science and Technology, LibreTexts',
  'Jeffrey R',
  'Matematika',
  '97899430000304',
  'Zal: 1 | Javon: A | Tokcha: 304',
  TRUE,
  '2026/15-26, 2026/15-27, 2026/15-28 (+12 ta)',
  0,
  16730.0
) ON CONFLICT (barcode) DO NOTHING;

-- Patreek Bhatia - Machine learning with Python Prin... (20 nusxa, 72,677 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Patreek Bhatia - Machine learning with Python Principles and practical techniqies. Cmabridge University Press',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000305',
  'Zal: 1 | Javon: A | Tokcha: 305',
  TRUE,
  '2026/15-41, 2026/15-42, 2026/15-43 (+17 ta)',
  0,
  72677.0
) ON CONFLICT (barcode) DO NOTHING;

-- Cornelis van Kooten,
Linda Voss. International
Tra... (5 nusxa, 55,704 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Cornelis van Kooten,
Linda Voss. International
Trade in Forest Products:
Lumber Trade Disputes,
Models and Examples',
  'G',
  'Huquqshunoslik',
  '97899430000306',
  'Zal: 1 | Javon: A | Tokcha: 306',
  TRUE,
  '2026/15-61, 2026/15-62, 2026/15-63 (+2 ta)',
  0,
  55704.0
) ON CONFLICT (barcode) DO NOTHING;

-- Stylistics:
Theory and practice. Part
I... (5 nusxa, 50,828 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Stylistics:
Theory and practice. Part
I',
  'Fabian, M',
  'Huquqshunoslik',
  '97899430000307',
  'Zal: 1 | Javon: A | Tokcha: 307',
  TRUE,
  '2026/15-66, 2026/15-67, 2026/15-68 (+2 ta)',
  0,
  50828.0
) ON CONFLICT (barcode) DO NOTHING;

-- Methods
of Teaching. Tashkent... (5 nusxa, 63,760 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Methods
of Teaching. Tashkent',
  'Agzamova D.B',
  'Pedagogika',
  '97899430000308',
  'Zal: 1 | Javon: A | Tokcha: 308',
  TRUE,
  '2026/15-71, 2026/15-72, 2026/15-73 (+2 ta)',
  0,
  63760.0
) ON CONFLICT (barcode) DO NOTHING;

-- Mankiw (2024). Principles of economics. 10th editi... (15 nusxa, 74,390 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mankiw (2024). Principles of economics. 10th edition. Cengage Learning. Harvard University.',
  'Grigory N',
  'Jahon iqtisodiyoti',
  '97899430000309',
  'Zal: 1 | Javon: A | Tokcha: 309',
  TRUE,
  '2026/15-76, 2026/15-77, 2026/15-78 (+12 ta)',
  0,
  74390.0
) ON CONFLICT (barcode) DO NOTHING;

-- Evans Virginia Information technology... (10 nusxa, 70,332 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Evans Virginia Information technology',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000310',
  'Zal: 1 | Javon: A | Tokcha: 310',
  TRUE,
  '2026/15-91, 2026/15-92, 2026/15-93 (+7 ta)',
  0,
  70332.0
) ON CONFLICT (barcode) DO NOTHING;

-- Myers 
Probability and Statistics
for Engineers an... (30 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Myers 
Probability and Statistics
for Engineers and
Scientists, Updated 9th
Edition, by Pearson (2024,
Pearson) - libgen.li',
  'Keying Ye Ronald E.
Walpole, Raymond H.
Myers, Sharon L',
  'Huquqshunoslik',
  '97899430000311',
  'Zal: 1 | Javon: A | Tokcha: 311',
  TRUE,
  '2026/16-1, 2026/16-2, 2026/16-3 (+27 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- А., Ветров И.
А. - Электроника и
схемотехника. Ч. ... (5 nusxa, 27,260 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'А., Ветров И.
А. - Электроника и
схемотехника. Ч. 1_
Электроника (2022,
Балтийский
федеральный
университет им.
И.Канта).',
  'Горбачев А',
  'Huquqshunoslik',
  '97899430000312',
  'Zal: 1 | Javon: A | Tokcha: 312',
  TRUE,
  '2026/16-31, 2026/16-32, 2026/16-33 (+2 ta)',
  0,
  27260.0
) ON CONFLICT (barcode) DO NOTHING;

-- Douglas Comer 
Essentials of Computer
Architecture... (10 nusxa, 72,452 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Douglas Comer 
Essentials of Computer
Architecture (2024).',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000313',
  'Zal: 1 | Javon: A | Tokcha: 313',
  TRUE,
  '2026/16-36, 2026/16-37, 2026/16-38 (+7 ta)',
  0,
  72452.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fundamentals of Busines... (10 nusxa, 120,868 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fundamentals of Busines',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000314',
  'Zal: 1 | Javon: A | Tokcha: 314',
  TRUE,
  '2026/16-46, 2026/16-47, 2026/16-48 (+7 ta)',
  0,
  120868.0
) ON CONFLICT (barcode) DO NOTHING;

-- 2023. A Graduate
Course in Applied
Cryptography (V... (20 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '2023. A Graduate
Course in Applied
Cryptography (Version
0.6). Available at
https://cryptobook.us.',
  'Boneh, Dan, and Victor
Shoup',
  'Huquqshunoslik',
  '97899430000315',
  'Zal: 1 | Javon: A | Tokcha: 315',
  TRUE,
  '2026/16-56, 2026/16-57, 2026/16-58 (+17 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Joel Hass, Christopher
Heil, Przemyslaw Bogacki,
a... (20 nusxa, 82,694 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Joel Hass, Christopher
Heil, Przemyslaw Bogacki,
and Maurice D. Thomas’
Calculus: Early
Transcendentals, 15th
Edition',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000316',
  'Zal: 1 | Javon: A | Tokcha: 316',
  TRUE,
  '2026/16-76, 2026/16-77, 2026/16-78 (+17 ta)',
  0,
  82694.0
) ON CONFLICT (barcode) DO NOTHING;

-- ICT for
Cambridge IGCSE. Oxford
university press... (5 nusxa, 76,904 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'ICT for
Cambridge IGCSE. Oxford
university press',
  'Stephen Doyle',
  'Huquqshunoslik',
  '97899430000317',
  'Zal: 1 | Javon: A | Tokcha: 317',
  TRUE,
  '2026/16-96, 2026/16-97, 2026/16-98 (+2 ta)',
  0,
  76904.0
) ON CONFLICT (barcode) DO NOTHING;

-- Rosemary Richey, series
editor David Bonamy,
Engli... (5 nusxa, 43,400 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Rosemary Richey, series
editor David Bonamy,
English for Banking and
Finance, Pearson
Longman',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000318',
  'Zal: 1 | Javon: A | Tokcha: 318',
  TRUE,
  '2026/17-1, 2026/17-2, 2026/17-3 (+2 ta)',
  0,
  43400.0
) ON CONFLICT (barcode) DO NOTHING;

-- Short, J., & Phillips, T.
English for Psychologist... (5 nusxa, 125,240 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Short, J., & Phillips, T.
English for Psychologists
(2010 ed.). Garnet
Education',
  'Noma'lum',
  'Pedagogika',
  '97899430000319',
  'Zal: 1 | Javon: A | Tokcha: 319',
  TRUE,
  '2026/17-6, 2026/17-7, 2026/17-8 (+2 ta)',
  0,
  125240.0
) ON CONFLICT (barcode) DO NOTHING;

-- Высшая
математика для
экономистов и
менеджеров: Уч... (10 nusxa, 70,120 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Высшая
математика для
экономистов и
менеджеров: Учебное
пособие для вузов.',
  'Лобкова Н.И',
  'Huquqshunoslik',
  '97899430000320',
  'Zal: 1 | Javon: A | Tokcha: 320',
  TRUE,
  '2026/17-11, 2026/17-12, 2026/17-13 (+7 ta)',
  0,
  70120.0
) ON CONFLICT (barcode) DO NOTHING;

-- Axborot
kommunikatsiya
texnologiyalar. O’quv
qo’ll... (5 nusxa, 45,528 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Axborot
kommunikatsiya
texnologiyalar. O’quv
qo’llanma.',
  'Mirzayeva M.B.,
O’lmasxo’jayev Z, Olimov
N.N',
  'Huquqshunoslik',
  '97899430000321',
  'Zal: 1 | Javon: A | Tokcha: 321',
  TRUE,
  '2026/17-21, 2026/17-22, 2026/17-23 (+2 ta)',
  0,
  45528.0
) ON CONFLICT (barcode) DO NOTHING;

-- Atamuradov, S.S.
Salimov. Mobil ilovalar
yaratish.... (5 nusxa, 52,736 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Atamuradov, S.S.
Salimov. Mobil ilovalar
yaratish. Oʻquv qoʻllanma.',
  'J.J',
  'Huquqshunoslik',
  '97899430000322',
  'Zal: 1 | Javon: A | Tokcha: 322',
  TRUE,
  '2026/17-26, 2026/17-27, 2026/17-28 (+2 ta)',
  0,
  52736.0
) ON CONFLICT (barcode) DO NOTHING;

-- В.
Информационные
технологии в 2 т. Том 1 :
учебни... (5 nusxa, 65,456 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'В.
Информационные
технологии в 2 т. Том 1 :
учебник для вузов',
  'Трофимов В',
  'Huquqshunoslik',
  '97899430000323',
  'Zal: 1 | Javon: A | Tokcha: 323',
  TRUE,
  '2026/17-31, 2026/17-32, 2026/17-33 (+2 ta)',
  0,
  65456.0
) ON CONFLICT (barcode) DO NOTHING;

-- Информатика базовый курс Часть-1... (5 nusxa, 72,664 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Информатика базовый курс Часть-1',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000324',
  'Zal: 1 | Javon: A | Tokcha: 324',
  TRUE,
  '2026/17-36, 2026/17-37, 2026/17-38 (+2 ta)',
  0,
  72664.0
) ON CONFLICT (barcode) DO NOTHING;

-- Информатика базовый курс Часть-2... (5 nusxa, 72,664 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Информатика базовый курс Часть-2',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000325',
  'Zal: 1 | Javon: A | Tokcha: 325',
  TRUE,
  '2026/17-41, 2026/17-42, 2026/17-43 (+2 ta)',
  0,
  72664.0
) ON CONFLICT (barcode) DO NOTHING;

-- “React and React
Native”... (5 nusxa, 137,908 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“React and React
Native”',
  'Mikhail Sakhniuk, Adam
Boduch',
  'Huquqshunoslik',
  '97899430000326',
  'Zal: 1 | Javon: A | Tokcha: 326',
  TRUE,
  '2026/17-46, 2026/17-47, 2026/17-48 (+2 ta)',
  0,
  137908.0
) ON CONFLICT (barcode) DO NOTHING;

-- (2016). Fundamentals
of Database Systems (7th
ed.)... (20 nusxa, 78,714 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '(2016). Fundamentals
of Database Systems (7th
ed.). Pearson.',
  'Elmasri, R., & Navathe, S.
B',
  'Huquqshunoslik',
  '97899430000327',
  'Zal: 1 | Javon: A | Tokcha: 327',
  TRUE,
  '2026/17-51, 2026/17-52, 2026/17-53 (+17 ta)',
  0,
  78714.0
) ON CONFLICT (barcode) DO NOTHING;

-- Data
Structures & Algorithms in
Java (Sixth Editio... (10 nusxa, 86,320 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Data
Structures & Algorithms in
Java (Sixth Edition), John
Wiley & Sons, Inc',
  'Michael Goodrich, Roberto
Tamassia, Michael
Goldwasser',
  'Axborot texnologiyalari',
  '97899430000328',
  'Zal: 1 | Javon: A | Tokcha: 328',
  TRUE,
  '2026/17-71, 2026/17-72, 2026/17-73 (+7 ta)',
  0,
  86320.0
) ON CONFLICT (barcode) DO NOTHING;

-- O., & Hsu, L. S.
(2017). PostgreSQL: Up
and Runnin... (5 nusxa, 81,568 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O., & Hsu, L. S.
(2017). PostgreSQL: Up
and Running (3rd ed.).
O’Reilly Media.',
  'Obe, R',
  'Huquqshunoslik',
  '97899430000329',
  'Zal: 1 | Javon: A | Tokcha: 329',
  TRUE,
  '2026/17-81, 2026/17-82, 2026/17-83 (+2 ta)',
  0,
  81568.0
) ON CONFLICT (barcode) DO NOTHING;

-- ”Collaborative
Software Design”... (5 nusxa, 118,192 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '”Collaborative
Software Design”',
  'Evelyn van Kelle & Gien
Verschatse & Kenny Baas-
Schwegler',
  'Axborot texnologiyalari',
  '97899430000330',
  'Zal: 1 | Javon: A | Tokcha: 330',
  TRUE,
  '2026/17-86, 2026/17-87, 2026/17-88 (+2 ta)',
  0,
  118192.0
) ON CONFLICT (barcode) DO NOTHING;

-- C., &
Shaw, P. A. The English
language: A historic... (1 nusxa, 60,580 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C., &
Shaw, P. A. The English
language: A historical
introduction (3rd ed.),
Cambridge University
Press, 2012',
  'Barber, C., Beal, J',
  'Ingliz tili',
  '97899430000331',
  'Zal: 1 | Javon: A | Tokcha: 331',
  TRUE,
  '2026/17-91',
  0,
  60580.0
) ON CONFLICT (barcode) DO NOTHING;

-- C., &
Shaw, P. A. The English
language: A historic... (1 nusxa, 60,580 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C., &
Shaw, P. A. The English
language: A historical
introduction (3rd ed.),
Cambridge University
Press, 2013',
  'Barber, C., Beal, J',
  'Ingliz tili',
  '97899430000332',
  'Zal: 1 | Javon: A | Tokcha: 332',
  TRUE,
  '2026/17-92',
  0,
  60580.0
) ON CONFLICT (barcode) DO NOTHING;

-- C., &
Shaw, P. A. The English
language: A historic... (1 nusxa, 60,580 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C., &
Shaw, P. A. The English
language: A historical
introduction (3rd ed.),
Cambridge University
Press, 2014',
  'Barber, C., Beal, J',
  'Ingliz tili',
  '97899430000333',
  'Zal: 1 | Javon: A | Tokcha: 333',
  TRUE,
  '2026/17-93',
  0,
  60580.0
) ON CONFLICT (barcode) DO NOTHING;

-- C., &
Shaw, P. A. The English
language: A historic... (1 nusxa, 60,580 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C., &
Shaw, P. A. The English
language: A historical
introduction (3rd ed.),
Cambridge University
Press, 2015',
  'Barber, C., Beal, J',
  'Ingliz tili',
  '97899430000334',
  'Zal: 1 | Javon: A | Tokcha: 334',
  TRUE,
  '2026/17-94',
  0,
  60580.0
) ON CONFLICT (barcode) DO NOTHING;

-- C., &
Shaw, P. A. The English
language: A historic... (1 nusxa, 60,580 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'C., &
Shaw, P. A. The English
language: A historical
introduction (3rd ed.),
Cambridge University
Press, 2016',
  'Barber, C., Beal, J',
  'Ingliz tili',
  '97899430000335',
  'Zal: 1 | Javon: A | Tokcha: 335',
  TRUE,
  '2026/17-95',
  0,
  60580.0
) ON CONFLICT (barcode) DO NOTHING;

-- 2023. Database
Principles and
Technologies: Based ... (5 nusxa, 83,264 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '2023. Database
Principles and
Technologies: Based on
Huawei GaussDB',
  'Huawei Technologies Co.,
Ltd',
  'Huquqshunoslik',
  '97899430000336',
  'Zal: 1 | Javon: A | Tokcha: 336',
  TRUE,
  '2026/17-96, 2026/17-97, 2026/17-98 (+2 ta)',
  0,
  83264.0
) ON CONFLICT (barcode) DO NOTHING;

-- Machine
Learning with Python:
Principles and Pract... (20 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Machine
Learning with Python:
Principles and Practical
Techniques. 2025,
Published by Cmabridge
University Press.',
  'Patreek Bhatia',
  'Axborot texnologiyalari',
  '97899430000337',
  'Zal: 1 | Javon: A | Tokcha: 337',
  TRUE,
  '2026/18-1, 2026/18-2, 2026/18-3 (+17 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- “Full
Stack Web Development”... (25 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '“Full
Stack Web Development”',
  'Philip Ackermann',
  'Axborot texnologiyalari',
  '97899430000338',
  'Zal: 1 | Javon: A | Tokcha: 338',
  TRUE,
  '2026/18-21, 2026/18-22, 2026/18-23 (+22 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Hernandez.
Database Design for Mere
Mortals® A Han... (9 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Hernandez.
Database Design for Mere
Mortals® A Hands-on
Guide to Relational
Database Design. 4th
Edition.',
  'Michael J',
  'Huquqshunoslik',
  '97899430000339',
  'Zal: 1 | Javon: A | Tokcha: 339',
  TRUE,
  '2026/18-46, 2026/18-47, 2026/18-48 (+6 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Hernandez.
Database Design for Mere
Mortals® A Han... (1 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Hernandez.
Database Design for Mere
Mortals® A Hands-on
Guide to Relational
Database Design.4th
Edition.',
  'Michael J',
  'Huquqshunoslik',
  '97899430000340',
  'Zal: 1 | Javon: A | Tokcha: 340',
  TRUE,
  '2026/18-52',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Oscar Levin// Discrete Mathematics an open introdu... (10 nusxa, 73,194 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Oscar Levin// Discrete Mathematics an open introduction fourth edition, CRC Press is an imprint of Taylor & Francis Group, LLC',
  'Noma'lum',
  'Matematika',
  '97899430000341',
  'Zal: 1 | Javon: A | Tokcha: 341',
  TRUE,
  '2026/18-56, 2026/18-57, 2026/18-58 (+7 ta)',
  0,
  73194.0
) ON CONFLICT (barcode) DO NOTHING;

-- Zemach (2009) Academic writing from paragraph to e... (5 nusxa, 56,340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Zemach (2009) Academic writing from paragraph to essay,
Macmillan',
  'Drothy E',
  'Huquqshunoslik',
  '97899430000342',
  'Zal: 1 | Javon: A | Tokcha: 342',
  TRUE,
  '2026/18-66, 2026/18-67, 2026/18-68 (+2 ta)',
  0,
  56340.0
) ON CONFLICT (barcode) DO NOTHING;

-- Bruce E., Ron L.,Calculus.
12e. Boston, USA.... (20 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Bruce E., Ron L.,Calculus.
12e. Boston, USA.',
  'Noma'lum',
  'Matematika',
  '97899430000343',
  'Zal: 1 | Javon: A | Tokcha: 343',
  TRUE,
  '2026/18-71, 2026/18-72, 2026/18-73 (+17 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Sahu //
Introduction to Probability,
Statistics & ... (10 nusxa, 79,572 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sahu //
Introduction to Probability,
Statistics & R under
exclusive license to
Springer Nature
Switzerland AG',
  'Sujit K',
  'Huquqshunoslik',
  '97899430000344',
  'Zal: 1 | Javon: A | Tokcha: 344',
  TRUE,
  '2026/18-91, 2026/18-92, 2026/18-93 (+7 ta)',
  0,
  79572.0
) ON CONFLICT (barcode) DO NOTHING;

-- English for
Information Technology
Book 1. Pearson... (5 nusxa, 69,696 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'English for
Information Technology
Book 1. Pearson Longman,
UK',
  'Maja Olejniczak, series
editor David Bonamy P.
(2019)',
  'Ingliz tili',
  '97899430000345',
  'Zal: 1 | Javon: A | Tokcha: 345',
  TRUE,
  '2026/19-1, 2026/19-2, 2026/19-3 (+2 ta)',
  0,
  69696.0
) ON CONFLICT (barcode) DO NOTHING;

-- Mo‘minov va
boshqalar. Practical
Course of Transla... (15 nusxa, 57,612 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mo‘minov va
boshqalar. Practical
Course of Translation,
Volume I, II.',
  'O',
  'Huquqshunoslik',
  '97899430000346',
  'Zal: 1 | Javon: A | Tokcha: 346',
  TRUE,
  '2026/19-6, 2026/19-7, 2026/19-8 (+12 ta)',
  0,
  57612.0
) ON CONFLICT (barcode) DO NOTHING;

-- Richards.
Approaches and Methods
in Language Teach... (1 nusxa, 56,340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Richards.
Approaches and Methods
in Language Teaching.
Cambridge University
Press, 2001',
  'Jack C',
  'Pedagogika',
  '97899430000347',
  'Zal: 1 | Javon: A | Tokcha: 347',
  TRUE,
  '2026/19-21',
  0,
  56340.0
) ON CONFLICT (barcode) DO NOTHING;

-- Richards.
Approaches and Methods
in Language Teach... (1 nusxa, 56,340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Richards.
Approaches and Methods
in Language Teaching.
Cambridge University
Press, 2002',
  'Jack C',
  'Pedagogika',
  '97899430000348',
  'Zal: 1 | Javon: A | Tokcha: 348',
  TRUE,
  '2026/19-22',
  0,
  56340.0
) ON CONFLICT (barcode) DO NOTHING;

-- Richards.
Approaches and Methods
in Language Teach... (1 nusxa, 56,340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Richards.
Approaches and Methods
in Language Teaching.
Cambridge University
Press, 2003',
  'Jack C',
  'Pedagogika',
  '97899430000349',
  'Zal: 1 | Javon: A | Tokcha: 349',
  TRUE,
  '2026/19-23',
  0,
  56340.0
) ON CONFLICT (barcode) DO NOTHING;

-- Richards.
Approaches and Methods
in Language Teach... (1 nusxa, 56,340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Richards.
Approaches and Methods
in Language Teaching.
Cambridge University
Press, 2004',
  'Jack C',
  'Pedagogika',
  '97899430000350',
  'Zal: 1 | Javon: A | Tokcha: 350',
  TRUE,
  '2026/19-24',
  0,
  56340.0
) ON CONFLICT (barcode) DO NOTHING;

-- Richards.
Approaches and Methods
in Language Teach... (1 nusxa, 56,340 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Richards.
Approaches and Methods
in Language Teaching.
Cambridge University
Press, 2005',
  'Jack C',
  'Pedagogika',
  '97899430000351',
  'Zal: 1 | Javon: A | Tokcha: 351',
  TRUE,
  '2026/19-25',
  0,
  56340.0
) ON CONFLICT (barcode) DO NOTHING;

-- Modern
Statistics with R (2025).
Second edition. |... (10 nusxa, 134,304 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Modern
Statistics with R (2025).
Second edition. | Boca
Raton, FL : CRC Press.',
  'Måns Thulin',
  'Huquqshunoslik',
  '97899430000352',
  'Zal: 1 | Javon: A | Tokcha: 352',
  TRUE,
  '2026/19-26, 2026/19-27, 2026/19-28 (+7 ta)',
  0,
  134304.0
) ON CONFLICT (barcode) DO NOTHING;

-- Grammar
for IELTS. Cambridge
University Press, 200... (1 nusxa, 68,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Grammar
for IELTS. Cambridge
University Press, 2007',
  'Diana Hopkins with
Pauline Cullen',
  'Ingliz tili',
  '97899430000353',
  'Zal: 1 | Javon: A | Tokcha: 353',
  TRUE,
  '2026/19-36',
  0,
  68000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Grammar
for IELTS. Cambridge
University Press, 200... (1 nusxa, 68,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Grammar
for IELTS. Cambridge
University Press, 2008',
  'Diana Hopkins with
Pauline Cullen',
  'Ingliz tili',
  '97899430000354',
  'Zal: 1 | Javon: A | Tokcha: 354',
  TRUE,
  '2026/19-37',
  0,
  68000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Grammar
for IELTS. Cambridge
University Press, 200... (1 nusxa, 68,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Grammar
for IELTS. Cambridge
University Press, 2009',
  'Diana Hopkins with
Pauline Cullen',
  'Ingliz tili',
  '97899430000355',
  'Zal: 1 | Javon: A | Tokcha: 355',
  TRUE,
  '2026/19-38',
  0,
  68000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Grammar
for IELTS. Cambridge
University Press, 201... (1 nusxa, 68,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Grammar
for IELTS. Cambridge
University Press, 2010',
  'Diana Hopkins with
Pauline Cullen',
  'Ingliz tili',
  '97899430000356',
  'Zal: 1 | Javon: A | Tokcha: 356',
  TRUE,
  '2026/19-39',
  0,
  68000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Grammar
for IELTS. Cambridge
University Press, 201... (1 nusxa, 68,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Grammar
for IELTS. Cambridge
University Press, 2011',
  'Diana Hopkins with
Pauline Cullen',
  'Ingliz tili',
  '97899430000357',
  'Zal: 1 | Javon: A | Tokcha: 357',
  TRUE,
  '2026/19-40',
  0,
  68000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Methods
of Teaching. Tashkent китоб номи асли  D. ... (5 nusxa, 61,640 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Methods
of Teaching. Tashkent китоб номи асли  D. B. Agzamov  ENGLISH TEACHING METHODOLOGY',
  'счёт фактурада Agzamova D.B',
  'Pedagogika',
  '97899430000358',
  'Zal: 1 | Javon: A | Tokcha: 358',
  TRUE,
  '2026/19-41, 2026/19-42, 2026/19-43 (+2 ta)',
  0,
  61640.0
) ON CONFLICT (barcode) DO NOTHING;

-- Thompson
(author) & Dean Ford
(author) Basic Elect... (5 nusxa, 86,020 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Thompson
(author) & Dean Ford
(author) Basic Electricity
and Electronics for
Control_ Fundamentals
and Applications (2023,
ISA - International Society
of Automation).',
  'Lawrence M',
  'Huquqshunoslik',
  '97899430000359',
  'Zal: 1 | Javon: A | Tokcha: 359',
  TRUE,
  '2026/19-46, 2026/19-47, 2026/19-48 (+2 ta)',
  0,
  86020.0
) ON CONFLICT (barcode) DO NOTHING;

-- E., McNamara, M. J., & Rabel, W. H.
2022y. Princip... (5 nusxa, 185,608 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'E., McNamara, M. J., & Rabel, W. H.
2022y. Principles of risk management and insurance (Global ed.).
Pearson Education Limited.',
  'Rejda, G',
  'Jahon iqtisodiyoti',
  '97899430000360',
  'Zal: 1 | Javon: A | Tokcha: 360',
  TRUE,
  '2026/19-51, 2026/19-52, 2026/19-53 (+2 ta)',
  0,
  185608.0
) ON CONFLICT (barcode) DO NOTHING;

-- Database System
Concepts (7th ed.).
McGraw-Hill.... (25 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Database System
Concepts (7th ed.).
McGraw-Hill.',
  'Silberschatz, A., Korth, H.
F., & Sudarshan, S.
(2020)',
  'Huquqshunoslik',
  '97899430000361',
  'Zal: 1 | Javon: A | Tokcha: 361',
  TRUE,
  '2026/19-56, 2026/19-57, 2026/19-58 (+22 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Mikroiqtisodiyot
Darslik... (5 nusxa, 183,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Mikroiqtisodiyot
Darslik',
  'B.T.Salimov,
M.S.Yusupov,
B.B.Salimov',
  'Jahon iqtisodiyoti',
  '97899430000362',
  'Zal: 1 | Javon: A | Tokcha: 362',
  TRUE,
  '2026/20-1, 2026/20-2, 2026/20-3 (+2 ta)',
  0,
  183000.0
) ON CONFLICT (barcode) DO NOTHING;

-- S. Institutsional
iqtisodiyot... (5 nusxa, 162,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'S. Institutsional
iqtisodiyot',
  'Oblomuradov N.
N., Ochilov I',
  'Jahon iqtisodiyoti',
  '97899430000363',
  'Zal: 1 | Javon: A | Tokcha: 363',
  TRUE,
  '2026/20-6, 2026/20-7, 2026/20-8 (+2 ta)',
  0,
  162500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Soliq va Soliqqa
tortish... (5 nusxa, 164,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Soliq va Soliqqa
tortish',
  'A.
Taniyev, S.
Alikulov,Z.
Axrorov,
Sh.Tuychiyev',
  'Huquqshunoslik',
  '97899430000364',
  'Zal: 1 | Javon: A | Tokcha: 364',
  TRUE,
  '2026/20-11, 2026/20-12, 2026/20-13 (+2 ta)',
  0,
  164800.0
) ON CONFLICT (barcode) DO NOTHING;

-- N.I.Iminovа Rаqаmli
Iqtisodiyot vа
Innovаtsiyа... (5 nusxa, 158,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'N.I.Iminovа Rаqаmli
Iqtisodiyot vа
Innovаtsiyа',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000365',
  'Zal: 1 | Javon: A | Tokcha: 365',
  TRUE,
  '2026/20-16, 2026/20-17, 2026/20-18 (+2 ta)',
  0,
  158000.0
) ON CONFLICT (barcode) DO NOTHING;

-- B.B.
Berkinov,
O.Q.Xatamov Ekonometrika... (5 nusxa, 135,900 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'B.B.
Berkinov,
O.Q.Xatamov Ekonometrika',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000366',
  'Zal: 1 | Javon: A | Tokcha: 366',
  TRUE,
  '2026/20-21, 2026/20-22, 2026/20-23 (+2 ta)',
  0,
  135900.0
) ON CONFLICT (barcode) DO NOTHING;

-- A.B.Taniyev ,
S.A.Alikulov,
I.S.Shukurov,
R.X.Kush... (10 nusxa, 154,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A.B.Taniyev ,
S.A.Alikulov,
I.S.Shukurov,
R.X.Kushatov,
O.M.Pardayeva  Biznesga kirish',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000367',
  'Zal: 1 | Javon: A | Tokcha: 367',
  TRUE,
  '2026/20-26, 2026/20-27, 2026/20-28 (+7 ta)',
  0,
  154800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xulq-atvor
iqtisodiyoti
Kasimov A.A.... (5 nusxa, 145,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xulq-atvor
iqtisodiyoti
Kasimov A.A.',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000368',
  'Zal: 1 | Javon: A | Tokcha: 368',
  TRUE,
  '2026/20-31, 2026/20-32, 2026/20-33 (+2 ta)',
  0,
  145800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Иктисодий
таълимотлар
тарихи 1- китоб... (5 nusxa, 145,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Иктисодий
таълимотлар
тарихи 1- китоб',
  'Ташматов Ш',
  'Huquqshunoslik',
  '97899430000369',
  'Zal: 1 | Javon: A | Tokcha: 369',
  TRUE,
  '2026/20-41, 2026/20-42, 2026/20-43 (+2 ta)',
  0,
  145000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Iqtisodiyot
nazariyasi 1-kitob... (5 nusxa, 185,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Iqtisodiyot
nazariyasi 1-kitob',
  'Shodmonov SH',
  'Jahon iqtisodiyoti',
  '97899430000370',
  'Zal: 1 | Javon: A | Tokcha: 370',
  TRUE,
  '2026/20-46, 2026/20-47, 2026/20-48 (+2 ta)',
  0,
  185000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Иктисодий
таълимотлар
тарихи 2- китоб... (5 nusxa, 145,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Иктисодий
таълимотлар
тарихи 2- китоб',
  'Ташматов Ш',
  'Huquqshunoslik',
  '97899430000371',
  'Zal: 1 | Javon: A | Tokcha: 371',
  TRUE,
  '2026/20-51, 2026/20-52, 2026/20-53 (+2 ta)',
  0,
  145000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Iqtisodiyot
nazariyasi 2-kitob... (5 nusxa, 185,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Iqtisodiyot
nazariyasi 2-kitob',
  'Shodmonov SH',
  'Jahon iqtisodiyoti',
  '97899430000372',
  'Zal: 1 | Javon: A | Tokcha: 372',
  TRUE,
  '2026/20-56, 2026/20-57, 2026/20-58 (+2 ta)',
  0,
  185000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ibragimova
Shahnoza
Turgunovna Business English... (5 nusxa, 158,400 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ibragimova
Shahnoza
Turgunovna Business English',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000373',
  'Zal: 1 | Javon: A | Tokcha: 373',
  TRUE,
  '2026/20-61, 2026/20-62, 2026/20-63 (+2 ta)',
  0,
  158400.0
) ON CONFLICT (barcode) DO NOTHING;

-- Z.Sagdillayeva, I.
Choriyev, S.
Hamidova, U.
Yo‘ld... (5 nusxa, 176,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Z.Sagdillayeva, I.
Choriyev, S.
Hamidova, U.
Yo‘ldasheva Iqtisodiy tahlil',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000374',
  'Zal: 1 | Javon: A | Tokcha: 374',
  TRUE,
  '2026/20-66, 2026/20-67, 2026/20-68 (+2 ta)',
  0,
  176500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Soliqlar va soliqqa
tortish (4-modul).
Yuridik sha... (5 nusxa, 189,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Soliqlar va soliqqa
tortish (4-modul).
Yuridik shaxslarni
soliqqa tortish
O.A. Shodiyev.',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000375',
  'Zal: 1 | Javon: A | Tokcha: 375',
  TRUE,
  '2026/20-71, 2026/20-72, 2026/20-73 (+2 ta)',
  0,
  189500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Inson huquqi : darslik... (5 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Inson huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000376',
  'Zal: 1 | Javon: A | Tokcha: 376',
  TRUE,
  '2026/20-76, 2026/20-77, 2026/20-78 (+2 ta)',
  0,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- M G''aniyeva Inklyuziv ta''lim gospital pedagogika... (25 nusxa, 411,264 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'M G''aniyeva Inklyuziv ta''lim gospital pedagogika.            O`quv qo`llanma',
  'Noma'lum',
  'Pedagogika',
  '97899430000377',
  'Zal: 1 | Javon: A | Tokcha: 377',
  TRUE,
  '2026/21-1, 2026/21-2, 2026/21-3 (+22 ta)',
  0,
  411264.0
) ON CONFLICT (barcode) DO NOTHING;

-- R. Abdurazzoqov,    B.F. Abduraximov  Simmetrik ka... (25 nusxa, 209,664 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'R. Abdurazzoqov,    B.F. Abduraximov  Simmetrik kalitli shifrlash algoritmlarining  nochiziqli komponenlarini tasniflash  va shakllantirishda intelektual algoritmlarni qo`llash masalalar.i Monografiya',
  'J',
  'Axborot texnologiyalari',
  '97899430000378',
  'Zal: 1 | Javon: A | Tokcha: 378',
  TRUE,
  '2026/21-26, 2026/21-27, 2026/21-28 (+22 ta)',
  0,
  209664.0
) ON CONFLICT (barcode) DO NOTHING;

-- Rixsiboyev Transport - logistika tizimining iqtiso... (25 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Rixsiboyev Transport - logistika tizimining iqtisodiy mexanizmini takomillashtirish. Monografiya',
  'N.A',
  'Huquqshunoslik',
  '97899430000379',
  'Zal: 1 | Javon: A | Tokcha: 379',
  TRUE,
  '2026/21-51, 2026/21-52, 2026/21-53 (+22 ta)',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- NISHANOV SARVAR
YULDIBOY O’G’LI
YOLG’ON VA ALDOV
P... (25 nusxa, 209,664 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'NISHANOV SARVAR
YULDIBOY O’G’LI
YOLG’ON VA ALDOV
PSIXOLOGIYASINI
FENOMENOLOGIK
XUSUSIYATLARI
Monografiya',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000380',
  'Zal: 1 | Javon: A | Tokcha: 380',
  TRUE,
  '2026/21-76, 2026/21-77, 2026/21-78 (+22 ta)',
  0,
  209664.0
) ON CONFLICT (barcode) DO NOTHING;

-- BOBOKULOV
SHOXNAZAR
OCHILOVICH    BARQAROR
RIVOJLA... (25 nusxa, 342,720 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'BOBOKULOV
SHOXNAZAR
OCHILOVICH    BARQAROR
RIVOJLANISH
SHAROITIDA YERLARNI
MUHOFAZA QILISH VA
ULARDAN
FOYDALANISHNI
HUQUQIY TARTIBGA
SOLISHNING DOLZARB
MASALALARI
MONOGRAFIYA',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000381',
  'Zal: 1 | Javon: A | Tokcha: 381',
  TRUE,
  '2026/22-1, 2026/22-2, 2026/22-3 (+22 ta)',
  0,
  342720.0
) ON CONFLICT (barcode) DO NOTHING;

-- Z.О‘LMАSХО‘JАYEV   FАLSАFА DARSLIK... (25 nusxa, 356,832 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Z.О‘LMАSХО‘JАYEV   FАLSАFА DARSLIK',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000382',
  'Zal: 1 | Javon: A | Tokcha: 382',
  TRUE,
  '2026/22-26, 2026/22-27, 2026/22-28 (+22 ta)',
  0,
  356832.0
) ON CONFLICT (barcode) DO NOTHING;

-- O‘LMASXO‘JAYEV  N.Q. XUSANOVA FАLSАFА (2-qism) О‘Q... (25 nusxa, 209,664 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O‘LMASXO‘JAYEV  N.Q. XUSANOVA FАLSАFА (2-qism) О‘QUV QО‘LLАNMА',
  'Z.A',
  'Huquqshunoslik',
  '97899430000383',
  'Zal: 1 | Javon: A | Tokcha: 383',
  TRUE,
  '2026/22-51, 2026/22-52, 2026/22-53 (+22 ta)',
  0,
  209664.0
) ON CONFLICT (barcode) DO NOTHING;

-- A.  Abdukhafizova Law in context (study guyde)    ... (25 nusxa, 403,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A.  Abdukhafizova Law in context (study guyde)    счёт фактурада  шу номда FOREIGN LANGUAGE  FOR LAWYERS II ENGLISH LANGUAGE)',
  'N',
  'Huquqshunoslik',
  '97899430000384',
  'Zal: 1 | Javon: A | Tokcha: 384',
  TRUE,
  '2026/22-76, 2026/22-77, 2026/22-78 (+22 ta)',
  0,
  403200.0
) ON CONFLICT (barcode) DO NOTHING;

-- А.  Улмасхужаев , К. У. Саидова ФИЛОСОФИЯ учебник... (25 nusxa, 435,456 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'А.  Улмасхужаев , К. У. Саидова ФИЛОСОФИЯ учебник',
  'З',
  'Huquqshunoslik',
  '97899430000385',
  'Zal: 1 | Javon: A | Tokcha: 385',
  TRUE,
  '2026/23-1, 2026/23-2, 2026/23-3 (+22 ta)',
  0,
  435456.0
) ON CONFLICT (barcode) DO NOTHING;

-- А.  Улмасхужаев ФИЛОСОФИЯ учебное пособие... (25 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'А.  Улмасхужаев ФИЛОСОФИЯ учебное пособие',
  'З',
  'Huquqshunoslik',
  '97899430000386',
  'Zal: 1 | Javon: A | Tokcha: 386',
  TRUE,
  '2026/23-26, 2026/23-27, 2026/23-28 (+22 ta)',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- MIRZAYEVA, Z. O‘LMASXO‘JAYEV, N.N. OLIMOV AXBOROTK... (25 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'MIRZAYEVA, Z. O‘LMASXO‘JAYEV, N.N. OLIMOV AXBOROTKOMMUNIKATSIYA TEXNOLOGIYALARI O‘QUV QO‘LLAMNA',
  'M.B',
  'Huquqshunoslik',
  '97899430000387',
  'Zal: 1 | Javon: A | Tokcha: 387',
  TRUE,
  '2026/23-51, 2026/23-52, 2026/23-53 (+22 ta)',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- MURODOV ADHAM
ILHOM OʻGʻLI          JADIDLAR
ILMIY... (25 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'MURODOV ADHAM
ILHOM OʻGʻLI          JADIDLAR
ILMIY MEROSI ASOSIDA
OLIY TA’LIM
TASHKILOTLARI
TALABALARINI KASBIY
KO‘NIKMALARINI
RIVOJLANTIRISHNING
TARIXIY AHAMIYATI
(Monografiya)',
  'Noma'lum',
  'Tarix',
  '97899430000388',
  'Zal: 1 | Javon: A | Tokcha: 388',
  TRUE,
  '2026/23-76, 2026/23-77, 2026/23-78 (+22 ta)',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- ALIMOVA SOFIYA
ROZUMBAYEVNA BIZNES
JARAYONLARDA
IN... (24 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'ALIMOVA SOFIYA
ROZUMBAYEVNA BIZNES
JARAYONLARDA
INNOVATSION
LOYIHALARNI
MOLIYALASHTIRISH
MEXANIZMLARINI
TAKOMILLASHTIRISH
MONOGRAFIYA',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000389',
  'Zal: 1 | Javon: A | Tokcha: 389',
  TRUE,
  '2026/24-1, 2026/24-2, 2026/24-3 (+21 ta)',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- ... (1 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000390',
  'Zal: 1 | Javon: A | Tokcha: 390',
  TRUE,
  '2026/24-23',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- ENGLISH : READING
COMPREHENSION
BUSINESS AND
INNOV... (25 nusxa, 302,400 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'ENGLISH : READING
COMPREHENSION
BUSINESS AND
INNOVATIVE EDUCATION
FACULTY FOREIGN
LANGUAGES
DEPARTMENT счёт фактурада шу номда китоб асли бу номда D.  Sh. Nuriddinova ENGLISH : READING
COMPREHENSION  study guide',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000391',
  'Zal: 1 | Javon: A | Tokcha: 391',
  TRUE,
  '2026/24-26, 2026/24-27, 2026/24-28 (+22 ta)',
  0,
  302400.0
) ON CONFLICT (barcode) DO NOTHING;

-- ALLABERGANOV
SIROJALI SAHATOVICH
TIJORAT BANKLARI
... (25 nusxa, 231,840 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'ALLABERGANOV
SIROJALI SAHATOVICH
TIJORAT BANKLARI
RESURS BAZASINING
BARQARORLIGINI
TA’MINLASH YO‘LLARI o`quv qo`llanma',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000392',
  'Zal: 1 | Javon: A | Tokcha: 392',
  TRUE,
  '2026/24-51, 2026/24-52, 2026/24-53 (+22 ta)',
  0,
  231840.0
) ON CONFLICT (barcode) DO NOTHING;

-- S.  Biznes kommunikatsiya. O`quv qo`llanma... (25 nusxa, 420,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'S.  Biznes kommunikatsiya. O`quv qo`llanma',
  'Allaberganov S',
  'Huquqshunoslik',
  '97899430000393',
  'Zal: 1 | Javon: A | Tokcha: 393',
  TRUE,
  '2026/24-76, 2026/24-77, 2026/24-78 (+22 ta)',
  0,
  420000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Б. Юлдашев,  Д. П. Хашимова  Олий таълим тизимида ... (22 nusxa, 621,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Б. Юлдашев,  Д. П. Хашимова  Олий таълим тизимида интерфаол таълим усулларидан самарали фойдаланиш  ўқув методик қўлланма',
  'И',
  'Huquqshunoslik',
  '97899430000394',
  'Zal: 1 | Javon: A | Tokcha: 394',
  TRUE,
  '2026/24-101, 2026/24-102, 2026/24-103 (+19 ta)',
  0,
  621000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Charles van Marrewijk and Steven Brakman THE ECONO... (1 nusxa, 805,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Charles van Marrewijk and Steven Brakman THE ECONOMICS OF DEVELOPING AND EMERGING MARKETS',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000395',
  'Zal: 1 | Javon: A | Tokcha: 395',
  TRUE,
  '2026/25-1',
  978-1-107-61858-9,
  805000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Kenneth Winston Quantitave Risk and Potfolio Manag... (1 nusxa, 965,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kenneth Winston Quantitave Risk and Potfolio Management Theory and practice',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000396',
  'Zal: 1 | Javon: A | Tokcha: 396',
  TRUE,
  '2026/25-2',
  978-1-00-92904-5,
  965000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Bovee,  Jon V. Thill Business in Action Tenth edit... (1 nusxa, 1,547,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Bovee,  Jon V. Thill Business in Action Tenth edition',
  'Сourtland L',
  'Jahon iqtisodiyoti',
  '97899430000397',
  'Zal: 1 | Javon: A | Tokcha: 397',
  TRUE,
  '2026/25-3',
  978-1-292--72165-1,
  1547000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Paul Deitel  Harvey Deitel     C ++ How to program... (1 nusxa, 1,460,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Paul Deitel  Harvey Deitel     C ++ How to program An objeects - Natural Approach  Eleventh edition',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000398',
  'Zal: 1 | Javon: A | Tokcha: 398',
  TRUE,
  '2026/25-4',
  978-1-292--45998-1,
  1460000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Oliver Linton Financial Econometrcs Models and met... (1 nusxa, 840,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Oliver Linton Financial Econometrcs Models and methods',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000399',
  'Zal: 1 | Javon: A | Tokcha: 399',
  TRUE,
  '2026/25-5',
  978-1-316--63033-1,
  840000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Christopher Decker Second Edition  MODERN ECONOMIC... (1 nusxa, 840,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Christopher Decker Second Edition  MODERN ECONOMIC REGULATION An introduction to theory and practice',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000400',
  'Zal: 1 | Javon: A | Tokcha: 400',
  TRUE,
  '2026/25-6',
  978-1-00-908773-5,
  840000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Yuval Noah Harari MONEY Vintage minis... (1 nusxa, 105,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Yuval Noah Harari MONEY Vintage minis',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000401',
  'Zal: 1 | Javon: A | Tokcha: 401',
  TRUE,
  '2026/25-7',
  978-1-78487-402-5,
  105000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jamie Bartlett How to talk to AI (and how not to) ... (1 nusxa, 205,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jamie Bartlett How to talk to AI (and how not to)  The instant Sunday Times bestseller  Jamie Bartlett is an expert guide Independent',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000402',
  'Zal: 1 | Javon: A | Tokcha: 402',
  TRUE,
  '2026/25-8',
  978-0-7535-6198-0,
  205000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Thomas Erikson  How to Effectively Recognize, Avoi... (1 nusxa, 205,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Thomas Erikson  How to Effectively Recognize, Avoid and Defend Yourself Against Toxic  People (and  Not Lose your mind)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000403',
  'Zal: 1 | Javon: A | Tokcha: 403',
  TRUE,
  '2026/25-9',
  978-1-250-862617,
  205000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Bill Burnett & Dave Evans Desing Your new Work Lif... (1 nusxa, 205,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Bill Burnett & Dave Evans Desing Your new Work Life',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000404',
  'Zal: 1 | Javon: A | Tokcha: 404',
  TRUE,
  '2026/25-10',
  978-1-529-19729-7,
  205000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Backhouse Brilliant in its insight and originality... (1 nusxa, 260,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Backhouse Brilliant in its insight and originality Times Higher Education The Penguin history of Economics New and Revised',
  'Roger E',
  'Jahon iqtisodiyoti',
  '97899430000405',
  'Zal: 1 | Javon: A | Tokcha: 405',
  TRUE,
  '2026/25-11',
  978-1-802-06301-1,
  260000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Nial Ferguson The Ascent of Money A Financial Hist... (1 nusxa, 260,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nial Ferguson The Ascent of Money A Financial History of the World',
  'Noma'lum',
  'Tarix',
  '97899430000406',
  'Zal: 1 | Javon: A | Tokcha: 406',
  TRUE,
  '2026/25-12',
  978-0-141-99026-2,
  260000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Julie Zhuo The Making of a manager what to do when... (1 nusxa, 200,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Julie Zhuo The Making of a manager what to do when everyone looks to you',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000407',
  'Zal: 1 | Javon: A | Tokcha: 407',
  TRUE,
  '2026/25-13',
  978-0-75355-289-6,
  200000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Thomas Erikson Surrounded by Psychopaths How to Pr... (1 nusxa, 220,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Thomas Erikson Surrounded by Psychopaths How to Protect Yourself from being Manilated and Exploited in Business (and in Life)',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000408',
  'Zal: 1 | Javon: A | Tokcha: 408',
  TRUE,
  '2026/25-14',
  978-1-250-78603-6,
  220000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Carmine Gallo Talk Like TED The 9 public- speaking... (1 nusxa, 220,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Carmine Gallo Talk Like TED The 9 public- speaking secrets of the world''s  top minds.',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000409',
  'Zal: 1 | Javon: A | Tokcha: 409',
  TRUE,
  '2026/25-15',
  978-1-250-06153-9,
  220000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jean Tirole Economics for the common good... (1 nusxa, 350,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jean Tirole Economics for the common good',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000410',
  'Zal: 1 | Javon: A | Tokcha: 410',
  TRUE,
  '2026/25-16',
  978-0-691-19225-3,
  350000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Thomas Erikson Surrounded by  Liars How to Stop Ha... (1 nusxa, 240,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Thomas Erikson Surrounded by  Liars How to Stop Half - Truths, Deception , and Gaslighting from Ruining Your Life',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000411',
  'Zal: 1 | Javon: A | Tokcha: 411',
  TRUE,
  '2026/25-17',
  978-1-250-33918-8,
  240000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Case, Ray C. Fair, Sharon M. Oster Principles of E... (1 nusxa, 1,216,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Case, Ray C. Fair, Sharon M. Oster Principles of Economics Fourteenth edition',
  'Karl E',
  'Jahon iqtisodiyoti',
  '97899430000412',
  'Zal: 1 | Javon: A | Tokcha: 412',
  TRUE,
  '2026/25-18',
  978-1-292-48847-6,
  1216000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Gregory Claeys,Marie le Mouel, Simone Tagliapietra... (1 nusxa, 464,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Gregory Claeys,Marie le Mouel, Simone Tagliapietra, Guntram B. Wolf Georg Zachmann The Macroeconomics of Decarbonisation Implication and Policies',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000413',
  'Zal: 1 | Javon: A | Tokcha: 413',
  TRUE,
  '2026/25-19',
  978-1-009-43839-1,
  464000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ian Mcleod Key Concepts in Law 2 nd edition... (1 nusxa, 680,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ian Mcleod Key Concepts in Law 2 nd edition',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000414',
  'Zal: 1 | Javon: A | Tokcha: 414',
  TRUE,
  '2026/25-20',
  978-1-4039-3210-5,
  680000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Clennon Doyle Abby Wambach Amanda Doyle We can Do ... (1 nusxa, 300,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Clennon Doyle Abby Wambach Amanda Doyle We can Do Hard Things answers to life''s 20 qvestions',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000415',
  'Zal: 1 | Javon: A | Tokcha: 415',
  TRUE,
  '2026/25-21',
  978-1-78504-576-9,
  300000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Scarborough Willam Henry Scott III Professor of En... (1 nusxa, 1,725,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Scarborough Willam Henry Scott III Professor of Entepreneurship Presbyterian Collge Essentials of Entrepreneurship and  Small Business Management Tenth Edition',
  'Norman M',
  'Jahon iqtisodiyoti',
  '97899430000416',
  'Zal: 1 | Javon: A | Tokcha: 416',
  TRUE,
  '2026/25-22',
  978-1-292-48267-5,
  1725000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Zimbardo Robert  L Johnson, Vivivan McCann Hamiton... (1 nusxa, 1,790,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Zimbardo Robert  L Johnson, Vivivan McCann Hamiton PSYCHOLOGY: Core Consepts Seventh edition',
  'Philip G',
  'Huquqshunoslik',
  '97899430000417',
  'Zal: 1 | Javon: A | Tokcha: 417',
  TRUE,
  '2026/25-23',
  978-1-292-02124-9,
  1790000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ray Fells & Noa Sheer Efective negotiation from Re... (1 nusxa, 1,110,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ray Fells & Noa Sheer Efective negotiation from Research to Resuits 4 th edition',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000418',
  'Zal: 1 | Javon: A | Tokcha: 418',
  TRUE,
  '2026/25-24',
  978-1-108-70129-7,
  1110000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Rudd  A practical  Guide to  Macroeconomics... (1 nusxa, 535,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Rudd  A practical  Guide to  Macroeconomics',
  'Jeremy B',
  'Jahon iqtisodiyoti',
  '97899430000419',
  'Zal: 1 | Javon: A | Tokcha: 419',
  TRUE,
  '2026/25-25',
  978-1-108-70129-7,
  535000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jean Tiroli  Nobel Laureate in Economics  The Theo... (1 nusxa, 1,750,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jean Tiroli  Nobel Laureate in Economics  The Theory of Corporate finance',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000420',
  'Zal: 1 | Javon: A | Tokcha: 420',
  TRUE,
  '2026/25-26',
  978-0-691-12556-5,
  1750000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Green Simpson colllege Warren J Keegan Late, Pace ... (1 nusxa, 1,760,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Green Simpson colllege Warren J Keegan Late, Pace University Global Marketing Tenth edition',
  'Mark C',
  'Huquqshunoslik',
  '97899430000421',
  'Zal: 1 | Javon: A | Tokcha: 421',
  TRUE,
  '2026/25-27',
  978-1-292-30402-2,
  1760000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Arnold Tom L. Beauchamp Norman E. Bowie Ethikal Th... (1 nusxa, 930,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Arnold Tom L. Beauchamp Norman E. Bowie Ethikal Theory and Business',
  'Denis G',
  'Jahon iqtisodiyoti',
  '97899430000422',
  'Zal: 1 | Javon: A | Tokcha: 422',
  TRUE,
  '2026/25-28',
  978-1-108-42297-0,
  930000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Philip Kotler, Gary Armstrong Sridhar Balasubraman... (1 nusxa, 1,700,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Philip Kotler, Gary Armstrong Sridhar Balasubramanian Principles of Marketing Nineteenth edition',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000423',
  'Zal: 1 | Javon: A | Tokcha: 423',
  TRUE,
  '2026/25-29',
  978-1-292-44936-4,
  1700000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Pauline Weetman & Darren Jubb Ninth Edition Financ... (1 nusxa, 1,700,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Pauline Weetman & Darren Jubb Ninth Edition Financial and management Accounting an introduction',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000424',
  'Zal: 1 | Javon: A | Tokcha: 424',
  TRUE,
  '2026/25-30',
  978-1-292-45704-8,
  1700000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Michael Maschler, Eilon Solan, Shmuel Zamir  Secon... (1 nusxa, 930,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Michael Maschler, Eilon Solan, Shmuel Zamir  Second Edition   Game Theory',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000425',
  'Zal: 1 | Javon: A | Tokcha: 425',
  TRUE,
  '2026/25-31',
  978-1-107-00548-8,
  930000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Management and Cost Accounting  student Manual
​Tw... (1 nusxa, 860,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Management and Cost Accounting  student Manual
​Twelfth Edition (12th Edition)  
 Colin Drury, Mike Tayles',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000426',
  'Zal: 1 | Javon: A | Tokcha: 426',
  TRUE,
  '2026/25-32',
  978-1-473-79124-4,
  860000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Management and Cost Accounting  Twelfth Edition (1... (1 nusxa, 930,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Management and Cost Accounting  Twelfth Edition (12th Edition)  
​ Colin Drury, Mike Tayles  
​ 
​',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000427',
  'Zal: 1 | Javon: A | Tokcha: 427',
  TRUE,
  '2026/25-33',
   978-1-473-79125-1,
  930000.0
) ON CONFLICT (barcode) DO NOTHING;

-- The Political Economy of Education  
 Martin Carno... (1 nusxa, 895,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'The Political Economy of Education  
 Martin Carnoy  

​',
  'Noma'lum',
  'Pedagogika',
  '97899430000428',
  'Zal: 1 | Javon: A | Tokcha: 428',
  TRUE,
  '2026/25-34',
   978-1-009-36447-8,
  895000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Corporate Sustainability: Managing Responsible Bus... (1 nusxa, 805,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Corporate Sustainability: Managing Responsible Business in a Globalised World  
​ Second Edition  
​ Andreas Rasche, Mette Morsing, Jeremy Moon, Arno Kourula',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000429',
  'Zal: 1 | Javon: A | Tokcha: 429',
  TRUE,
  '2026/25-35',
   978-1-009-11492-9,
  805000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Industrial Organization: Markets and Strategies  
... (1 nusxa, 840,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Industrial Organization: Markets and Strategies  
​ Second Edition  
 Paul Belleflamme, Martin Peitz',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000430',
  'Zal: 1 | Javon: A | Tokcha: 430',
  TRUE,
  '2026/25-36',
   978-1-107-06997-8,
  840000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Borowiecki, Charles M. Gray, James Heilbrun  
​... (1 nusxa, 715,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Borowiecki, Charles M. Gray, James Heilbrun  
​',
  'The Economics of Art and Culture  
Third Edition   Karol J',
  'Jahon iqtisodiyoti',
  '97899430000431',
  'Zal: 1 | Javon: A | Tokcha: 431',
  TRUE,
  '2026/25-37',
   978-0-521-87030-6,
  715000.0
) ON CONFLICT (barcode) DO NOTHING;

-- ​ Managerial Economics: Problem-Solving in a Digit... (1 nusxa, 895,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '​ Managerial Economics: Problem-Solving in a Digital World  
​ Second Edition  
​ Nick Wilkinson  
​
​',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000432',
  'Zal: 1 | Javon: A | Tokcha: 432',
  TRUE,
  '2026/25-38',
  978-1-108-98450-8,
  895000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Modeling Monetary Economies Fifth Edition Bruce Ch... (1 nusxa, 852,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Modeling Monetary Economies Fifth Edition Bruce Champ, Scott Freeman, Joseph H. Haslag',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000433',
  'Zal: 1 | Javon: A | Tokcha: 433',
  TRUE,
  '2026/25-39',
  978-1-009-09650-8,
  852000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Integrated Digital Marketing in Practice Andrew Co... (1 nusxa, 715,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Integrated Digital Marketing in Practice Andrew Corcoran',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000434',
  'Zal: 1 | Javon: A | Tokcha: 434',
  TRUE,
  '2026/25-40',
  978-1-00-920437-8,
  715000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Artificial Intelligence: A Guide to Intelligent Sy... (1 nusxa, 1,750,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Artificial Intelligence: A Guide to Intelligent Systems  Fourth Edition Michael Negnevitsky',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000435',
  'Zal: 1 | Javon: A | Tokcha: 435',
  TRUE,
  '2026/25-41',
  978-1-292-73085-1,
  1750000.0
) ON CONFLICT (barcode) DO NOTHING;

-- When Everyone Knows That Everyone Knows… Steven Pi... (1 nusxa, 330,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'When Everyone Knows That Everyone Knows… Steven Pinker',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000436',
  'Zal: 1 | Javon: A | Tokcha: 436',
  TRUE,
  '2026/25-42',
  978-0-241-61883-7,
  330000.0
) ON CONFLICT (barcode) DO NOTHING;

-- ​Writing Research Papers: A Complete Guide   Sixte... (1 nusxa, 1,393,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '​Writing Research Papers: A Complete Guide   Sixteenth Edition  James D. Lester, James D. Lester, Jr',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000437',
  'Zal: 1 | Javon: A | Tokcha: 437',
  TRUE,
  '2026/25-43',
  978-1-292-74264-9,
  1393000.0
) ON CONFLICT (barcode) DO NOTHING;

-- The Diary of a CEO: The 33 Laws of Business & Life... (1 nusxa, 190,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'The Diary of a CEO: The 33 Laws of Business & Life  Steven Bartlett',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000438',
  'Zal: 1 | Javon: A | Tokcha: 438',
  TRUE,
  '2026/25-44',
  978-1-529-14652-3,
  190000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Designing Your Life: Build the Perfect Career, Ste... (1 nusxa, 220,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Designing Your Life: Build the Perfect Career, Step by Step Bill Burnett & Dave Evans',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000439',
  'Zal: 1 | Javon: A | Tokcha: 439',
  TRUE,
  '2026/25-45',
  978-1-107-00548-8,
  220000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Our Final Invention: Artificial Intelligence and t... (1 nusxa, 190,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Our Final Invention: Artificial Intelligence and the End of the Human Era   James Barrat',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000440',
  'Zal: 1 | Javon: A | Tokcha: 440',
  TRUE,
  '2026/25-46',
  978-1-52943-462-0,
  190000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Research Methods in Business Studies  Fifth Editio... (1 nusxa, 750,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Research Methods in Business Studies  Fifth Edition  
 Pervez Ghauri, Kjell Grønhaug, Roger Strange',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000441',
  'Zal: 1 | Javon: A | Tokcha: 441',
  TRUE,
  '2026/25-47',
  978-1-108-70824-1,
  750000.0
) ON CONFLICT (barcode) DO NOTHING;

-- The Economics of Platforms: Concepts and Strategy ... (1 nusxa, 482,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'The Economics of Platforms: Concepts and Strategy   Paul Belleflamme and Martin Peitz',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000442',
  'Zal: 1 | Javon: A | Tokcha: 442',
  TRUE,
  '2026/25-48',
  978-1-108-71074-9,
  482000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Essential  Managers Management Handbook  New Editi... (1 nusxa, 930,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Essential  Managers Management Handbook  New Edition',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000443',
  'Zal: 1 | Javon: A | Tokcha: 443',
  TRUE,
  '2026/25-49',
  978-0-2415-1579-2,
  930000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Critical Thinking Skills: Effective Analysis, Argu... (1 nusxa, 930,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Critical Thinking Skills: Effective Analysis, Argument and Reflection   4th Edition  
​ Stella Cottrell  
​ Study Skills',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000444',
  'Zal: 1 | Javon: A | Tokcha: 444',
  TRUE,
  '2026/25-50',
  978-1-3503-2260-8,
  930000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Financial Markets and Institutions: A European Per... (1 nusxa, 820,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Financial Markets and Institutions: A European Perspective Fourth Edition   Jakob de Haan, Dirk Schoenmaker, Peter Wierts',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000445',
  'Zal: 1 | Javon: A | Tokcha: 445',
  TRUE,
  '2026/25-51',
  978-1-108-71392-4,
  820000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Entrepreneurial Finance: The Art and Science of Gr... (1 nusxa, 770,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Entrepreneurial Finance: The Art and Science of Growing Ventures  
 Luisa Alemany and Job J. Andreoli',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000446',
  'Zal: 1 | Javon: A | Tokcha: 446',
  TRUE,
  '2026/25-52',
  978-1-108-43185-9,
  770000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Sargent and John Stachurski  
 Structural Analysis... (1 nusxa, 553,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sargent and John Stachurski  
 Structural Analysis in the Social Sciences 53',
  'Economic Networks: Theory and Computation  
 Thomas J',
  'Huquqshunoslik',
  '97899430000447',
  'Zal: 1 | Javon: A | Tokcha: 447',
  TRUE,
  '2026/25-53',
  978-1-00-945636-4,
  553000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Gregory Mankiw and Mark P. Taylor  
​ Sixth Editio... (1 nusxa, 1,070,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Gregory Mankiw and Mark P. Taylor  
​ Sixth Edition',
  'Microeconomics  
​ N',
  'Jahon iqtisodiyoti',
  '97899430000448',
  'Zal: 1 | Javon: A | Tokcha: 448',
  TRUE,
  '2026/25-54',
  978-1-4737-8700-1,
  1070000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Microeconomics for Managers: Principles and Applic... (1 nusxa, 1,785,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Microeconomics for Managers: Principles and Applications  
​ Richard B. McKenzie, D. Eric Schansberg, Dwight R. Lee  
 Fourth Edition',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000449',
  'Zal: 1 | Javon: A | Tokcha: 449',
  TRUE,
  '2026/25-55',
  978-1-009-50719-6,
  1785000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Key Concepts in Politics and International Relatio... (1 nusxa, 552,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Key Concepts in Politics and International Relations  Sekond edition
​ Andrew Heywood  
​',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000450',
  'Zal: 1 | Javon: A | Tokcha: 450',
  TRUE,
  '2026/25-56',
  978-1-137-48961-6,
  552000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Thinking, Fast and Slow  
 Daniel Kahneman... (1 nusxa, 265,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Thinking, Fast and Slow  
 Daniel Kahneman',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000451',
  'Zal: 1 | Javon: A | Tokcha: 451',
  TRUE,
  '2026/25-57',
  978-0-374-53355-7,
  265000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Studying Law  
​ Simon Askey & Ian McLeod  
​ Four... (1 nusxa, 580,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Studying Law  
​ Simon Askey & Ian McLeod  
​ Fourth Edition (Macmillan Study Skills)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000452',
  'Zal: 1 | Javon: A | Tokcha: 452',
  TRUE,
  '2026/25-58',
  978-1-137-41268-3,
  580000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Transnational Management: Text and Cases in Cross-... (1 nusxa, 893,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Transnational Management: Text and Cases in Cross-Border Management  
​Christopher A. Bartlett & Paul W. Beamish  
​ Eighth Edition',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000453',
  'Zal: 1 | Javon: A | Tokcha: 453',
  TRUE,
  '2026/25-59',
  978-1-108-43669-4,
  893000.0
) ON CONFLICT (barcode) DO NOTHING;

-- ​The Cambridge Handbook of Consumer Psychology  
​... (1 nusxa, 950,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '​The Cambridge Handbook of Consumer Psychology  
​ Cait Lamberton, Derek D. Rucker and Stephen A. Spiller  
​ Second Edition',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000454',
  'Zal: 1 | Javon: A | Tokcha: 454',
  TRUE,
  '2026/25-60',
  978-1-00-924396-4,
  950000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Routledge Handbook of Contemporary Central Asia  
... (1 nusxa, 760,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Routledge Handbook of Contemporary Central Asia  
 Rico Isaacs and Erica Marat  
​Routledge Handbooks',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000455',
  'Zal: 1 | Javon: A | Tokcha: 455',
  TRUE,
  '2026/25-61',
  978-1-032-05009-6,
  760000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Robbins, Timothy A. Judge  
​ Sixteenth Edition Gl... (1 nusxa, 1,420,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Robbins, Timothy A. Judge  
​ Sixteenth Edition Global Edition',
  '​Essentials of Organizational Behavior  
​ Stephen P',
  'Huquqshunoslik',
  '97899430000456',
  'Zal: 1 | Javon: A | Tokcha: 456',
  TRUE,
  '2026/25-62',
  978-1-292-48762-5,
  1420000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Java™ How to Program: Late Objects  
 Paul Deitel,... (1 nusxa, 1,690,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Java™ How to Program: Late Objects  
 Paul Deitel, Harvey Deitel  
​Eleventh Edition Global Edition',
  'Noma'lum',
  'Axborot texnologiyalari',
  '97899430000457',
  'Zal: 1 | Javon: A | Tokcha: 457',
  TRUE,
  '2026/25-63',
  978-1-292-27373-9,
  1690000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Economics of Healthcare  A Brief Introduction  
​A... (1 nusxa, 625,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Economics of Healthcare  A Brief Introduction  
​Andrew Friedson',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000458',
  'Zal: 1 | Javon: A | Tokcha: 458',
  TRUE,
  '2026/25-64',
  978-1-00-925843-2,
  625000.0
) ON CONFLICT (barcode) DO NOTHING;

-- International Business Strategy Rethinking the Fou... (1 nusxa, 805,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'International Business Strategy Rethinking the Foundations of Global Corporate Success  
​ Alain Verbeke and I. H. Ian Lee  
​ Third Edition',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000459',
  'Zal: 1 | Javon: A | Tokcha: 459',
  TRUE,
  '2026/25-65',
  978-1-108-73837-8,
  805000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Marketing  An IntroductionGary Armstrong, Philip K... (1 nusxa, 1,620,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Marketing  An IntroductionGary Armstrong, Philip Kotler, Sridhar Balasubramanian16th Edition (Global Edition)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000460',
  'Zal: 1 | Javon: A | Tokcha: 460',
  TRUE,
  '2026/25-66',
  978-1-292-72365-2,
  1620000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Supply Chain Management: Strategy, Planning, and O... (1 nusxa, 1,210,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Supply Chain Management: Strategy, Planning, and Operation Sunil Chopra  7th Edition (Global Edition',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000461',
  'Zal: 1 | Javon: A | Tokcha: 461',
  TRUE,
  '2026/25-67',
  )978-1-292-25789-1,
  1210000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Czinkota, Ilkka A. Ronkainen, Suraksha Gupta 9th E... (1 nusxa, 893,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Czinkota, Ilkka A. Ronkainen, Suraksha Gupta 9th Edition',
  'International Business  Michael R',
  'Jahon iqtisodiyoti',
  '97899430000462',
  'Zal: 1 | Javon: A | Tokcha: 462',
  TRUE,
  '2026/25-68',
  978-1108457002,
  893000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Data Analysis for Business, Economics, and Policy ... (1 nusxa, 895,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Data Analysis for Business, Economics, and Policy  Gábor Békés, Gábor Kézd',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000463',
  'Zal: 1 | Javon: A | Tokcha: 463',
  TRUE,
  '2026/25-69',
  i978-1-108-71620-8,
  895000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Natural Resource Economics: Analysis, Theory, and ... (1 nusxa, 770,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Natural Resource Economics: Analysis, Theory, and Applications Jon M. Conrad, Daniel Rondeau',
  'Noma'lum',
  'Jahon iqtisodiyoti',
  '97899430000464',
  'Zal: 1 | Javon: A | Tokcha: 464',
  TRUE,
  '2026/25-70',
  978-1108488037,
  770000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикасининг СУДЛАР тўғрисидаги қон... (50 nusxa, 30,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикасининг СУДЛАР тўғрисидаги қонуни',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000465',
  'Zal: 1 | Javon: A | Tokcha: 465',
  TRUE,
  '2026/26-1, 2026/26-2, 2026/26-3 (+47 ta)',
  978-0910-5006-4-0,
  30000.0
) ON CONFLICT (barcode) DO NOTHING;

-- O`zbekiston Respublikasining Jinoyat kodeksi ( 202... (60 nusxa, 70,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O`zbekiston Respublikasining Jinoyat kodeksi ( 2026 yil 20 sentyabrgaqcha  bo`lgan o`zgartirish va qo`shimchalar bilan)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000466',
  'Zal: 1 | Javon: A | Tokcha: 466',
  TRUE,
  '2026/26-51, 2026/26-52, 2026/26-53 (+57 ta)',
  978-9910-8291-5-4,
  70000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Конститутция Республики Узбекистан... (25 nusxa, 25,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Конститутция Республики Узбекистан',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000467',
  'Zal: 1 | Javon: A | Tokcha: 467',
  TRUE,
  '2026/27-1, 2026/27-2, 2026/27-3 (+22 ta)',
  978-9910-8601-4-0,
  25000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Уголовно процессуальный кодекс Республики Узбекист... (40 nusxa, 90,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Уголовно процессуальный кодекс Республики Узбекистан',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000468',
  'Zal: 1 | Javon: A | Tokcha: 468',
  TRUE,
  '2026/27-26, 2026/27-27, 2026/27-28 (+37 ta)',
  978-9910-8601-4-0,
  90000.0
) ON CONFLICT (barcode) DO NOTHING;

-- O`zbekiston Respublkasining Jinoyat -protsessual k... (60 nusxa, 90,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O`zbekiston Respublkasining Jinoyat -protsessual kodeksi',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000469',
  'Zal: 1 | Javon: A | Tokcha: 469',
  TRUE,
  '2026/27-66, 2026/27-67, 2026/27-68 (+57 ta)',
  978-9910-8601-4-0,
  90000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Nurmuhammedova G.B. Jinoyat Huquqi (Umumiy va maxs... (5 nusxa, 125,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nurmuhammedova G.B. Jinoyat Huquqi (Umumiy va maxsus qism Darslik  № 1',
  'RustamboyevM.N',
  'Huquqshunoslik',
  '97899430000470',
  'Zal: 1 | Javon: A | Tokcha: 470',
  TRUE,
  '2026/28-1, 2026/28-3, 2026/28-5 (+2 ta)',
  978-9910-5327-4-0,
  125000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Nurmuhammedova G.B. Jinoyat Huquqi (Umumiy va maxs... (5 nusxa, 125,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nurmuhammedova G.B. Jinoyat Huquqi (Umumiy va maxsus qism Darslik  № 2',
  'RustamboyevM.N',
  'Huquqshunoslik',
  '97899430000471',
  'Zal: 1 | Javon: A | Tokcha: 471',
  TRUE,
  '2026/28-2, 2026/28-4, 2026/28-6 (+2 ta)',
  978-9910-5327-4-0,
  125000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Х. Ўзбекистон Республикасининг жиноят кодексига ша... (3 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Х. Ўзбекистон Республикасининг жиноят кодексига шарҳлар Умумий қисм № 1',
  'Рустамбаев М',
  'Huquqshunoslik',
  '97899430000472',
  'Zal: 1 | Javon: A | Tokcha: 472',
  TRUE,
  '2026/28-11, 2026/28-14, 2026/28-17',
  978-9910-8213-9-4,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Х. Ўзбекистон Республикасининг жиноят кодексига ша... (3 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Х. Ўзбекистон Республикасининг жиноят кодексига шарҳлар Умумий қисм № 2',
  'Рустамбаев М',
  'Huquqshunoslik',
  '97899430000473',
  'Zal: 1 | Javon: A | Tokcha: 473',
  TRUE,
  '2026/28-12, 2026/28-15, 2026/28-18',
  978-9910-8213-9-4,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Х. Ўзбекистон Республикасининг жиноят кодексига ша... (3 nusxa, 150,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Х. Ўзбекистон Республикасининг жиноят кодексига шарҳлар Умумий қисм № 3',
  'Рустамбаев М',
  'Huquqshunoslik',
  '97899430000474',
  'Zal: 1 | Javon: A | Tokcha: 474',
  TRUE,
  '2026/28-13, 2026/28-16, 2025+F28:T28',
  978-9910-8213-9-4,
  150000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Новая редакция конститутции Республики Узбекистан ... (5 nusxa, 70,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Новая редакция конститутции Республики Узбекистан Учебное пособие',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000475',
  'Zal: 1 | Javon: A | Tokcha: 475',
  TRUE,
  '2026/28-20, 2026/28-21, 2026/28-22 (+2 ta)',
  978-9910-8213-9-4,
  70000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикасининг  Фуқаролик кодекси... (60 nusxa, 95,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикасининг  Фуқаролик кодекси',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000476',
  'Zal: 1 | Javon: A | Tokcha: 476',
  TRUE,
  '2026/28-25, 2026/28-26, 2026/28-27 (+57 ta)',
  978-9910-5005-8-9,
  95000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Гражданский кодекс Республики  Узбекистан... (40 nusxa, 95,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Гражданский кодекс Республики  Узбекистан',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000477',
  'Zal: 1 | Javon: A | Tokcha: 477',
  TRUE,
  '2026/28-85, 2026/28-86, 2026/28-87 (+37 ta)',
  978-9910-8290-8-6,
  95000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Oqyulov, N. Imomov , j. Yuldashev  FUQAROLIK HUQUQ... (50 nusxa, 85,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Oqyulov, N. Imomov , j. Yuldashev  FUQAROLIK HUQUQI  Umumiy qoidalar  Darslik',
  'O',
  'Huquqshunoslik',
  '97899430000478',
  'Zal: 1 | Javon: A | Tokcha: 478',
  TRUE,
  '2026/29-1, 2026/29-2, 2026/29-3 (+47 ta)',
  978-9910-5327-5-7,
  85000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Уголовно-процессуальное право (уголовный процесс)... (50 nusxa, 182,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Уголовно-процессуальное право (уголовный процесс)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000479',
  'Zal: 1 | Javon: A | Tokcha: 479',
  TRUE,
  '2026/29-51, 2026/29-52, 2026/29-53 (+47 ta)',
  978-9910-666-91-9,
  182500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Мусаев Гражданское право (Общая часть)  Учебное по... (40 nusxa, 11,970 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Мусаев Гражданское право (Общая часть)  Учебное пособие',
  'Э.Т',
  'Huquqshunoslik',
  '97899430000480',
  'Zal: 1 | Javon: A | Tokcha: 480',
  TRUE,
  '2026/30-1, 2026/30-2, 2026/30-3 (+37 ta)',
  978-9910-788-36-9,
  11970.0
) ON CONFLICT (barcode) DO NOTHING;

-- П. Холм рзаев Отвественность контролирующих лиц по... (86 nusxa, 131,898 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'П. Холм рзаев Отвественность контролирующих лиц по обязательствам хозяйственных обществ Учебное пособие',
  'У',
  'Huquqshunoslik',
  '97899430000481',
  'Zal: 1 | Javon: A | Tokcha: 481',
  TRUE,
  '2026/30-41, 2026/30-42, 2026/30-43 (+83 ta)',
  978-9910-788-44-4,
  131898.0
) ON CONFLICT (barcode) DO NOTHING;

-- М. Бурханов Договорное право  Учебник... (50 nusxa, 64,624 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'М. Бурханов Договорное право  Учебник',
  'Л',
  'Huquqshunoslik',
  '97899430000482',
  'Zal: 1 | Javon: A | Tokcha: 482',
  TRUE,
  '2026/30-77, 2026/30-78, 2026/30-79 (+47 ta)',
  978-9910-666-18-6,
  64624.0
) ON CONFLICT (barcode) DO NOTHING;

-- Авторский коллектив Право собственности Учебник... (32 nusxa, 75,040 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Авторский коллектив Право собственности Учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000483',
  'Zal: 1 | Javon: A | Tokcha: 483',
  TRUE,
  '2026/31-1, 2026/31-2, 2026/31-3 (+29 ta)',
  978-9910-666-89-6,
  75040.0
) ON CONFLICT (barcode) DO NOTHING;

-- Х. Хурсанов Юридическая служба  учебник... (29 nusxa, 43,120 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Х. Хурсанов Юридическая служба  учебник',
  'Р',
  'Huquqshunoslik',
  '97899430000484',
  'Zal: 1 | Javon: A | Tokcha: 484',
  TRUE,
  '2026/31-33, 2026/31-34, 2026/31-35 (+26 ta)',
  978-9910-554-78-0,
  43120.0
) ON CONFLICT (barcode) DO NOTHING;

-- Хабибуллаев, А.А. Хакбердиев, А. Б. Хайрулина Альт... (23 nusxa, 104,832 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Хабибуллаев, А.А. Хакбердиев, А. Б. Хайрулина Альтернативные способы разрешения споров Учебник',
  'Д.Ю',
  'Huquqshunoslik',
  '97899430000485',
  'Zal: 1 | Javon: A | Tokcha: 485',
  TRUE,
  '2026/31-62, 2026/31-63, 2026/31-64 (+20 ta)',
  978-9910-239-27-4,
  104832.0
) ON CONFLICT (barcode) DO NOTHING;

-- Р. Топилдиев Доверительное управление имуществом у... (9 nusxa, 39,760 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Р. Топилдиев Доверительное управление имуществом учебное пособие',
  'Б',
  'Huquqshunoslik',
  '97899430000486',
  'Zal: 1 | Javon: A | Tokcha: 486',
  TRUE,
  '2026/31-85, 2026/31-86, 2026/31-87 (+6 ta)',
  978-9910-239-29-8,
  39760.0
) ON CONFLICT (barcode) DO NOTHING;

-- I. Babajanova Oila huquqi O`quv qo`llanma... (50 nusxa, 75,040 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'I. Babajanova Oila huquqi O`quv qo`llanma',
  'D',
  'Huquqshunoslik',
  '97899430000487',
  'Zal: 1 | Javon: A | Tokcha: 487',
  TRUE,
  '2026/32-1, 2026/32-2, 2026/32-3 (+47 ta)',
  978-9910-788-38-3,
  75040.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ниязова, Д. Хашимова Психология и педагогика Учебн... (50 nusxa, 63,728 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ниязова, Д. Хашимова Психология и педагогика Учебник',
  'Н',
  'Huquqshunoslik',
  '97899430000488',
  'Zal: 1 | Javon: A | Tokcha: 488',
  TRUE,
  '2026/32-51, 2026/32-52, 2026/32-53 (+47 ta)',
  978-9910-788-31-4,
  63728.0
) ON CONFLICT (barcode) DO NOTHING;

-- Исламское право  учебник... (50 nusxa, 63,616 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Исламское право  учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000489',
  'Zal: 1 | Javon: A | Tokcha: 489',
  TRUE,
  '2026/33-1, 2026/33-2, 2026/33-3 (+47 ta)',
  978-9910-666-37-7,
  63616.0
) ON CONFLICT (barcode) DO NOTHING;

-- Конституционное право  учебник... (50 nusxa, 130,480 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Конституционное право  учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000490',
  'Zal: 1 | Javon: A | Tokcha: 490',
  TRUE,
  '2026/33-51, 2026/33-52, 2026/33-53 (+47 ta)',
  978-9910-239-35-9,
  130480.0
) ON CONFLICT (barcode) DO NOTHING;

-- A. Saydullayev Davlat va huquq nazariyasi  darslik... (50 nusxa, 59,920 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'A. Saydullayev Davlat va huquq nazariyasi  darslik',
  'Sh',
  'Huquqshunoslik',
  '97899430000491',
  'Zal: 1 | Javon: A | Tokcha: 491',
  TRUE,
  '2026/34-1, 2026/34-2, 2026/34-3 (+47 ta)',
  978-9910-666-20-9,
  59920.0
) ON CONFLICT (barcode) DO NOTHING;

-- Konstitutsiyaviy huquq darslik... (50 nusxa, 126,896 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Konstitutsiyaviy huquq darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000492',
  'Zal: 1 | Javon: A | Tokcha: 492',
  TRUE,
  '2026/34-51, 2026/34-52, 2026/34-53 (+47 ta)',
  978-9910-666-25-4,
  126896.0
) ON CONFLICT (barcode) DO NOTHING;

-- Berdiyarov, D.Y. Xabibullayev Iqtisodiy protsessua... (50 nusxa, 80,528 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Berdiyarov, D.Y. Xabibullayev Iqtisodiy protsessual huquq O`quv qo`llanma',
  'R.T',
  'Huquqshunoslik',
  '97899430000493',
  'Zal: 1 | Javon: A | Tokcha: 493',
  TRUE,
  '2026/35-1, 2026/35-2, 2026/35-3 (+47 ta)',
  978-9910-788-63-5,
  80528.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикаси Фуқаролик кодексигашарҳлар... (5 nusxa, 160,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикаси Фуқаролик кодексигашарҳлар 1- жилд',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000494',
  'Zal: 1 | Javon: A | Tokcha: 494',
  TRUE,
  '2026/36-1, 2026/36-4, 2026/36-7 (+2 ta)',
  978-9910-8290-4-7,
  160000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикаси Фуқаролик кодексигашарҳлар... (5 nusxa, 160,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикаси Фуқаролик кодексигашарҳлар 2- жилд',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000495',
  'Zal: 1 | Javon: A | Tokcha: 495',
  TRUE,
  '2026/36-2, 2026/36-5, 2026/36-8 (+2 ta)',
  978-9910-8290-4-7,
  160000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикаси Фуқаролик кодексигашарҳлар... (5 nusxa, 160,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикаси Фуқаролик кодексигашарҳлар 3- жилд',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000496',
  'Zal: 1 | Javon: A | Tokcha: 496',
  TRUE,
  '2026/36-3, 2026/36-6, 2026/36-9 (+2 ta)',
  978-9910-8290-4-7,
  160000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Huquqiy ko`nikmalar metodologiya darslik... (100 nusxa, 70,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Huquqiy ko`nikmalar metodologiya darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000497',
  'Zal: 1 | Javon: A | Tokcha: 497',
  TRUE,
  '2026/36-16, 2026/36-17, 2026/36-18 (+97 ta)',
  978-9943-9190-9-9,
  70000.0
) ON CONFLICT (barcode) DO NOTHING;

-- R. Jinoyat huquqi (Umumiy qism) O`quv qo`llanma... (100 nusxa, 60,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'R. Jinoyat huquqi (Umumiy qism) O`quv qo`llanma',
  'Ochilov X',
  'Huquqshunoslik',
  '97899430000498',
  'Zal: 1 | Javon: A | Tokcha: 498',
  TRUE,
  '2026/37-1, 2026/37-2, 2026/37-3 (+97 ta)',
  978-9910-8213-7-0,
  60000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикаси Фуқаролик процессуал  коде... (100 nusxa, 85,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикаси Фуқаролик процессуал  кодекси',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000499',
  'Zal: 1 | Javon: A | Tokcha: 499',
  TRUE,
  '2026/38-1, 2026/38-2, 2026/38-3 (+97 ta)',
  978-9910-8291-8-5,
  85000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикасининг Жиноят кодекси (2026 й... (40 nusxa, 90,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикасининг Жиноят кодекси (2026 йил 25 сентябргача бўлган ўзгартиш ва қўшимчалар билан)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000500',
  'Zal: 1 | Javon: A | Tokcha: 500',
  TRUE,
  '2026/39-1, 2026/39-2, 2026/39-3 (+37 ta)',
  978-9910-5005-9-6,
  90000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Nurmuhammedova C. B.  Jinoyat huquqi (umumiy va ma... (50 nusxa, 125,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nurmuhammedova C. B.  Jinoyat huquqi (umumiy va maxsus qism) darslik 1 -qism',
  'Rustambayev M.H',
  'Huquqshunoslik',
  '97899430000501',
  'Zal: 1 | Javon: A | Tokcha: 501',
  TRUE,
  '2026/39-41, 2026/39-43, 2026/39-45 (+47 ta)',
  978-9910-5327-4-0,
  125000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Nurmuhammedova C. B.  Jinoyat huquqi (umumiy va ma... (50 nusxa, 125,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Nurmuhammedova C. B.  Jinoyat huquqi (umumiy va maxsus qism) darslik 2 -qism',
  'Rustambayev M.H',
  'Huquqshunoslik',
  '97899430000502',
  'Zal: 1 | Javon: A | Tokcha: 502',
  TRUE,
  '2026/39-42, 2026/39-44, 2026/39-46 (+47 ta)',
  978-9910-5327-4-0,
  125000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ўзбекистон Республикасининг Оила кодекси (2026 йил... (100 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ўзбекистон Республикасининг Оила кодекси (2026 йил 15 октябргача бўлган ўзгартиш ва қўшимчалар билан)',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000503',
  'Zal: 1 | Javon: A | Tokcha: 503',
  TRUE,
  '2026/40-1, 2026/40-2, 2026/40-3 (+97 ta)',
  978-9910-8290-6-2,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ashyoviy huquqlar tizimi O`quv qo`llanma B. U. Kor... (50 nusxa, 27,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ashyoviy huquqlar tizimi O`quv qo`llanma B. U. Koryog`diyev',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000504',
  'Zal: 1 | Javon: A | Tokcha: 504',
  TRUE,
  '2026/41-1, 2026/41-2, 2026/41-3 (+47 ta)',
  978-9910-666-24-7,
  27200.0
) ON CONFLICT (barcode) DO NOTHING;

-- Qosimov Sud hokimiyatining konstitutsiyaviy asosla... (50 nusxa, 25,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Qosimov Sud hokimiyatining konstitutsiyaviy asoslari  O`quv qo`llanma',
  'B',
  'Huquqshunoslik',
  '97899430000505',
  'Zal: 1 | Javon: A | Tokcha: 505',
  TRUE,
  '2026/41-51, 2026/41-52, 2026/41-53 (+47 ta)',
  978-9910-741-45-6,
  25700.0
) ON CONFLICT (barcode) DO NOTHING;

-- va boshq. Sud va huquqni muhofaza qiluvchi organla... (50 nusxa, 93,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'va boshq. Sud va huquqni muhofaza qiluvchi organlar : darslik',
  'Djurayev I.B',
  'Huquqshunoslik',
  '97899430000506',
  'Zal: 1 | Javon: A | Tokcha: 506',
  TRUE,
  '2026/41-101, 2026/41-102, 2026/41-103 (+47 ta)',
  978-9910-666-49-0,
  93800.0
) ON CONFLICT (barcode) DO NOTHING;

-- T.  Xazratqulov Xalqaro xususiy huquqda kollizion ... (50 nusxa, 28,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'T.  Xazratqulov Xalqaro xususiy huquqda kollizion normalari O`quv qo`llanma',
  'O',
  'Huquqshunoslik',
  '97899430000507',
  'Zal: 1 | Javon: A | Tokcha: 507',
  TRUE,
  '2026/42-1, 2026/42-2, 2026/42-3 (+47 ta)',
  978-9910-788-27-8,
  28600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Abdullayev  Ayrim  turdagi tergov harakatlarning  ... (50 nusxa, 31,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Abdullayev  Ayrim  turdagi tergov harakatlarning  krinalistik taktikasi va texnologiyasi O`quv qo`llanma',
  'R.K',
  'Huquqshunoslik',
  '97899430000508',
  'Zal: 1 | Javon: A | Tokcha: 508',
  TRUE,
  '2026/42-51, 2026/42-52, 2026/42-53 (+47 ta)',
  978-9910-788-62-8,
  31500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Гулямов С. Киберправо : учебник... (50 nusxa, 166,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Гулямов С. Киберправо : учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000509',
  'Zal: 1 | Javon: A | Tokcha: 509',
  TRUE,
  '2026/42-101, 2026/42-102, 2026/42-103 (+47 ta)',
  978-9910-666-19-3,
  166500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Niyozova, K. Hakimov, Sh. Xaydarov, D. Israilov Ma... (50 nusxa, 30,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Niyozova, K. Hakimov, Sh. Xaydarov, D. Israilov Ma''muriy  javobgarlik (Umumiy qism) Darslik',
  'S',
  'Huquqshunoslik',
  '97899430000510',
  'Zal: 1 | Javon: A | Tokcha: 510',
  TRUE,
  '2026/43-1, 2026/43-2, 2026/43-3 (+47 ta)',
  978-9910-788-76-5,
  30000.0
) ON CONFLICT (barcode) DO NOTHING;

-- X. Xamidov Jinoyat  ishlarini tergov qilishda sud ... (50 nusxa, 19,900 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'X. Xamidov Jinoyat  ishlarini tergov qilishda sud - avtotexnika ekspertizalarini tayinlash va o`tkazish O`quv qo`llanma',
  'B',
  'Huquqshunoslik',
  '97899430000511',
  'Zal: 1 | Javon: A | Tokcha: 511',
  TRUE,
  '2026/43-51, 2026/43-52, 2026/43-53 (+47 ta)',
  978-9910-788-43-7,
  19900.0
) ON CONFLICT (barcode) DO NOTHING;

-- ва друг. Наследственное и семейное право : учебник... (50 nusxa, 95,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'ва друг. Наследственное и семейное право : учебник',
  'Бурханова Л.М',
  'Huquqshunoslik',
  '97899430000512',
  'Zal: 1 | Javon: A | Tokcha: 512',
  TRUE,
  '2026/43-101, 2026/43-102, 2026/43-103 (+47 ta)',
  978-9910-788-53-6,
  95200.0
) ON CONFLICT (barcode) DO NOTHING;

-- V. Burxanxodjayev   Ijtimoiy   ta`minot huquqi Dar... (50 nusxa, 46,100 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'V. Burxanxodjayev   Ijtimoiy   ta`minot huquqi Darslik',
  'X',
  'Huquqshunoslik',
  '97899430000513',
  'Zal: 1 | Javon: A | Tokcha: 513',
  TRUE,
  '2026/44-1, 2026/44-2, 2026/44-3 (+47 ta)',
  978-9910-788-83-3,
  46100.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ma''muriy tartib-taomillar : darslik... (50 nusxa, 98,100 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ma''muriy tartib-taomillar : darslik',
  'Nematov J.N',
  'Huquqshunoslik',
  '97899430000514',
  'Zal: 1 | Javon: A | Tokcha: 514',
  TRUE,
  '2026/44-101, 2026/44-102, 2026/44-103 (+47 ta)',
  978-9910-788-64-2,
  98100.0
) ON CONFLICT (barcode) DO NOTHING;

-- Хайрулина Гражданское процессуальное право общая ч... (50 nusxa, 47,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Хайрулина Гражданское процессуальное право общая часть',
  'А.Б',
  'Huquqshunoslik',
  '97899430000515',
  'Zal: 1 | Javon: A | Tokcha: 515',
  TRUE,
  '2026/45-1, 2026/45-2, 2026/45-3 (+47 ta)',
  978-9910-666-01-8,
  47500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ergashev Soliq majburiyatlarining huquqiy asosi Oq... (50 nusxa, 34,400 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ergashev Soliq majburiyatlarining huquqiy asosi Oquv qo`llanma',
  'I.A',
  'Huquqshunoslik',
  '97899430000516',
  'Zal: 1 | Javon: A | Tokcha: 516',
  TRUE,
  '2026/45-51, 2026/45-52, 2026/45-53 (+47 ta)',
  978-9910-666-66-7,
  34400.0
) ON CONFLICT (barcode) DO NOTHING;

-- Tadbirkorlik huquqi : darslik... (50 nusxa, 76,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Tadbirkorlik huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000517',
  'Zal: 1 | Javon: A | Tokcha: 517',
  TRUE,
  '2026/45-101, 2026/45-102, 2026/45-103 (+47 ta)',
  978-9910-788-80-2,
  76300.0
) ON CONFLICT (barcode) DO NOTHING;

-- С. Нарзиев  Основы клинического юридического образ... (50 nusxa, 25,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'С. Нарзиев  Основы клинического юридического образования',
  'О',
  'Huquqshunoslik',
  '97899430000518',
  'Zal: 1 | Javon: A | Tokcha: 518',
  TRUE,
  '2026/46-1, 2026/46-2, 2026/46-3 (+47 ta)',
  978-9943-9006-4-6,
  25700.0
) ON CONFLICT (barcode) DO NOTHING;

-- B. Xalqaro intellektual mulk huquqi  o`quv qo`llan... (50 nusxa, 47,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'B. Xalqaro intellektual mulk huquqi  o`quv qo`llanma',
  'Yakubova I',
  'Huquqshunoslik',
  '97899430000519',
  'Zal: 1 | Javon: A | Tokcha: 519',
  TRUE,
  '2026/46-51, 2026/46-52, 2026/46-53 (+47 ta)',
  978-9943-9298-8-3,
  47500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Vorislik va oila huquqi : darslik... (50 nusxa, 71,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Vorislik va oila huquqi : darslik',
  'Yuldashev J.I',
  'Huquqshunoslik',
  '97899430000520',
  'Zal: 1 | Javon: A | Tokcha: 520',
  TRUE,
  '2026/46-101, 2026/46-102, 2026/46-103 (+47 ta)',
  978-9910-788-18-5,
  71600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Baxramova  Intellektual mulk sohasida nizolarni ha... (50 nusxa, 41,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Baxramova  Intellektual mulk sohasida nizolarni hal etish O`quv qo`llanma',
  'M.B',
  'Huquqshunoslik',
  '97899430000521',
  'Zal: 1 | Javon: A | Tokcha: 521',
  TRUE,
  '2026/47-1, 2026/47-2, 2026/47-3 (+47 ta)',
  978-9943-9006-4-6,
  41700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Zoliboyev Ma''muriy sud ish yurituvi . O`quv qo`ll... (50 nusxa, 41,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Zoliboyev Ma''muriy sud ish yurituvi . O`quv qo`llanma',
  'J.K',
  'Huquqshunoslik',
  '97899430000522',
  'Zal: 1 | Javon: A | Tokcha: 522',
  TRUE,
  '2026/47-51, 2026/47-52, 2026/47-53 (+47 ta)',
  978-9910-788-08-6,
  41700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Гулямов Саид Саидахрарович Киберправо и кибербезоп... (50 nusxa, 124,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Гулямов Саид Саидахрарович Киберправо и кибербезопасность : руководство по современным правовым вызовам. Европейский опыт регулирования : учебное пособие',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000523',
  'Zal: 1 | Javon: A | Tokcha: 523',
  TRUE,
  '2026/47-101, 2026/47-102, 2026/47-103 (+47 ta)',
  978-9910-239-66-3,
  124300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Narziyev  Yuridik klinik ta''lim asoslari... (50 nusxa, 41,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Narziyev  Yuridik klinik ta''lim asoslari',
  'O',
  'Huquqshunoslik',
  '97899430000524',
  'Zal: 1 | Javon: A | Tokcha: 524',
  TRUE,
  '2026/48-1, 2026/48-2, 2026/48-3 (+47 ta)',
  978-9943-8112-4-9,
  41700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Sud ekspertizasi va kriminalistika atamalari lug`a... (50 nusxa, 31,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sud ekspertizasi va kriminalistika atamalari lug`ati',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000525',
  'Zal: 1 | Javon: A | Tokcha: 525',
  TRUE,
  '2026/48-51, 2026/48-52, 2026/48-53 (+47 ta)',
  978-9943-788-50-5,
  31500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Criminal law : General part : textbook... (50 nusxa, 138,900 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Criminal law : General part : textbook',
  'Otajonov A.A., Salaev N.S',
  'Huquqshunoslik',
  '97899430000526',
  'Zal: 1 | Javon: A | Tokcha: 526',
  TRUE,
  '2026/48-101, 2026/48-102, 2026/48-103 (+47 ta)',
  978-9910-239-01-4,
  138900.0
) ON CONFLICT (barcode) DO NOTHING;

-- Fuqarolik huquqi II qism  darslik Mualliflar jamoa... (50 nusxa, 188,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Fuqarolik huquqi II qism  darslik Mualliflar jamoasi',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000527',
  'Zal: 1 | Javon: A | Tokcha: 527',
  TRUE,
  '2026/49-1, 2026/49-2, 2026/49-3 (+47 ta)',
  978-9943-7537-2-3,
  188300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ergashev Soliq intizomini buzish bilan bog`liq huq... (50 nusxa, 30,100 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ergashev Soliq intizomini buzish bilan bog`liq huquqbuzarliklar va ularning turlari O`quv qo`llanma',
  'I.A',
  'Huquqshunoslik',
  '97899430000528',
  'Zal: 1 | Javon: A | Tokcha: 528',
  TRUE,
  '2026/49-51, 2026/49-52, 2026/49-53 (+47 ta)',
  678-9910-666-67-4,
  30100.0
) ON CONFLICT (barcode) DO NOTHING;

-- Legal tech : учебник... (50 nusxa, 93,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Legal tech : учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000529',
  'Zal: 1 | Javon: A | Tokcha: 529',
  TRUE,
  '2026/49-101, 2026/49-102, 2026/49-103 (+47 ta)',
  978-9910-239-22-9,
  93800.0
) ON CONFLICT (barcode) DO NOTHING;

-- R. Hayitov Davlat va huquq nazariyasi modulidan pr... (50 nusxa, 28,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'R. Hayitov Davlat va huquq nazariyasi modulidan praktikum. O`quv uslubiy qo`llanma',
  'Sh',
  'Huquqshunoslik',
  '97899430000530',
  'Zal: 1 | Javon: A | Tokcha: 530',
  TRUE,
  '2026/50-1, 2026/50-2, 2026/50-3 (+47 ta)',
  978-9910-666-70-4,
  28600.0
) ON CONFLICT (barcode) DO NOTHING;

-- T. Allayorov  Xalqaro xususiy huquqda yurisdiksiya... (50 nusxa, 28,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'T. Allayorov  Xalqaro xususiy huquqda yurisdiksiya. O`quv  qo`llanma',
  'Sj',
  'Huquqshunoslik',
  '97899430000531',
  'Zal: 1 | Javon: A | Tokcha: 531',
  TRUE,
  '2026/50-51, 2026/50-52, 2026/50-53 (+47 ta)',
  978-9910-788-16-1,
  28600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Sud hokimiyati : darslik... (50 nusxa, 90,900 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sud hokimiyati : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000532',
  'Zal: 1 | Javon: A | Tokcha: 532',
  TRUE,
  '2026/50-101, 2026/50-102, 2026/50-103 (+47 ta)',
  978-9910-666-84-1,
  90900.0
) ON CONFLICT (barcode) DO NOTHING;

-- F. Asadov  Mulk huquqi va ashyoviy huquqlar (milli... (50 nusxa, 28,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'F. Asadov  Mulk huquqi va ashyoviy huquqlar (milliy va horijiy tajriba asosida) O`quv qo`llanma',
  'Sh',
  'Huquqshunoslik',
  '97899430000533',
  'Zal: 1 | Javon: A | Tokcha: 533',
  TRUE,
  '2026/51-1, 2026/51-2, 2026/51-3 (+47 ta)',
  978-9910-788-56-7,
  28600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jinoyatlarni kvalifikatsiya qilish muammolari (umu... (50 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jinoyatlarni kvalifikatsiya qilish muammolari (umumiy qism) : darslik',
  'Salayev N.S., Niyozova S.S',
  'Huquqshunoslik',
  '97899430000534',
  'Zal: 1 | Javon: A | Tokcha: 534',
  TRUE,
  '2026/51-51, 2026/51-52, 2026/51-53 (+47 ta)',
  978-9910-741-16-6,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Kasbiy ko''nikmalar va metodologiya : darslik... (50 nusxa, 0 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kasbiy ko''nikmalar va metodologiya : darslik',
  'Tadjibayeva D.O., Oblomuradova X.N',
  'Huquqshunoslik',
  '97899430000535',
  'Zal: 1 | Javon: A | Tokcha: 535',
  TRUE,
  '2026/51-101, 2026/51-102, 2026/51-103 (+47 ta)',
  978-9910-666-93-3,
  0
) ON CONFLICT (barcode) DO NOTHING;

-- Ma''muriy huquq Qism I : o''quv qo''llanma... (50 nusxa, 89,400 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ma''muriy huquq Qism I : o''quv qo''llanma',
  'Nematov J.N',
  'Huquqshunoslik',
  '97899430000536',
  'Zal: 1 | Javon: A | Tokcha: 536',
  TRUE,
  '2026/52-1, 2026/52-2, 2026/52-3 (+47 ta)',
  978-9910-741-30-2,
  89400.0
) ON CONFLICT (barcode) DO NOTHING;

-- K. Kiberjinoyat huquqi : o''quv qo''llanma... (50 nusxa, 33,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'K. Kiberjinoyat huquqi : o''quv qo''llanma',
  'G''ulommamatova P.A',
  'Huquqshunoslik',
  '97899430000537',
  'Zal: 1 | Javon: A | Tokcha: 537',
  TRUE,
  '2026/52-51, 2026/52-52, 2026/52-53 (+47 ta)',
  978-9910-554-39-1,
  33000.0
) ON CONFLICT (barcode) DO NOTHING;

-- Zamonaviy yurist uchun legal tech vositalari : o''... (50 nusxa, 24,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Zamonaviy yurist uchun legal tech vositalari : o''quv qo''llanma',
  'Inoyatov N.X',
  'Huquqshunoslik',
  '97899430000538',
  'Zal: 1 | Javon: A | Tokcha: 538',
  TRUE,
  '2026/52-101, 2026/52-102, 2026/52-103 (+47 ta)',
  978-9910-554-41-4,
  24300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xalqaro xavfsizlik asoslari : o''quv qo''llanma... (50 nusxa, 33,000 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xalqaro xavfsizlik asoslari : o''quv qo''llanma',
  'Madaminova D.I',
  'Huquqshunoslik',
  '97899430000539',
  'Zal: 1 | Javon: A | Tokcha: 539',
  TRUE,
  '2026/53-51, 2026/53-52, 2026/53-53 (+47 ta)',
  978-9910-554-82-7,
  33000.0
) ON CONFLICT (barcode) DO NOTHING;

-- "Legal tech" : o''quv qo''llanma... (50 nusxa, 35,900 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '"Legal tech" : o''quv qo''llanma',
  'Eshonqulov J.F',
  'Huquqshunoslik',
  '97899430000540',
  'Zal: 1 | Javon: A | Tokcha: 540',
  TRUE,
  '2026/53-101, 2026/53-102, 2026/53-103 (+47 ta)',
  978-9910-239-06-9,
  35900.0
) ON CONFLICT (barcode) DO NOTHING;

-- Введение в уголовно-исполнительное право : учебное... (50 nusxa, 22,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Введение в уголовно-исполнительное право : учебное пособие',
  'Фазилов Ф.М',
  'Huquqshunoslik',
  '97899430000541',
  'Zal: 1 | Javon: A | Tokcha: 541',
  TRUE,
  '2026/54-1, 2026/54-2, 2026/54-3 (+47 ta)',
  978-9910-239-25-0,
  22800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Islom huquqi fanidan masalalar-kazuslar va testlar... (50 nusxa, 28,600 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Islom huquqi fanidan masalalar-kazuslar va testlar to''plami : o''quv qo''llanma',
  'Raxmanov A',
  'Huquqshunoslik',
  '97899430000542',
  'Zal: 1 | Javon: A | Tokcha: 542',
  TRUE,
  '2026/54-51, 2026/54-52, 2026/54-53 (+47 ta)',
  978-9910-239-46-5,
  28600.0
) ON CONFLICT (barcode) DO NOTHING;

-- Diplomatik va konsullik huquqi : darslik... (50 nusxa, 47,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Diplomatik va konsullik huquqi : darslik',
  'Yuldasheva G',
  'Huquqshunoslik',
  '97899430000543',
  'Zal: 1 | Javon: A | Tokcha: 543',
  TRUE,
  '2026/54-101, 2026/54-102, 2026/54-103 (+47 ta)',
  978-9910-741-94-4,
  47500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Iqtisodiy protsessual huquq : darslik... (50 nusxa, 125,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Iqtisodiy protsessual huquq : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000544',
  'Zal: 1 | Javon: A | Tokcha: 544',
  TRUE,
  '2026/55-1, 2026/55-2, 2026/55-3 (+47 ta)',
  978-9910-554-29-2,
  125800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xalqaro ommaviy huquq : darslik... (50 nusxa, 198,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xalqaro ommaviy huquq : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000545',
  'Zal: 1 | Javon: A | Tokcha: 545',
  TRUE,
  '2026/55-51, 2026/55-52, 2026/55-53 (+47 ta)',
  978-9943-7537-6-1,
  198500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Inson huquqlari : darslik... (50 nusxa, 98,100 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Inson huquqlari : darslik',
  'Yuldasheva G., Gafurova N',
  'Huquqshunoslik',
  '97899430000546',
  'Zal: 1 | Javon: A | Tokcha: 546',
  TRUE,
  '2026/55-101, 2026/55-102, 2026/55-103 (+47 ta)',
  978-9943-9298-1-4,
  98100.0
) ON CONFLICT (barcode) DO NOTHING;

-- Xalqaro huquq bo''yicha keyslar to''plami : o''quv... (50 nusxa, 95,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Xalqaro huquq bo''yicha keyslar to''plami : o''quv qo''llanma',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000547',
  'Zal: 1 | Javon: A | Tokcha: 547',
  TRUE,
  '2026/56-1, 2026/56-2, 2026/56-3 (+47 ta)',
  978-9910-741-32-6,
  95200.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jinoyat-ijroiya huquqi : darslik... (50 nusxa, 80,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jinoyat-ijroiya huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000548',
  'Zal: 1 | Javon: A | Tokcha: 548',
  TRUE,
  '2026/56-51, 2026/56-52, 2026/56-53 (+47 ta)',
  978-9910-741-96-8,
  80700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Финансовое право Республики Узбекистан : учебник... (50 nusxa, 77,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Финансовое право Республики Узбекистан : учебник',
  'Юсупов С',
  'Huquqshunoslik',
  '97899430000549',
  'Zal: 1 | Javon: A | Tokcha: 549',
  TRUE,
  '2026/57-1, 2026/57-2, 2026/57-3 (+47 ta)',
  978-9943-9300-5-6,
  77800.0
) ON CONFLICT (barcode) DO NOTHING;

-- O''zbekiston Respublikasi moliya huquqi : darslik... (50 nusxa, 76,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'O''zbekiston Respublikasi moliya huquqi : darslik',
  'Li A',
  'Huquqshunoslik',
  '97899430000550',
  'Zal: 1 | Javon: A | Tokcha: 550',
  TRUE,
  '2026/57-51, 2026/57-52, 2026/57-53 (+47 ta)',
  978-9943-9675-2-6,
  76300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Soliq  huquqi : darslik... (50 nusxa, 74,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Soliq  huquqi : darslik',
  'Isayeva F.B',
  'Huquqshunoslik',
  '97899430000551',
  'Zal: 1 | Javon: A | Tokcha: 551',
  TRUE,
  '2026/57-101, 2026/57-102, 2026/57-103 (+47 ta)',
  978-9943-9675-1-9,
  74800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Ma''muriy javobgarlik (maxsus qism, Jild-1)... (50 nusxa, 77,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Ma''muriy javobgarlik (maxsus qism, Jild-1)',
  'Niyozova S.S., Hakimov  K.B',
  'Huquqshunoslik',
  '97899430000552',
  'Zal: 1 | Javon: A | Tokcha: 552',
  TRUE,
  '2026/58-51, 2026/58-52, 2026/58-53 (+47 ta)',
  978-9910-788-79-6,
  77800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Prokurorlik faoliyati (Qism I) : darslik... (50 nusxa, 86,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Prokurorlik faoliyati (Qism I) : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000553',
  'Zal: 1 | Javon: A | Tokcha: 553',
  TRUE,
  '2026/58-101, 2026/58-102, 2026/58-103 (+47 ta)',
  978-9910-239-14-4,
  86500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Intellektual mulk huquqi : darslik... (50 nusxa, 73,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Intellektual mulk huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000554',
  'Zal: 1 | Javon: A | Tokcha: 554',
  TRUE,
  '2026/59-1, 2026/59-2, 2026/59-3 (+47 ta)',
  978-9910-554-34-6,
  73800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Sud ekspertizasi : darslik... (50 nusxa, 112,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Sud ekspertizasi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000555',
  'Zal: 1 | Javon: A | Tokcha: 555',
  TRUE,
  '2026/59-51, 2026/59-52, 2026/59-53 (+47 ta)',
  978-9910-666-99-5,
  112700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Biznes huquqi : darslik... (50 nusxa, 130,100 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Biznes huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000556',
  'Zal: 1 | Javon: A | Tokcha: 556',
  TRUE,
  '2026/59-101, 2026/59-102, 2026/59-103 (+47 ta)',
  978-9910-239-10-6,
  130100.0
) ON CONFLICT (barcode) DO NOTHING;

-- va boshq. Konstitutsiyaviy huquq : darslik... (50 nusxa, 77,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'va boshq. Konstitutsiyaviy huquq : darslik',
  'Bekov I',
  'Huquqshunoslik',
  '97899430000557',
  'Zal: 1 | Javon: A | Tokcha: 557',
  TRUE,
  '2026/60-1, 2026/60-2, 2026/60-3 (+47 ta)',
  978-9910-239-04-5,
  77800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Maxsus qism : darslik... (50 nusxa, 112,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Maxsus qism : darslik',
  'Jinoyat-protsessual huquqi',
  'Huquqshunoslik',
  '97899430000558',
  'Zal: 1 | Javon: A | Tokcha: 558',
  TRUE,
  '2026/60-51, 2026/60-52, 2026/60-53 (+47 ta)',
  978-9910-666-96-4,
  112700.0
) ON CONFLICT (barcode) DO NOTHING;

-- (umumiy qism) : darslik... (50 nusxa, 108,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  '(umumiy qism) : darslik',
  'Jinoyat-protsessual huquqi',
  'Huquqshunoslik',
  '97899430000559',
  'Zal: 1 | Javon: A | Tokcha: 559',
  TRUE,
  '2026/60-101, 2026/60-102, 2026/60-103 (+47 ta)',
  978-9910-554-77-3,
  108300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Inson huquqlari asoslari : darslik... (50 nusxa, 74,800 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Inson huquqlari asoslari : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000560',
  'Zal: 1 | Javon: A | Tokcha: 560',
  TRUE,
  '2026/61-51, 2026/61-52, 2026/61-53 (+47 ta)',
  978-9910-554-44-5,
  74800.0
) ON CONFLICT (barcode) DO NOTHING;

-- Askarov J., Kalandarov A. Business law... (50 nusxa, 76,300 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Askarov J., Kalandarov A. Business law',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000561',
  'Zal: 1 | Javon: A | Tokcha: 561',
  TRUE,
  '2026/61-101, 2026/61-102, 2026/61-103 (+47 ta)',
  978-9910-239-11-3,
  76300.0
) ON CONFLICT (barcode) DO NOTHING;

-- Kriminalistika  Jild I : darslik... (50 nusxa, 96,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Kriminalistika  Jild I : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000562',
  'Zal: 1 | Javon: A | Tokcha: 562',
  TRUE,
  '2026/62-1, 2026/62-2, 2026/62-3 (+47 ta)',
  978-9910-666-76-6,
  96700.0
) ON CONFLICT (barcode) DO NOTHING;

-- Право собственности : учебник... (50 nusxa, 102,500 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Право собственности : учебник',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000563',
  'Zal: 1 | Javon: A | Tokcha: 563',
  TRUE,
  '2026/62-51, 2026/62-52, 2026/62-53 (+47 ta)',
  978-9910-666-89-6,
  102500.0
) ON CONFLICT (barcode) DO NOTHING;

-- Raqobat huquqi : darslik... (50 nusxa, 95,200 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Raqobat huquqi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000564',
  'Zal: 1 | Javon: A | Tokcha: 564',
  TRUE,
  '2026/62-101, 2026/62-102, 2026/62-103 (+47 ta)',
  978-9910-666-38-4,
  95200.0
) ON CONFLICT (barcode) DO NOTHING;

-- Профессиональные навыки и методология : учебное по... (50 nusxa, 66,100 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Профессиональные навыки и методология : учебное пособие',
  'Носирходжаева Г.А',
  'Huquqshunoslik',
  '97899430000565',
  'Zal: 1 | Javon: A | Tokcha: 565',
  TRUE,
  '2026/63-1, 2026/63-2, 2026/63-3 (+47 ta)',
  978-9910-666-41-4,
  66100.0
) ON CONFLICT (barcode) DO NOTHING;

-- Jon Henri Merriman Kontinental huquq an''anasi : d... (50 nusxa, 64,700 so'm)
INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (
  'Jon Henri Merriman Kontinental huquq an''anasi : darslik',
  'Noma'lum',
  'Huquqshunoslik',
  '97899430000566',
  'Zal: 1 | Javon: A | Tokcha: 566',
  TRUE,
  '2026/63-51, 2026/63-52, 2026/63-53 (+47 ta)',
  978-9910-666-77-3,
  64700.0
) ON CONFLICT (barcode) DO NOTHING;

COMMIT;
