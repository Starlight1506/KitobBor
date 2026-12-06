#!/usr/bin/env bash
set -e

SKETCH_DIR="$HOME/KitobBor/hw_test"
FQBN="arduino:avr:uno"

echo "🔍 1. Arduino porti qidirilmoqda..."
PORT=$(ls /dev/ttyACM* /dev/ttyUSB* 2>/dev/null | head -n 1 || true)
if [ -z "$PORT" ]; then
  echo "❌ XATO: Arduino Uno topilmadi! USB kabelni tekshiring."
  exit 1
fi
echo "✅ Port topildi: $PORT"

echo "📦 2. Kerakli kutubxonalar tekshirilmoqda..."
LIBS=$(arduino-cli lib list)
for lib in "MFRC522" "Adafruit SSD1306" "Adafruit GFX Library"; do
  if ! echo "$LIBS" | grep -qi "$lib"; then
    echo "⬇️  O'rnatilmoqda: $lib..."
    arduino-cli lib install "$lib"
  fi
done

echo "📝 3. NFC + OLED diagnostika kodi yaratilmoqda..."
mkdir -p "$SKETCH_DIR"
cat << 'INO' > "$SKETCH_DIR/hw_test.ino"
#include <Wire.h>
#include <SPI.h>
#include <MFRC522.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

constexpr uint8_t PIN_SS  = 10;
constexpr uint8_t PIN_RST = 9;

constexpr uint8_t SCREEN_WIDTH  = 128;
constexpr uint8_t SCREEN_HEIGHT = 64;

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
MFRC522 rfid(PIN_SS, PIN_RST);

bool oledOk = false;

void showOled(const __FlashStringHelper* title, const char* line2) {
  if (!oledOk) return;
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println(F("== KITOBBOR TEST =="));
  display.setCursor(0, 18);
  display.println(title);
  display.setTextSize(2);
  display.setCursor(0, 36);
  display.println(line2);
  display.display();
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
  SPI.begin();

  Serial.println(F("\n=== KITOBBOR HARDWARE DIAGNOSTIKA ==="));

  // 1. OLED (I2C) tekshiruvi (0x3C yoki 0x3D)
  if (display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    oledOk = true;
    Serial.println(F("[OK] OLED ekran topildi (I2C: 0x3C)"));
  } else if (display.begin(SSD1306_SWITCHCAPVCC, 0x3D)) {
    oledOk = true;
    Serial.println(F("[OK] OLED ekran topildi (I2C: 0x3D)"));
  } else {
    Serial.println(F("[ERR] OLED topilmadi! A4(SDA), A5(SCL), VCC, GND ni tekshiring."));
  }

  // 2. NFC (SPI) tekshiruvi
  rfid.PCD_Init();
  delay(50);
  rfid.PCD_SetAntennaGain(rfid.RxGain_max);
  byte ver = rfid.PCD_ReadRegister(rfid.VersionReg);

  Serial.print(F("MFRC522 Version: 0x"));
  Serial.println(ver, HEX);

  if (ver == 0x91 || ver == 0x92) {
    Serial.println(F("[OK] NFC (MFRC522) 100% sog'lom! Kartani tekkizing..."));
    showOled(F("NFC: OK | OLED: OK"), "KARTANI\nTEKKIZ");
  } else {
    Serial.println(F("[ERR] NFC aloqa yo'q (0x00/0xFF)! 9,10,11,12,13 va 3.3V ni tekshiring."));
    showOled(F("OLED: OK"), "NFC XATO");
  }
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) {
    return;
  }

  char uidStr[24] = {0};
  uint8_t pos = 0;
  for (byte i = 0; i < rfid.uid.size && pos < 20; i++) {
    pos += snprintf(uidStr + pos, sizeof(uidStr) - pos, "%02X", rfid.uid.uidByte[i]);
  }

  Serial.print(F("💳 KARTA TOPILDI -> UID: "));
  Serial.println(uidStr);
  showOled(F("KARTA TOPILDI:"), uidStr);

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
  delay(1200);
}
INO

echo "🔓 4. Portni bo'shatish va Upload qilish..."
sudo fuser -k "$PORT" 2>/dev/null || true
sudo chmod 666 "$PORT" 2>/dev/null || true

arduino-cli compile --fqbn "$FQBN" "$SKETCH_DIR"
arduino-cli upload -p "$PORT" --fqbn "$FQBN" "$SKETCH_DIR"

echo "📡 5. Serial Monitor ochilmoqda (Chiqish uchun Ctrl+C)..."
arduino-cli monitor -p "$PORT" -c baudrate=9600
