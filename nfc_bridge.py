"""
KitobBor NFC Bridge — Deploy versiyaga moslashtirilgan
3 rejimda ishlaydi:
  1. Deploy (default): Render backend + Vercel frontend
  2. Local (--local):   127.0.0.1:8000 backend + 127.0.0.1:5500 frontend
  3. Test  (--test):    Backend'ga so'rov yubormaydi, faqat UID log qiladi

Foydalanish:
  python3 nfc_bridge.py          # Deploy rejimi
  python3 nfc_bridge.py --local  # Local test
  python3 nfc_bridge.py --test   # Faqat UID o'qish
"""

import os
import sys
import time
import glob
import argparse
import webbrowser
import requests
import webbrowser  # <<< 1. YANGI QO'SHILADI: Brauzerni ochish uchun
import sys

<<<<<<< HEAD
try:
    import serial
except ImportError:
    print("❌ 'pyserial' kutubxonasi topilmadi!")
    print("   O'rnatish: pip install pyserial")
    sys.exit(1)


# ============================================================
# 1. KONFIGURATSIYA (3 ta rejim)
# ============================================================
MODES = {
    "deploy": {
        "api": "https://kitobbor.onrender.com/api/nfc/login",
        "frontend": "https://kitobbor.vercel.app",
        "label": "🌐 DEPLOY (Render + Vercel)"
    },
    "local": {
        "api": "http://127.0.0.1:8000/api/nfc/login",
        "frontend": "http://127.0.0.1:5500/index.html",
        "label": "🏠 LOCAL (127.0.0.1)"
    },
    "test": {
        "api": None,  # Backend'ga so'rov yubormaydi
        "frontend": None,
        "label": "🔧 TEST (Faqat UID o'qish)"
    }
}

BAUD_RATE = 9600
REQUEST_TIMEOUT = 30
RECONNECT_DELAY = 3


# ============================================================
# 2. ARGUMENTLARNI O'QISH
# ============================================================
def parse_args():
    parser = argparse.ArgumentParser(description="KitobBor NFC Bridge")
    parser.add_argument(
        "--mode",
        choices=["deploy", "local", "test"],
        default="deploy",
        help="Ishlash rejimi (default: deploy)"
    )
    parser.add_argument(
        "--port",
        default=None,
        help="Arduino port (avtomatik aniqlanadi agar berilmasa)"
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Brauzerni avtomatik ochmasin"
    )
    return parser.parse_args()


# ============================================================
# 3. ARDUINO PORTNI TOPISH
# ============================================================
def find_arduino_port(explicit_port=None):
    """Arduino ulangan portni topish"""
    if explicit_port:
        return explicit_port
    
=======
# === SOZLAMALAR ===
API_URL = os.getenv("KITOBBOR_API_URL", "https://kitobbor.onrender.com/api/nfc/confirm")
FRONTEND_URL = os.getenv("KITOBBOR_FRONTEND_URL", "https://kitobbor.vercel.app") # <<< 2. YANGI QO'SHILADI
BAUD_RATE = 9600
REQUEST_TIMEOUT = 30

def find_arduino_port():
    """Arduino ulangan portni avtomatik topish (Windows va Linux uchun)"""
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
    if sys.platform.startswith('win'):
        ports = [f"COM{i}" for i in range(1, 20)]
    else:
        ports = sorted(glob.glob("/dev/ttyACM*") + glob.glob("/dev/ttyUSB*"))
<<<<<<< HEAD
    
    return ports[0] if ports else None


# ============================================================
# 4. BACKEND'GA SO'ROV YUBORISH
# ============================================================
def send_to_backend(uid: str, api_url: str):
    """NFC UID ni backend'ga yuborish va JWT token olish"""
    try:
        resp = requests.post(
            api_url,
            json={"nfc_uid": uid, "uid": uid},
            timeout=REQUEST_TIMEOUT,
            headers={"Content-Type": "application/json"}
        )
        
        if resp.status_code in (200, 201):
            data = resp.json() if resp.content else {}
            return True, data
        else:
            return False, f"HTTP {resp.status_code}: {resp.text}"
            
    except requests.exceptions.Timeout:
        return False, "Backend javob bermadi (timeout)"
    except requests.exceptions.ConnectionError:
        return False, "Backend'ga ulanib bo'lmadi"
    except Exception as e:
        return False, str(e)


# ============================================================
# 5. ASOSIY LOOP
# ============================================================
def run_bridge(mode: str, explicit_port: str = None, no_browser: bool = False):
    config = MODES[mode]
    api_url = config["api"]
    frontend_url = config["frontend"]
    
    print("=" * 60)
    print(f"🚀 KitobBor NFC Bridge — {config['label']}")
    print("=" * 60)
    
    if api_url:
        print(f"🌐 Backend:   {api_url}")
    if frontend_url:
        print(f"🌐 Frontend:  {frontend_url}")
    print(f"⚙️  Baud rate: {BAUD_RATE}")
    print("=" * 60)
    print()
=======
    return ports[0] if ports else None

def run_bridge():
    print("🚀 KitobBor NFC Bridge ishga tushdi...")
    print(f"🌐 Backend URL: {API_URL}")
    print(f"🌐 Frontend URL: {FRONTEND_URL}")
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
    
    while True:
        port = find_arduino_port(explicit_port)
        if not port:
<<<<<<< HEAD
            print(f"⏳ Arduino topilmadi. {RECONNECT_DELAY}s dan keyin qayta urinaman...")
            time.sleep(RECONNECT_DELAY)
