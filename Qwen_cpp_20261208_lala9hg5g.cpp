#include <SPI.h>
#include <MFRC522.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1 
#define SCREEN_ADDRESS 0x3C // Aksariyat 0.96" displeylar 0x3C manzilidan foydalanadi

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

#define RST_PIN 9
#define SS_PIN 10

MFRC522 mfrc522(SS_PIN, RST_PIN);

void setup() {
  Serial.begin(9600);
  while (!Serial); // Serial port tayyor bo'lishini kutish

  SPI.begin();
  mfrc522.PCD_Init();
  
  // OLED displeyni ishga tushirish
  if (!display.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    for (;;); // Xatolik bo'lsa to'xtab qoladi
  }
  
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  showReadyScreen();
}

void showReadyScreen() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("  KitobBor Tizimi");
  display.drawLine(0, 12, 128, 12, SSD1306_WHITE);
  display.setTextSize(2);
  display.setCursor(0, 22);
  display.println("Kartani");
  display.setCursor(0, 45);
  display.println("tekkizing...");
  display.display();
}

void showSuccessScreen(String message) {
  display.clearDisplay();
  display.setTextSize(2);
  display.setCursor(0, 10);
  display.println("Muvaffaqiyatli");
  display.setCursor(0, 35);
  display.println("Kirildi!");
  display.setTextSize(1);
  display.setCursor(0, 55);
  display.println(message);
  display.display();
}

void showErrorScreen(String message) {
  display.clearDisplay();
  display.setTextSize(2);
  display.setCursor(0, 10);
  display.println("Xatolik yuz");
  display.setCursor(0, 35);
  display.println("berdi!");
  display.setTextSize(1);
  display.setCursor(0, 55);
  display.println(message);
  display.display();
}

void loop() {
  // Yangi karta borligini tekshirish
  if (!mfrc522.PICC_IsNewCardPresent()) {
    return;
  }

  // Kartani o'qish
  if (!mfrc522.PICC_ReadCardSerial()) {
    return;
  }

  // UID ni yig'ish
  String uid = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    if (mfrc522.uid.uidByte[i] < 0x10) {
      uid += "0";
    }
    uid += String(mfrc522.uid.uidByte[i], HEX);
  }
  uid.toUpperCase();

  // Python bridge ga yuborish
  Serial.println("UID:" + uid);

  // Displeyda "Tekshirilmoqda..." xabarini ko'rsatish
  display.clearDisplay();
  display.setTextSize(2);
  display.setCursor(0, 25);
  display.println("Tekshirilmoqda...");
  display.display();

  // Python skriptidan javob kutish (10 soniya timeout)
  unsigned long startTime = millis();
  String response = "";
  
  while (millis() - startTime < 10000) {
    if (Serial.available() > 0) {
      char c = Serial.read();
      if (c == '\n') {
        break;
      }
      response += c;
    }
  }
  response.trim();

  // Javobni tahlil qilish va displeyda ko'rsatish
  if (response.startsWith("OK:")) {
    String msg = response.substring(3);
    showSuccessScreen(msg);
  } else if (response.startsWith("ERR:")) {
    String msg = response.substring(4);
    showErrorScreen(msg);
  } else {
    showErrorScreen("Server javob bermadi");
  }

  delay(3000); // Natijani 3 soniya ko'rsatib turish
  showReadyScreen();
  
  // Kartani o'qishni to'xtatish
  mfrc522.PICC_HaltA();
  mfrc522.PCD_StopCrypto1();
}