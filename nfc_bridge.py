import os
import time
import glob
import serial
import requests
import webbrowser  # <<< 1. YANGI QO'SHILADI: Brauzerni ochish uchun
import sys

# === SOZLAMALAR ===
API_URL = os.getenv("KITOBBOR_API_URL", "https://kitobbor.onrender.com/api/nfc/confirm")
FRONTEND_URL = os.getenv("KITOBBOR_FRONTEND_URL", "https://kitobbor.vercel.app") # <<< 2. YANGI QO'SHILADI
BAUD_RATE = 9600
REQUEST_TIMEOUT = 30

def find_arduino_port():
    """Arduino ulangan portni avtomatik topish (Windows va Linux uchun)"""
    if sys.platform.startswith('win'):
        ports = [f"COM{i}" for i in range(1, 20)]
    else:
        ports = sorted(glob.glob("/dev/ttyACM*") + glob.glob("/dev/ttyUSB*"))
    return ports[0] if ports else None

def run_bridge():
    print("🚀 KitobBor NFC Bridge ishga tushdi...")
    print(f"🌐 Backend URL: {API_URL}")
    print(f"🌐 Frontend URL: {FRONTEND_URL}")
    
    while True:
        port = find_arduino_port()
        if not port:
            print("⏳ Arduino topilmadi. 3 soniyadan keyin qayta tekshiriladi...")
            time.sleep(3)
            continue
        
        try:
            print(f"🔌 Ulanmoqda: {port} ({BAUD_RATE} baud)...")
            with serial.Serial(port, BAUD_RATE, timeout=1) as ser:
                time.sleep(2) # Arduino auto-reset kutish
                ser.reset_input_buffer()
                print(f"✅ Ulandi: {port}. NFC kartani tekkizing!\n")
                
                while True:
                    raw = ser.readline().decode("utf-8", errors="ignore").strip()
                    if not raw:
                        continue
                    
                    if not raw.startswith("UID:"):
                        print(f"[ARDUINO] {raw}")
                        continue
                    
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
                        
        except serial.SerialException as e:
            print(f"⚠️ Serial port xatosi: {e}. 3 soniyadan keyin qayta ulanadi...")
            time.sleep(3)
        except KeyboardInterrupt:
            print("\n🛑 NFC Bridge to'xtatildi.")
            break

if __name__ == "__main__":
    run_bridge()