=======
            print("⏳ Arduino topilmadi. 3 soniyadan keyin qayta tekshiriladi...")
            time.sleep(3)
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
            continue
        
        try:
            print(f"🔌 Ulanmoqda: {port} ({BAUD_RATE} baud)...")
            with serial.Serial(port, BAUD_RATE, timeout=1) as ser:
<<<<<<< HEAD
                time.sleep(2)  # Arduino auto-reset kutish
                ser.reset_input_buffer()
                print(f"✅ Ulandi: {port}")
                print("📡 NFC kartani o'quvchiga tekkizing...\n")
=======
                time.sleep(2) # Arduino auto-reset kutish
                ser.reset_input_buffer()
                print(f"✅ Ulandi: {port}. NFC kartani tekkizing!\n")
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
                
                while True:
                    raw = ser.readline().decode("utf-8", errors="ignore").strip()
                    if not raw:
                        continue
                    
<<<<<<< HEAD
                    # Arduino debug xabarlari
=======
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
                    if not raw.startswith("UID:"):
                        print(f"  [Arduino] {raw}")
                        continue
                    
<<<<<<< HEAD
                    # UID qatori
                    uid = raw.split("UID:", 1)[1].strip().upper()
                    print(f"\n💳 Karta o'qildi -> UID: {uid}")
                    
                    # TEST rejimi — backend'ga so'rov yubormaydi
                    if mode == "test":
                        print("  [Test] Backend'ga so'rov yuborilmadi")
                        ser.write(f"OK:TEST MODE\n".encode("utf-8"))
                        continue
                    
                    # Backend'ga so'rov
                    ok, result = send_to_backend(uid, api_url)
                    
                    if ok:
                        # Muvaffaqiyatli javob
                        token = result.get("token", "")
                        name = result.get("name", "Foydalanuvchi")
                        message = result.get("message", "Muvaffaqiyatli")
                        status = result.get("status", "success")
                        
                        print(f"  ✅ {name}")
                        
                        # Brauzerni ochish
                        if token and frontend_url and not no_browser:
                            login_url = f"{frontend_url}?token={token}"
                            print(f"  🌐 Brauzer ochilmoqda: {login_url}")
                            try:
                                webbrowser.open(login_url)
                            except Exception as e:
                                print(f"  ⚠️  Brauzer ochishda xato: {e}")
                        
                        # Arduino'ga javob
                        ser.write(f"OK:{message}\n".encode("utf-8"))
                    else:
                        # Xato javob
                        print(f"  ❌ {result}")
                        ser.write(f"ERR:{result}\n".encode("utf-8"))
                    
                    print()  # Bo'sh qator
                    
=======
                    uid = raw.split("UID:", 1)[1].strip().upper()
                    print(f"💳 Karta o'qildi -> UID: {uid}")
                    
                    # Backendga so'rov yuborish
                    try:
                        resp = requests.post(
                            API_URL,
                            json={"nfc_uid": uid, "uid": uid},
                            timeout=REQUEST_TIMEOUT,
                        )
                        
                        if resp.status_code in (200, 201):
                            data = resp.json() if resp.content else {}
                            
                            # Backend shunday qaytarishi kerak: 
                            # {"status": "success", "token": "xyz123", "name": "Ali Valiyev", "message": "Xush kelibsiz"}
                            status = data.get("status", "success")
                            token = data.get("token", "") # <<< 3. YANGI: Token olish
                            name = data.get("name", "Foydalanuvchi")
                            message = data.get("message", "Muvaffaqiyatli")
                            
                            print(f"🟢 BAZA TASDIQLADI: {name}")
                            
                            # <<< 4. YANGI QO'SHILADI: Brauzerni avtomatik ochish >>>
                            if token:
                                login_url = f"{FRONTEND_URL}/dashboard?token={token}"
                                print(f"🌐 Brauzer ochilmoqda: {login_url}")
                                webbrowser.open(login_url)
                            
                            # Arduino ga OLED uchun xabar yuborish
                            ser.write(f"OK:{message}\n".encode("utf-8"))
                            
                        else:
                            error_msg = f"HTTP {resp.status_code}"
                            print(f"🔴 RAD ETILDI: {error_msg}")
                            ser.write(f"ERR:{error_msg}\n".encode("utf-8"))
                            
                    except requests.exceptions.RequestException as e:
                        print(f"🔴 Tarmoq xatosi: {e}")
                        ser.write(f"ERR:Tarmoq xatosi\n".encode("utf-8"))
                        
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
        except serial.SerialException as e:
            print(f"\n⚠️  Port xatosi: {e}")
            print(f"   {RECONNECT_DELAY}s dan keyin qayta ulanaman...\n")
            time.sleep(RECONNECT_DELAY)
        except KeyboardInterrupt:
            print("\n\n🛑 NFC Bridge to'xtatildi (Ctrl+C)")
            break
        except Exception as e:
            print(f"\n⚠️  Noma'lum xato: {e}")
            time.sleep(RECONNECT_DELAY)

<<<<<<< HEAD

# ============================================================
# 6. DASTUR KIRISH NUQTASI
# ============================================================
=======
>>>>>>> 0dd9191af7fd4897a22079bda2a4e342025c2e97
if __name__ == "__main__":
    args = parse_args()
    run_bridge(
        mode=args.mode,
        explicit_port=args.port,
        no_browser=args.no_browser
    )
