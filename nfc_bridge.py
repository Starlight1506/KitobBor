"""
KitobBor NFC Bridge — Deploy versiya (Status tekshiruvi bilan)
"""
import os
import sys
import time
import glob
import argparse
import subprocess
import requests

try:
    import serial
except ImportError:
    print("❌ 'pyserial' kutubxonasi topilmadi! O'rnatish: pip install pyserial")
    sys.exit(1)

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
        "api": None,
        "frontend": None,
        "label": "🔧 TEST (Faqat UID o'qish)"
    }
}

BAUD_RATE = 9600
REQUEST_TIMEOUT = 30
RECONNECT_DELAY = 3

def parse_args():
    parser = argparse.ArgumentParser(description="KitobBor NFC Bridge")
    parser.add_argument("--mode", choices=["deploy", "local", "test"], default="deploy")
    parser.add_argument("--port", default=None)
    parser.add_argument("--no-browser", action="store_true")
    return parser.parse_args()

def find_arduino_port(explicit_port=None):
    if explicit_port: return explicit_port
    if sys.platform.startswith('win'):
        ports = [f"COM{i}" for i in range(1, 20)]
    else:
        ports = sorted(glob.glob("/dev/ttyACM*") + glob.glob("/dev/ttyUSB*"))
    return ports[0] if ports else None

def send_to_backend(uid: str, api_url: str):
    """Backend'ga so'rov yuborish va NATIJANI TO'G'RI tekshirish"""
    try:
        resp = requests.post(
            api_url,
            json={"nfc_uid": uid, "uid": uid},
            timeout=REQUEST_TIMEOUT,
            headers={"Content-Type": "application/json"}
        )
        
        # HTTP xato bo'lsa
        if resp.status_code not in (200, 201):
            return False, f"HTTP {resp.status_code}: {resp.text}"
        
        data = resp.json() if resp.content else {}
        
        # ⚠️ MUHIM: Backend "status": "error" qaytarishi mumkin!
        if data.get("status") == "error":
            return False, data.get("message", "Noma'lum xato")
        
        # Success holati
        return True, data
        
    except requests.exceptions.Timeout:
        return False, "Backend javob bermadi (timeout)"
    except requests.exceptions.ConnectionError:
        return False, "Backend'ga ulanib bo'lmadi"
    except Exception as e:
        return False, str(e)

def open_browser(url: str):
    print(f"  🌐 Brauzer ochilmoqda: {url}")
    for cmd in ['xdg-open', 'sensible-browser', 'firefox', 'google-chrome']:
        try:
            subprocess.Popen([cmd, url])
            print(f"  ✅ {cmd} orqali ochildi")
            return True
        except Exception:
            continue
    print(f"  ❌ Brauzerni avtomatik ochib bo'lmadi. Qo'lda oching: {url}")
    return False

def run_bridge(mode: str, explicit_port: str = None, no_browser: bool = False):
    config = MODES[mode]
    api_url = config["api"]
    frontend_url = config["frontend"]

    print("=" * 60)
    print(f"🚀 KitobBor NFC Bridge — {config['label']}")
    print("=" * 60)
    if api_url: print(f"🌐 Backend:   {api_url}")
    if frontend_url: print(f"🌐 Frontend:  {frontend_url}")
    print(f"⚙️  Baud rate: {BAUD_RATE}")
    print("=" * 60)
    print()

    while True:
        port = find_arduino_port(explicit_port)
        if not port:
            print(f"⏳ Arduino topilmadi. {RECONNECT_DELAY}s dan keyin qayta urinaman...")
            time.sleep(RECONNECT_DELAY)
            continue

        try:
            print(f"🔌 Ulanmoqda: {port} ({BAUD_RATE} baud)...")
            with serial.Serial(port, BAUD_RATE, timeout=1) as ser:
                time.sleep(2)
                ser.reset_input_buffer()
                print(f"✅ Ulandi: {port}")
                print("📡 NFC kartani o'quvchiga tekkizing...\n")

                while True:
                    raw = ser.readline().decode("utf-8", errors="ignore").strip()
                    if not raw: continue
                    if not raw.startswith("UID:"):
                        print(f"  [Arduino] {raw}")
                        continue

                    uid = raw.split("UID:", 1)[1].strip().upper()
                    print(f"\n💳 Karta o'qildi -> UID: {uid}")

                    if mode == "test":
                        print("  [Test] Backend'ga so'rov yuborilmadi")
                        ser.write(f"OK:TEST MODE\n".encode("utf-8"))
                        continue

                    ok, result = send_to_backend(uid, api_url)

                    if ok:
                        token = result.get("token", "")
                        name = result.get("name", "Foydalanuvchi")
                        message = result.get("message", "Muvaffaqiyatli")
                        print(f"  ✅ {name}")

                        if token and frontend_url and not no_browser:
                            login_url = f"{frontend_url}?token={token}"
                            open_browser(login_url)
                        elif not token:
                            print(f"  ⚠️  Token yo'q — brauzer ochilmadi")

                        ser.write(f"OK:{message}\n".encode("utf-8"))
                    else:
                        print(f"  ❌ {result}")
                        ser.write(f"ERR:{result}\n".encode("utf-8"))
                    print()

        except serial.SerialException as e:
            print(f"\n⚠️  Port xatosi: {e}")
            time.sleep(RECONNECT_DELAY)
        except KeyboardInterrupt:
            print("\n\n🛑 NFC Bridge to'xtatildi (Ctrl+C)")
            break
        except Exception as e:
            print(f"\n⚠️  Noma'lum xato: {e}")
            time.sleep(RECONNECT_DELAY)

if __name__ == "__main__":
    args = parse_args()
    run_bridge(mode=args.mode, explicit_port=args.port, no_browser=args.no_browser)
