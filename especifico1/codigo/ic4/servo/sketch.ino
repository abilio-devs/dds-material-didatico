// O servo. O ângulo vira a duração de um pulso.
// Complete o que falta. O resto confere e não precisa mudar.
#include "ESP32Servo.h"

const int PINO_SERVO = 13;
Servo servo;

// 0 grau pede um pulso de 500 microssegundos, e 180 graus, de 2400. Fora disso, use o limite.
int pulso(int angulo) {
  return 0;
}

// Um passo em direção ao alvo, sem passar dele. É a mesma do projeto forca.
int rampa(int atual, int alvo, int passo) {
  return alvo;
}

int certos = 0, total = 0;

void conferir(const char* caso, long esperado, long veio) {
  total++;
  bool ok = esperado == veio;
  if (ok) certos++;
  Serial.printf("%s  %s: esperava %ld, veio %ld\n", ok ? "certo " : "ERRADO", caso, esperado, veio);
}

void setup() {
  Serial.begin(115200);
  conferir("fechado", 500, pulso(0));
  conferir("meio", 1450, pulso(90));
  conferir("fim", 2400, pulso(180));
  conferir("alem do fim", 2400, pulso(250));
  conferir("antes do comeco", 500, pulso(-30));
  conferir("rampa", 45, rampa(43, 90, 2));
  conferir("rampa no fim", 90, rampa(89, 90, 2));
  Serial.printf("%d de %d certos\n", certos, total);
  servo.attach(PINO_SERVO, 500, 2400);
  servo.write(0);
}

void loop() {
  static int atual = 0, alvo = 90;
  atual = rampa(atual, alvo, 2);
  servo.write(atual);
  if (atual == alvo) {
    alvo = 90 - alvo;
    delay(1000);
  }
  delay(20);
}
