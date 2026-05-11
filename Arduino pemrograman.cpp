
#include <Servo.h>  // Library untuk servo

// Pin untuk Motor DC
#define ENA 9  // Pin PWM untuk mengontrol kecepatan motor 
#define IN1 8  // Pin untuk mengontrol arah motor
#define IN2 7  // Pin untuk mengontrol arah motor

String buff, buff_motor;
const char delimiter[] = ":";  // Pemisah
int motor;

void setup() {
  Serial.begin(115200);

  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);

  stopMotor(0);  // Pastikan motor berhenti saat awal
}

void loop() {
  if (Serial.available() > 0) {
    buff = Serial.readString(); // Baca data dari serial

    if (buff[0] == 'M'){
        buff_motor = buff.substring(1); // Ambil bagian setelah 'M'
        motor = buff_motor.toInt(); // Konversi ke integer
    
        if (motor > 0) {
            forward(motor); // Gerakkan motor maju
        } else if (motor < 0) {
            reverse(-motor); // Gerakkan motor mundur
        } else {
            stopMotor(0); // Hentikan motor
        }
    }
  }
}

void forward(int num) {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, num);
}

void reverse(int num) {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  analogWrite(ENA, num);
}

void stopMotor(int num) {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, 0);
}