# -*- coding: utf-8 -*-
"""
KitobBor — Zamonaviy Pitch Taqdimoti (12 slayd)
Muallif: Asadxoja Inomiddinov, TIU talabasi
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION

# ============ BREND RANGLARI ============
NAVY      = RGBColor(0x16, 0x30, 0x4B)
NAVY_DARK = RGBColor(0x0F, 0x22, 0x36)
GOLD      = RGBColor(0xB8, 0x94, 0x44)
GOLD_LIGHT = RGBColor(0xD4, 0xB4, 0x6A)
GOLD_DARK = RGBColor(0x96, 0x76, 0x2F)
GOLD_PALE = RGBColor(0xF8, 0xF3, 0xE6)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
SLATE     = RGBColor(0x47, 0x55, 0x69)
SLATE_LIGHT = RGBColor(0x94, 0xA3, 0xB8)
LIGHT     = RGBColor(0xF8, 0xFA, 0xFC)
EMERALD   = RGBColor(0x10, 0xB9, 0x81)
EMERALD_DARK = RGBColor(0x05, 0x96, 0x69)
ROSE      = RGBColor(0xEF, 0x44, 0x44)
ROSE_DARK = RGBColor(0xDC, 0x26, 0x26)
AMBER     = RGBColor(0xF5, 0x9E, 0x0B)
SKY       = RGBColor(0x0E, 0xA5, 0xE9)
PURPLE    = RGBColor(0x8B, 0x5C, 0xF6)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height

# ============ YORDAMCHI FUNKSIYALAR ============
def new_slide(bg=LIGHT):
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    r.fill.solid(); r.fill.fore_color.rgb = bg
    r.line.fill.background()
    r.shadow.inherit = False
    return s

def gradient_box(s, l, t, w, h, c1, c2, angle=0):
    """Gradient kartochka"""
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = c1
    shp.line.fill.background()
    shp.shadow.inherit = False
    return shp

def box(s, l, t, w, h, fill, line=None, radius=True):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, l, t, w, h)
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line: 
        shp.line.color.rgb = line
        shp.line.width = Pt(1.5)
    else: 
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp

def shadow_box(s, l, t, w, h, fill, line=None):
    """Soya bilan kartochka"""
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line: 
        shp.line.color.rgb = line
        shp.line.width = Pt(1)
    else: 
        shp.line.fill.background()
    # Soyani qo'shish (simulyatsiya)
    shp.shadow.inherit = False
    return shp

def txt(s, l, t, w, h, text, size=18, color=NAVY, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(4)
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = "Calibri"
    return tb

def circle(s, l, t, size, fill, text="", text_color=WHITE, text_size=24):
    """Doira shakl"""
    shp = s.shapes.add_shape(MSO_SHAPE.OVAL, l, t, size, size)
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    if text:
        tf = shp.text_frame; tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = text
        r.font.size = Pt(text_size)
        r.font.bold = True
        r.font.color.rgb = text_color
    return shp

def accent_bar(s, l=Inches(0.6), t=Inches(0.55), w=Inches(0.12), h=Inches(0.55)):
    box(s, l, t, w, h, GOLD, radius=True)

def title(s, text, sub=None):
    accent_bar(s)
    txt(s, Inches(0.85), Inches(0.45), Inches(11), Inches(0.8), text, 36, NAVY, True)
    if sub:
        txt(s, Inches(0.85), Inches(1.15), Inches(11), Inches(0.5), sub, 16, SLATE)

def footer(s, n):
    box(s, 0, Inches(7.05), SW, Inches(0.45), NAVY_DARK)
    txt(s, Inches(0.6), Inches(7.1), Inches(6), Inches(0.35), "KitobBor — Aqlli Kutubxona Ekotizimi  |  TIU  |  2026", 11, GOLD_LIGHT)
    txt(s, Inches(11.5), Inches(7.1), Inches(1.3), Inches(0.35), f"{n} / 12", 11, GOLD_LIGHT, True, PP_ALIGN.RIGHT)

def icon_card(s, l, t, w, h, icon, title_text, desc, icon_bg=NAVY, icon_color=GOLD_LIGHT, card_bg=WHITE, border=None):
    """Ikonka + sarlavha + tavsif kartochkasi"""
    card = shadow_box(s, l, t, w, h, card_bg, border)
    # Ikonka doirasi
    circle(s, l + Inches(0.3), t + Inches(0.3), Inches(0.7), icon_bg, icon, icon_color, 22)
    # Sarlavha
    txt(s, l + Inches(1.15), t + Inches(0.25), w - Inches(1.45), Inches(0.5), title_text, 16, NAVY, True)
    # Tavsif
    txt(s, l + Inches(0.3), t + Inches(1.1), w - Inches(0.6), h - Inches(1.3), desc, 13, SLATE)
    return card

def stat_card(s, l, t, w, h, number, label, desc, color=NAVY, bg=WHITE):
    """Statistika kartochkasi"""
    card = shadow_box(s, l, t, w, h, bg, color)
    # Katta raqam
    txt(s, l, t + Inches(0.2), w, Inches(1.0), number, 48, color, True, PP_ALIGN.CENTER)
    # Label
    txt(s, l, t + Inches(1.2), w, Inches(0.4), label, 14, color, True, PP_ALIGN.CENTER)
    # Tavsif
    txt(s, l + Inches(0.2), t + Inches(1.7), w - Inches(0.4), Inches(0.8), desc, 12, SLATE, align=PP_ALIGN.CENTER)
    return card

def progress_bar(s, l, t, w, h, percent, color=EMERALD):
    """Progress bar"""
    box(s, l, t, w, h, RGBColor(0xE2, 0xE8, 0xF0), radius=True)
    box(s, l, t, Inches(w.inches * percent / 100), h, color, radius=True)

# ======================================================================
# SLAYD 1 — TITUL (Gradient fon)
# ======================================================================
s = new_slide(NAVY_DARK)

# Orqa fon gradienti (simulyatsiya)
box(s, 0, 0, SW, SH, NAVY_DARK)
box(s, 0, 0, Inches(6), SH, NAVY)

# Dekorativ doiralar
circle(s, Inches(10), Inches(-1), Inches(3), GOLD_DARK)
circle(s, Inches(-1), Inches(5), Inches(2), GOLD)

# Oltin chiziq
box(s, Inches(0.9), Inches(1.5), Inches(0.12), Inches(3.5), GOLD)

# Kichik yozuv
txt(s, Inches(1.3), Inches(1.4), Inches(11), Inches(0.6), "SMART LIBRARY  ·  NFC  ·  B2B SAAS", 16, GOLD_LIGHT, True)

# Asosiy sarlavha
txt(s, Inches(1.3), Inches(2.1), Inches(11), Inches(1.6), "KitobBor", 88, WHITE, True)

# Taglavha
txt(s, Inches(1.3), Inches(3.6), Inches(11), Inches(1.0), "Aqlli Kutubxona Ekotizimi", 38, GOLD_LIGHT, True)

# Tavsif
txt(s, Inches(1.3), Inches(4.6), Inches(10), Inches(1.0),
    "Web-platforma va NFC texnologiyasi orqali universitet kutubxonalarini\nto'liq raqamlashtirish — mahalliy, arzon, tayyor yechim.", 18, WHITE)

# Ajratuvchi chiziq
box(s, Inches(1.3), Inches(5.9), Inches(4.5), Inches(0.04), GOLD)

# Muallif
txt(s, Inches(1.3), Inches(6.15), Inches(11), Inches(0.9),
    "Muallif: Asadxoja Inomiddinov\nToshkent Xalqaro Universiteti (TIU) talabasi  ·  2026-yil", 14, GOLD_LIGHT)

# ======================================================================
# SLAYD 2 — MISSIYA (3 ta kartochka)
# ======================================================================
s = new_slide()
title(s, "Missiya va Davlat Ustuvorligi", "Loyiha nima uchun muhim?")

cards = [
    ("🔄", "TRANSFORMATSIYA", "An'anaviy qog'oz kutubxonalarni kontaktsiz (NFC) va real-time boshqariladigan 'Smart Library' tizimiga aylantirish.", NAVY),
    ("👤", "FOYDALANUVCHI", "Talaba va kitob o'rtasidagi barcha byurokratik to'siqlarni olib tashlash — 3 soniyada olish.", GOLD_DARK),
    ("🇺🇿", "MAHALLIY YECHIM", "Xorijiy tizimlarga 5–7x arzon, o'zbek tilida, ma'lumotlar O'zbekiston ichida saqlanadi.", EMERALD_DARK),
]
for i, (icon, h, b, c) in enumerate(cards):
    l = Inches(0.6 + i * 4.1)
    card = shadow_box(s, l, Inches(1.7), Inches(3.8), Inches(2.4), WHITE, c)
    # Yuqori rangli chiziq
    box(s, l, Inches(1.7), Inches(3.8), Inches(0.12), c)
    # Ikonka
    txt(s, l + Inches(0.3), Inches(2.0), Inches(0.6), Inches(0.6), icon, 32, c, True)
    # Sarlavha
    txt(s, l + Inches(1.0), Inches(2.05), Inches(2.5), Inches(0.5), h, 18, c, True)
    # Tavsif
    txt(s, l + Inches(0.3), Inches(2.7), Inches(3.3), Inches(1.3), b, 14, SLATE)

# Davlat strategiyasi paneli
panel = shadow_box(s, Inches(0.6), Inches(4.5), Inches(12.1), Inches(2.1), GOLD_PALE, GOLD)
txt(s, Inches(0.9), Inches(4.7), Inches(11.5), Inches(0.5), "🇺🇿  DAVLAT STRATEGIYASI BILAN BEVOSITA MOSLIGI", 16, NAVY, True)
txt(s, Inches(0.9), Inches(5.25), Inches(11.5), Inches(1.3),
    "•  «Raqamli O'zbekiston – 2030» strategiyasi — ta'limni raqamlashtirish yo'nalishi\n"
    "•  Yoshlarga oid davlat siyosati — iqtidorli yoshlar tashabbuslarini qo'llab-quvvatlash\n"
    "•  Import almashtirish siyosati — xorijiy IT yechimlarni mahalliy mahsulotga almashtirish", 14, SLATE)
footer(s, 2)

# ======================================================================
# SLAYD 3 — MUAMMO (4 ta statistika)
# ======================================================================
s = new_slide()
title(s, "Muammo: Kutubxonalardagi Asosiy Kamchiliklar", "Bugungi holat — raqamlar bilan")

stats = [
    ("15–20", "DAQIQA", "Vaqt yo'qotish\nkitob qidirishga", ROSE, ROSE_DARK),
    ("~40%", "BO'SH QAYTISH", "Kitob band —\nbo'sh kelish", AMBER, GOLD_DARK),
    ("5–8%", "YO'QOTISH", "Kitob fondi\nyiliga yo'qoladi", ROSE, ROSE_DARK),
    ("0", "ANALITIKA", "Statistika\numuman yo'q", SLATE, NAVY_DARK),
]
for i, (num, lbl, desc, c, c2) in enumerate(stats):
    l = Inches(0.6 + i * 3.1)
    card = shadow_box(s, l, Inches(1.7), Inches(2.9), Inches(3.3), WHITE, c)
    # Yuqori rangli chiziq
    box(s, l, Inches(1.7), Inches(2.9), Inches(0.12), c)
    # Katta raqam
    txt(s, l, Inches(2.1), Inches(2.9), Inches(1.0), num, 56, c, True, PP_ALIGN.CENTER)
    # Label
    txt(s, l, Inches(3.3), Inches(2.9), Inches(0.5), lbl, 14, c2, True, PP_ALIGN.CENTER)
    # Tavsif
    txt(s, l + Inches(0.2), Inches(3.9), Inches(2.5), Inches(1.0), desc, 13, SLATE, align=PP_ALIGN.CENTER)

# Pastki xabar
msg_box = shadow_box(s, Inches(0.6), Inches(5.3), Inches(12.1), Inches(1.3), NAVY_DARK)
txt(s, Inches(0.9), Inches(5.5), Inches(11.5), Inches(1.0),
    "Bu — faqat BIR universitet. O'zbekistonda 100+ OTM va 10 000+ maktab kutubxonasi\n"
    "xuddi shu muammoni boshdan kechirmoqda.", 15, WHITE, True, PP_ALIGN.CENTER)
footer(s, 3)

# ======================================================================
# SLAYD 4 — YECHIM (Jadval)
# ======================================================================
s = new_slide()
title(s, "Yechim: Muammo ➔ KitobBor ➔ Natija")

rows, cols = 5, 3
tbl = s.shapes.add_table(rows, cols, Inches(0.6), Inches(1.6), Inches(12.1), Inches(4.2)).table
tbl.columns[0].width = Inches(4.3)
tbl.columns[1].width = Inches(4.6)
tbl.columns[2].width = Inches(3.2)

data = [
    ["MUAMMO", "KITOBBOR YECHIMI", "NATIJA"],
    ["15–20 daq. qidirish\nva yozdirish", "Onlayn katalog + 2 soatlik bron\n+ 3 soniyada NFC orqali olish", "90% vaqt\ntejaldi"],
    ["40% bo'sh qaytish", "Real-time 'Mavjud/Band' statusi\nva elektron navbat", "0%\novoragarchilik"],
    ["5–8% kitob yo'qolishi", "Avtomatik raqamli loglar,\nhar bir nusxa egasi nazorati", "Yo'qotish\n−85%"],
    ["Analitika yo'qligi", "Admin dashboard: real-time\nstatistika, top kitoblar", "100% shaffof\nhisobot"],
]
for r in range(rows):
    for c in range(cols):
        cell = tbl.cell(r, c)
        cell.text = data[r][c]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        for p in cell.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER if r == 0 else PP_ALIGN.LEFT
            p.space_after = Pt(2)
            for run in p.runs:
                run.font.size = Pt(15 if r == 0 else 13)
                run.font.bold = (r == 0)
                run.font.color.rgb = WHITE if r == 0 else NAVY
                run.font.name = "Calibri"
        if r == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = NAVY
        elif c == 2:
            cell.fill.solid(); cell.fill.fore_color.rgb = GOLD_PALE
        else:
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if r % 2 else LIGHT
footer(s, 4)

# ======================================================================
# SLAYD 5 — JARAYON (4 bosqich)
# ======================================================================
s = new_slide()
title(s, "Jarayon: Qanday Ishlaydi?", "Talaba yo'li — 4 bosqichda")

steps = [
    ("01", "🔍", "Qidirish\nva Bron", "Talaba telefon/computer'dan kitobni topadi va 2 soatga bron qiladi.", NAVY),
    ("02", "📡", "NFC\nIdentifikatsiya", "Shaxsiy NFC kartasini terminalga tekkizadi — 3 soniya.", GOLD_DARK),
    ("03", "⚡", "Avtomatik\nRasmiylashtirish", "Tizim JWT orqali tasdiqlaydi, kitobni biriktiradi.", EMERALD_DARK),
    ("04", "📊", "Real-time\nNazorat", "PostgreSQL va Admin panel soniyalar ichida yangilanadi.", ROSE),
]
for i, (n, icon, h, b, c) in enumerate(steps):
    l = Inches(0.6 + i * 3.1)
    card = shadow_box(s, l, Inches(1.8), Inches(2.9), Inches(3.4), WHITE, c)
    box(s, l, Inches(1.8), Inches(2.9), Inches(0.12), c)
    
    # Raqam doirasi
    circle(s, l + Inches(1.05), Inches(2.0), Inches(0.8), c, n, WHITE, 22)
    
    # Ikonka
    txt(s, l + Inches(1.05), Inches(2.95), Inches(0.8), Inches(0.5), icon, 24, c, True, PP_ALIGN.CENTER)
    
    # Sarlavha
    txt(s, l, Inches(3.5), Inches(2.9), Inches(0.8), h, 16, NAVY, True, PP_ALIGN.CENTER)
    
    # Tavsif
    txt(s, l + Inches(0.25), Inches(4.3), Inches(2.4), Inches(0.8), b, 12, SLATE, align=PP_ALIGN.CENTER)
    
    # Arrow
    if i < 3:
        txt(s, l + Inches(2.7), Inches(3.3), Inches(0.6), Inches(0.6), "➔", 28, GOLD, True, PP_ALIGN.CENTER)

# Pastki natija
result = shadow_box(s, Inches(0.6), Inches(5.5), Inches(12.1), Inches(0.8), GOLD_PALE, GOLD)
txt(s, Inches(0.6), Inches(5.6), Inches(12.1), Inches(0.6),
    "⏱️  Umumiy vaqt: an'anaviy 20 daqiqa  ➔  KitobBor bilan 3 soniya", 20, NAVY, True, PP_ALIGN.CENTER)
footer(s, 5)

# ======================================================================
# SLAYD 6 — TEXNOLOGIYA
# ======================================================================
s = new_slide()
title(s, "Texnik Arxitektura", "Zamonaviy, ochiq kodli va kengaytiriladigan stek")

cols_data = [
    ("💻", "SOFTWARE", ["Python (FastAPI)", "PostgreSQL", "Docker + Nginx", "JavaScript / Tailwind", "Open-source"], NAVY),
    ("🔒", "SECURITY", ["bcrypt shifrlash", "JWT Bearer Auth", "RBAC (4 rol)", "Ma'lumotlar UZ ichida", ".env maxfiylik"], GOLD_DARK),
    ("📡", "HARDWARE", ["Arduino Uno / ESP32", "MFRC522 NFC moduli", "LCD/TFT ekran", "PySerial bridge", "LED indikator"], EMERALD_DARK),
]
for i, (icon, h, items, c) in enumerate(cols_data):
    l = Inches(0.6 + i * 4.1)
    card = shadow_box(s, l, Inches(1.7), Inches(3.8), Inches(4.0), WHITE, c)
    box(s, l, Inches(1.7), Inches(3.8), Inches(0.7), c)
    
    # Ikonka
    txt(s, l, Inches(1.85), Inches(3.8), Inches(0.5), icon, 22, WHITE, True, PP_ALIGN.CENTER)
    # Sarlavha
    txt(s, l, Inches(2.2), Inches(3.8), Inches(0.4), h, 18, WHITE, True, PP_ALIGN.CENTER)
    
    # Elementlar
    for j, it in enumerate(items):
        txt(s, l + Inches(0.3), Inches(2.6 + j * 0.62), Inches(3.3), Inches(0.5), "●  " + it, 14, NAVY)

# Pastki narx
price = shadow_box(s, Inches(0.6), Inches(5.9), Inches(12.1), Inches(0.8), GOLD_PALE, GOLD)
txt(s, Inches(0.6), Inches(6.0), Inches(12.1), Inches(0.6),
    "💰  5–7x ARZON  —  $10 000+ turuvchi xorijiy RFID/NFC tizimlarga nisbatan mahalliy yechim", 18, GOLD_DARK, True, PP_ALIGN.CENTER)
footer(s, 6)

# ======================================================================
# SLAYD 7 — MVP TAYYOR
# ======================================================================
s = new_slide()
title(s, "Hozirgi Holat: Bu SO'Z EMAS — BU ISHLAYDI", "Loyiha allaqachon tayyor va jonli")

done = [
    ("✅", "555 ta noyob kitob", "7 315 nusxa bilan raqamli katalogda", EMERALD),
    ("✅", "Backend + DB", "FastAPI + PostgreSQL, to'liq ishlaydi", EMERALD),
    ("✅", "Xavfsizlik", "bcrypt + JWT + RBAC joriy etilgan", EMERALD),
    ("✅", "Web interfeys", "Qidiruv, filtr, bron, navbat, admin", EMERALD),
    ("✅", "Mobil moslashuv", "Telefon va planshetda ishlaydi", EMERALD),
    ("🔧", "NFC hardware", "Prototip yig'ilmoqda (Arduino)", AMBER),
]
for i, (ic, h, b, c) in enumerate(done):
    row, col = divmod(i, 3)
    l = Inches(0.6 + col * 4.1)
    t = Inches(1.8 + row * 1.9)
    card = shadow_box(s, l, t, Inches(3.8), Inches(1.7), WHITE, c)
    box(s, l, t, Inches(3.8), Inches(0.12), c)
    
    # Ikonka
    txt(s, l + Inches(0.2), t + Inches(0.2), Inches(0.6), Inches(0.6), ic, 26, c, True)
    # Sarlavha
    txt(s, l + Inches(0.85), t + Inches(0.25), Inches(2.8), Inches(0.5), h, 16, NAVY, True)
    # Tavsif
    txt(s, l + Inches(0.85), t + Inches(0.8), Inches(2.8), Inches(0.8), b, 13, SLATE)

# Pastki havola
link = shadow_box(s, Inches(0.6), Inches(5.7), Inches(12.1), Inches(0.8), NAVY_DARK)
txt(s, Inches(0.6), Inches(5.8), Inches(12.1), Inches(0.6),
    "🔗  Jonli demo:  kitobbor.vercel.app   |   📂  GitHub: Starlight1506/KitobBor", 17, GOLD_LIGHT, True, PP_ALIGN.CENTER)
footer(s, 7)

# ======================================================================
# SLAYD 8 — IJTIMOIY TA'SIR
# ======================================================================
s = new_slide()
title(s, "Ijtimoiy Ta'sir: Raqamlar Orqasidagi Foyda", "Bir universitet — 3 000 talaba uchun")

impact = [
    ("36 000", "SOAT / YIL", "Talabalar qidirishga\nsarflaydigan vaqt tejaldi", NAVY),
    ("12 000", "KUN / YIL", "Kutubxonachilarning\nqo'lda yozish vaqti kamayadi", GOLD_DARK),
    ("85%", "YO'QOTISH KAMAYDI", "Kitob yo'qolishi\noldini olinadi", EMERALD_DARK),
    ("100%", "SHAFFOFLIK", "Har bir kitob kimga\nberilgani aniq ko'rinadi", ROSE),
]
for i, (num, lbl, desc, c) in enumerate(impact):
    l = Inches(0.6 + i * 3.1)
    card = shadow_box(s, l, Inches(1.7), Inches(2.9), Inches(2.8), c)
    
    # Katta raqam
    txt(s, l, Inches(2.0), Inches(2.9), Inches(0.9), num, 44, WHITE, True, PP_ALIGN.CENTER)
    # Label
    txt(s, l, Inches(2.9), Inches(2.9), Inches(0.5), lbl, 14, GOLD_LIGHT, True, PP_ALIGN.CENTER)
    # Tavsif
    txt(s, l + Inches(0.2), Inches(3.5), Inches(2.5), Inches(0.9), desc, 12, WHITE, align=PP_ALIGN.CENTER)

# Respublika prognozi
prog = shadow_box(s, Inches(0.6), Inches(4.8), Inches(12.1), Inches(1.6), GOLD_PALE, GOLD)
txt(s, Inches(0.9), Inches(5.0), Inches(11.5), Inches(0.5), "🎓  RESPUBLIKA MIQYOSIDA (3-yil prognoz)", 16, NAVY, True)
txt(s, Inches(0.9), Inches(5.55), Inches(11.5), Inches(0.8),
    "40+ muassasa · 150 000+ foydalanuvchi · 600 000+ kitob · yiliga 2 000 000+ tranzaksiya\n"
    "Bu — millionlab soat tejaladigan va o'n minglab kitob saqlanib qoladigan milliy miqyosli ta'sir.", 14, SLATE)
footer(s, 8)

# ======================================================================
# SLAYD 9 — O'SISH PROGNOZI (Grafik)
# ======================================================================
s = new_slide()
title(s, "O'sish Prognozi: 3 Bosqichli Strategiya")

# Grafik
chart_data = CategoryChartData()
chart_data.categories = ["1-yil", "2-yil", "3-yil"]
chart_data.add_series("Foydalanuvchilar (ming)", (3.0, 35.0, 150.0))
chart_data.add_series("Muassasalar soni", (1, 10, 40))
gframe = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.6), Inches(7.0), Inches(4.6), chart_data)
chart = gframe.chart
chart.has_legend = True
chart.legend.position = XL_LEGEND_POSITION.BOTTOM
chart.legend.include_in_layout = False
chart.font.size = Pt(12)
chart.font.color.rgb = NAVY

# Bosqichlar
stages = [
    ("1-YIL · PILOT", "1 OTM (TIU) · 3 000+ talaba\n15 000+ kitob · 5 000 NFC/oy", NAVY),
    ("2-YIL · TOSHKENT", "10 OTM va maktab\n35 000+ foydalanuvchi · 150 000 kitob", GOLD_DARK),
    ("3-YIL · RESPUBLIKA", "40+ muassasa · B2B SaaS\n150 000+ foydalanuvchi · 600 000 kitob", EMERALD_DARK),
]
for i, (h, b, c) in enumerate(stages):
    t = Inches(1.7 + i * 1.55)
    card = shadow_box(s, Inches(8.0), t, Inches(4.7), Inches(1.4), WHITE, c)
    box(s, Inches(8.0), t, Inches(0.12), Inches(1.4), c)
    txt(s, Inches(8.3), t + Inches(0.15), Inches(4.2), Inches(0.4), h, 15, c, True)
    txt(s, Inches(8.3), t + Inches(0.55), Inches(4.2), Inches(0.8), b, 12, SLATE)
footer(s, 9)

# ======================================================================
# SLAYD 10 — BIZNES MODEL
# ======================================================================
s = new_slide()
title(s, "Biznes Model va Tejamkorlik", "Davlat byudjeti uchun foydali")

bm = [
    ("💼", "SaaS OBUNA", "B2B oylik/yillik texnik xizmat\n+ NFC to'plam sotuvi", NAVY),
    ("🇺🇿", "IMPORT ALMASHTIRISH", "$10 000+ xorijiy tizim o'rniga\nmahalliy yechim — 5–7x arzon", GOLD_DARK),
    ("💸", "BYUDJET TEJASH", "Kuniga 3–4 soat xodim vaqti\n= yiliga millionlab so'm", EMERALD_DARK),
]
for i, (icon, h, b, c) in enumerate(bm):
    l = Inches(0.6 + i * 4.1)
    card = shadow_box(s, l, Inches(1.7), Inches(3.8), Inches(2.4), WHITE, c)
    box(s, l, Inches(1.7), Inches(3.8), Inches(0.12), c)
    txt(s, l + Inches(0.3), Inches(2.0), Inches(0.6), Inches(0.6), icon, 28, c, True)
    txt(s, l + Inches(1.0), Inches(2.0), Inches(2.5), Inches(0.6), h, 17, c, True)
    txt(s, l + Inches(0.3), Inches(2.7), Inches(3.3), Inches(1.2), b, 14, SLATE)

# Pastki panel
panel = shadow_box(s, Inches(0.6), Inches(4.4), Inches(12.1), Inches(2.0), NAVY_DARK)
txt(s, Inches(0.9), Inches(4.6), Inches(11.5), Inches(0.5), "💡  NIMA UCHUN DAVLATGA FOYDALI?", 18, GOLD_LIGHT, True)
txt(s, Inches(0.9), Inches(5.2), Inches(11.5), Inches(1.1),
    "•  Bir marta investitsiya — ko'p muassasaga qo'llaniladi (masshtablanuvchan)\n"
    "•  Soliq imtiyozlari (IT Park rezidenti) va ish o'rinlari yaratiladi\n"
    "•  Ma'lumotlar suvereniteti — barcha ma'lumot O'zbekiston ichida saqlanadi", 15, WHITE)
footer(s, 10)

# ======================================================================
# SLAYD 11 — JAMOA / MUALLIF
# ======================================================================
s = new_slide()
title(s, "Jamoa va Muallif", "Kim bu loyihani yaratdi?")

# Chap: Muallif kartochkasi
author_card = shadow_box(s, Inches(0.6), Inches(1.7), Inches(5.8), Inches(4.6), WHITE, GOLD)
# Avatar doirasi
circle(s, Inches(0.9), Inches(2.0), Inches(1.6), NAVY, "AI", GOLD_LIGHT, 48)
# Ism
txt(s, Inches(2.7), Inches(2.1), Inches(3.5), Inches(0.5), "Asadxoja Inomiddinov", 22, NAVY, True)
# Lavozim
txt(s, Inches(2.7), Inches(2.7), Inches(3.5), Inches(0.5), "Loyiha rahbari · Bosh dasturchi", 14, GOLD_DARK, True)
# Universitet
txt(s, Inches(2.7), Inches(3.2), Inches(3.5), Inches(0.5), "TIU talabasi · 2026", 13, SLATE)
# Ko'nikmalar
txt(s, Inches(0.9), Inches(3.9), Inches(5.2), Inches(2.2),
    "Texnik ko'nikmalar:\n"
    "•  Python, FastAPI, PostgreSQL\n"
    "•  JavaScript, HTML/CSS, Tailwind\n"
    "•  Docker, Git, Linux\n"
    "•  IoT: Arduino, NFC (RC522)\n"
    "•  To'liq loyiha muallifi (555 kitob bazasi)", 14, SLATE)

# O'ng: Reja kartochkasi
plan_card = shadow_box(s, Inches(6.9), Inches(1.7), Inches(5.8), Inches(4.6), NAVY_DARK)
txt(s, Inches(7.2), Inches(2.0), Inches(5.2), Inches(0.6), "🚀  YAKUNIGA YETKAZISH REJASI", 17, GOLD_LIGHT, True)
plan = [
    ("1–2 hafta", "NFC hardware prototipini yig'ish va test"),
    ("3–4 hafta", "PDF preview (15%) tizimini joriy etish"),
    ("1–2 oy", "TIU kutubxonasida pilot ishga tushirish"),
    ("3 oy", "Bildirishnoma (Telegram/Email) tizimi"),
    ("6 oy", "Ikkinchi OTMga kengaytirish"),
]
for i, (w, t) in enumerate(plan):
    # Vaqt belgisi
    txt(s, Inches(7.2), Inches(2.7 + i * 0.7), Inches(1.5), Inches(0.5), w, 13, GOLD_LIGHT, True)
    # Tavsif
    txt(s, Inches(8.8), Inches(2.7 + i * 0.7), Inches(3.7), Inches(0.6), t, 13, WHITE)
footer(s, 11)

# ======================================================================
# SLAYD 12 — SO'ROV + XULOSA
# ======================================================================
s = new_slide(NAVY_DARK)

# Orqa fon
box(s, 0, 0, SW, SH, NAVY_DARK)
box(s, 0, 0, Inches(6), SH, NAVY)

# Dekorativ doiralar
circle(s, Inches(10), Inches(-1), Inches(3), GOLD_DARK)
circle(s, Inches(-1), Inches(5), Inches(2), GOLD)

# Asosiy sarlavha
txt(s, Inches(0.6), Inches(0.8), Inches(12.1), Inches(1.2), "Kelajak kutubxonasini\nbugun quramiz!", 48, WHITE, True, PP_ALIGN.CENTER)

# Ajratuvchi chiziq
box(s, Inches(5.7), Inches(2.2), Inches(2.0), Inches(0.06), GOLD)

# Asosiy xabar
txt(s, Inches(0.6), Inches(2.5), Inches(12.1), Inches(1.0),
    "Menga kerak bo'lgan narsa — bitta pilot maydon, bir nechta NFC terminali\nva rasmiy ruxsat. Qolganini yosh o'z ko'zi bilan qiladi.", 20, GOLD_LIGHT, align=PP_ALIGN.CENTER)

# Byudjet va ruxsatlar
budget_box = shadow_box(s, Inches(0.6), Inches(3.7), Inches(5.8), Inches(2.5), NAVY, GOLD)
txt(s, Inches(0.9), Inches(3.9), Inches(5.2), Inches(0.5), "💵  BYUDJET", 16, GOLD_LIGHT, True)
budget_items = [
    "NFC terminal stendi (×2) — 4 mln",
    "Talabalar NFC kartalari — 20 mln",
    "Server / hosting — 8 mln",
    "JAMI: ≈ 48 mln so'm"
]
for i, item in enumerate(budget_items):
    txt(s, Inches(0.9), Inches(4.4 + i * 0.45), Inches(5.2), Inches(0.4), item, 13, WHITE if i < 3 else GOLD_LIGHT, i == 3)

# Ruxsatlar
perm_box = shadow_box(s, Inches(6.9), Inches(3.7), Inches(5.8), Inches(2.5), NAVY, GOLD)
txt(s, Inches(7.2), Inches(3.9), Inches(5.2), Inches(0.5), "📜  RUXSATLAR", 16, GOLD_LIGHT, True)
perms = [
    "Pilot maydon: TIU kutubxonasi",
    "NFC kartalar chiqarish buyrug'i",
    "Ma'lumotlar bazasiga kirish",
    "Shaxsiy ma'lumotlar roziligi"
]
for i, p in enumerate(perms):
    txt(s, Inches(7.2), Inches(4.4 + i * 0.45), Inches(5.2), Inches(0.4), "☑  " + p, 13, WHITE)

# Aloqa
contact = shadow_box(s, Inches(3.2), Inches(6.4), Inches(7.0), Inches(0.8), NAVY, GOLD)
txt(s, Inches(3.2), Inches(6.5), Inches(7.0), Inches(0.6),
    "Asadxoja Inomiddinov  ·  asadxoja18@gmail.com  ·  github.com/Starlight1506/KitobBor", 13, GOLD_LIGHT, align=PP_ALIGN.CENTER)

# Yakuniy shior
txt(s, Inches(0.6), Inches(7.15), Inches(12.1), Inches(0.35),
    "«Raqamli O'zbekiston – 2030» ni yoshlar yozadi.", 14, GOLD_LIGHT, True, PP_ALIGN.CENTER)

# ============ SAQLASH ============
prs.save("KitobBor_Pitch_Taqdimot.pptx")
print("=" * 60)
print("  🎨 TAQDIMOT TAYYOR!")
print("=" * 60)
print(f"  📁 Fayl: KitobBor_Pitch_Taqdimot.pptx")
print(f"  📊 Slaydlar: {len(prs.slides)} ta")
print(f"  🎯 Dizayn: Zamonaviy, gradient, yumaloq shakllar")
print("=" * 60)
