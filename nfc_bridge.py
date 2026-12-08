API_URL = os.getenv("KITOBBOR_API_URL", "https://kitobbor.vercel.app/api/nfc/confirm")
import os
import time
import glob
import serial
import requests

# === SOZLAMALAR ===
API_URL = os.getenv("KITOBBOR_API_URL", "https://kitobbor.onrender.com/api/nfc/confirm")
BAUD_RATE = 9600
REQUEST_TIMEOUT = 30  # Render cold-start uchun yetarli vaqt


def find_arduino_port():
    """Kali Linux'da Arduino ulangan USB portni avtomatik topish."""
    ports = sorted(glob.glob("/dev/ttyACM*") + glob.glob("/dev/ttyUSB*"))
    return ports[0] if ports else None


def send_to_backend(uid: str) -> tuple[bool, str]:
    """UID ni FastAPI backend'ga yuborish."""
    try:
        resp = requests.post(
            API_URL,
            json={"nfc_uid": uid, "uid": uid},
            timeout=REQUEST_TIMEOUT,
        )
        if resp.status_code in (200, 201):
            data = resp.json() if resp.content else {}
            msg = data.get("message") or data.get("student") or "Tasdiqlandi"
            return True, str(msg)
        else:
            return False, f"HTTP {resp.status_code}"
    except requests.exceptions.Timeout:
        return False, "Server timeout"
    except requests.exceptions.RequestException as e:
        return False, f"Tarmoq xatosi: {e}"


def run_bridge():
    print("🚀 KitobBor NFC Bridge ishga tushdi...")
    print(f"🌐 Backend URL: {API_URL}")

    while True:
        port = find_arduino_port()
        if not port:
            print("⏳ Arduino topilmadi (/dev/ttyACM* yoki /dev/ttyUSB*). 3 soniyadan keyin qayta tekshiriladi...")
            time.sleep(3)
            continue

        try:
            print(f"🔌 Ulanmoqda: {port} ({BAUD_RATE} baud)...")
            with serial.Serial(port, BAUD_RATE, timeout=1) as ser:
                time.sleep(2)  # Arduino Uno auto-reset tugashini kutish
                ser.reset_input_buffer()
                print(f"✅ Ulandi: {port}. NFC kartani tekkizing!\n")

                while True:
                    raw = ser.readline().decode("utf-8", errors="ignore").strip()
                    if not raw:
                        continue

                    # Arduino'dan kelgan diagnostika xabarlarini ko'rsatish
                    if not raw.startswith("UID:"):
                        print(f"[ARDUINO] {raw}")
                        continue

                    uid = raw.split("UID:", 1)[1].strip().upper()
                    print(f"💳 Karta o'qildi -> UID: {uid}")

                    ok, info = send_to_backend(uid)
                    if ok:
                        print(f"🟢 BAZA TASDIQLADI: {info}")
                        ser.write(f"OK:{info}\n".encode("utf-8"))
                    else:
                        print(f"🔴 RAD ETILDI / XATO: {info}")
                        ser.write(f"ERR:{info}\n".encode("utf-8"))

        except serial.SerialException as e:
            print(f"⚠️ Serial port xatosi: {e}. 3 soniyadan keyin qayta ulanadi...")
            time.sleep(3)
        except KeyboardInterrupt:
            print("\n🛑 NFC Bridge to'xtatildi.")
            break


if __name__ == "__main__":
    run_bridge()
