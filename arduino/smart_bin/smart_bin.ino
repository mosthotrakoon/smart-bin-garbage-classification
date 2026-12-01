// Smart Bin - servo controller (Arduino Uno R3)
// Receives one-character commands from the Python app over Serial (9600 baud)
//   "1" : open front gate        "2" : close front gate
//   "3" : swing middle flap one way, then return
//   "4" : swing middle flap the other way, then return
//   "5" : swing back flap, then return

#include <Servo.h>

Servo servo_front;
Servo servo_mid;
Servo servo_back;
String key = "";

int pos = 0;

void setup() {
  Serial.begin(9600);
  servo_front.attach(8);
  servo_mid.attach(9);
  servo_back.attach(10);

  servo_front.write(115);
  servo_mid.write(90);
  servo_back.write(90);
}

void loop() {
  if (Serial.available()) {
    key = Serial.readStringUntil('\n');
    Serial.println(key);

    if (key == "1") {
      servo_front.write(35);
    }
    if (key == "2") {
      servo_front.write(115);
    }
    if (key == "3") {
      for (pos = 90; pos <= 150; pos++) {
        servo_mid.write(pos);
        delay(8);
      }
      delay(500);
      for (pos = 150; pos >= 90; pos--) {
        servo_mid.write(pos);
        delay(16);
      }
    }
    if (key == "4") {
      for (pos = 90; pos >= 30; pos--) {
        servo_mid.write(pos);
        delay(16);
      }
      delay(500);
      for (pos = 30; pos <= 90; pos++) {
        servo_mid.write(pos);
        delay(16);
      }
    }
    if (key == "5") {
      for (pos = 90; pos <= 180; pos++) {
        servo_back.write(pos);
        delay(11);
      }
      delay(500);
      for (pos = 180; pos >= 90; pos--) {
        servo_back.write(pos);
        delay(11);
      }
    }
  }
}
