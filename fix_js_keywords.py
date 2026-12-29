from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Alifbo skripti buzgan JS kalit so'zlarini tiklash
c = c.replace("boxŞadow", "boxShadow")
c = c.replace("appendÇild", "appendChild")
c = c.replace("submitBarcodeÇeckout", "submitBarcodeCheckout")

F.write_text(c, encoding="utf-8")

print("boxShadow:", c.count("boxShadow"))
print("appendChild:", c.count("appendChild"))
print("submitBarcodeCheckout:", c.count("submitBarcodeCheckout"))
print("QOLGAN BUZILGANLAR:", c.count("Çild"), c.count("Şadow"), c.count("Çeckout"))
