from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. Premium CSS qo'shish =====
if "premium-minimal-v1" not in c:
    css = '''
/* ===== MODERN PREMIUM MINIMALISM ===== */
:root {
  --bg-primary: #0B3028;
  --bg-secondary: #0f3d33;
  --accent-gold: #C9A85B;
  --text-ivory: #F5F1E7;
  --text-beige: #d4cfc4;
  --border-subtle: rgba(201, 168, 91, 0.2);
}

body {
  background: linear-gradient(135deg, #0B3028 0%, #0f3d33 100%) !important;
  color: var(--text-ivory) !important;
}

/* Header */
header {
  background: rgba(11, 48, 40, 0.95) !important;
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border-subtle) !important;
}

.nav-pill {
  color: var(--text-beige) !important;
}

.nav-pill.bg-navy {
  background: var(--accent-gold) !important;
  color: var(--bg-primary) !important;
}

/* Hero section */
#hero-section {
  background: transparent !important;
  border-bottom: 1px solid var(--border-subtle) !important;
}

.hero-badge-v2 {
  background: rgba(201, 168, 91, 0.1) !important;
  border-color: var(--accent-gold) !important;
  color: var(--text-ivory) !important;
}

.hero-title-gradient {
  background: linear-gradient(135deg, var(--text-ivory) 0%, var(--accent-gold) 100%) !important;
  -webkit-background-clip: text !important;
  -webkit-text-fill-color: transparent !important;
}

.hero-desc-highlight {
  color: var(--text-ivory) !important;
}

.hero-desc-highlight-gold {
  color: var(--accent-gold) !important;
}

.hero-search-v2 {
  background: rgba(245, 241, 231, 0.95) !important;
  border-color: var(--border-subtle) !important;
}

.hero-search-v2 input {
  color: var(--bg-primary) !important;
}

.hero-search-v2 input::placeholder {
  color: #94a3b8 !important;
}

/* Buttons */
button.bg-navy {
  background: var(--accent-gold) !important;
  color: var(--bg-primary) !important;
}

button.bg-white {
  background: transparent !important;
  border-color: var(--accent-gold) !important;
  color: var(--accent-gold) !important;
}

/* Book cards */
.hardcover-book {
  background: linear-gradient(135deg, #0f3d33 0%, #0B3028 100%) !important;
  border: 1px solid var(--border-subtle) !important;
}

.hardcover-book.gold-variant {
  background: linear-gradient(135deg, var(--accent-gold) 0%, #96762f 100%) !important;
}

.hardcover-inner-frame {
  background: rgba(11, 48, 40, 0.8) !important;
}

/* Float cards */
.float-hero-card {
  background: rgba(15, 61, 51, 0.9) !important;
  border-color: var(--border-subtle) !important;
  backdrop-filter: blur(8px);
}

.float-hero-card p {
  color: var(--text-ivory) !important;
}

/* Catalog section */
#catalog-section {
  background: transparent !important;
}

/* Text colors */
.text-navy {
  color: var(--text-ivory) !important;
}

.text-gold {
  color: var(--accent-gold) !important;
}

.text-slate-600 {
  color: var(--text-beige) !important;
}

/* Remove excessive decorations */
.pointer-events-none svg {
  opacity: 0.05 !important;
}

/* Scrollbar */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: var(--bg-primary);
}

::-webkit-scrollbar-thumb {
  background: var(--accent-gold);
  border-radius: 4px;
}

/* Selection */
::selection {
  background: var(--accent-gold);
  color: var(--bg-primary);
}
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("Premium CSS qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
