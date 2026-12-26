// O toldo da feira: com calor, abre o toldo e depois liga o borrifador de água. Tem 5 defeitos.
#include "DHTesp.h"
#include "ESP32Servo.h"

const int PINO_DHT = 4, PINO_RELE = 23, PINO_TOLDO = 13;
const int RELE_LIGA = HIGH, RELE_DESLIGA = LOW;
const int FECHADO = 0, ABERTO = 100;   // graus

DHTesp dht;
Servo toldo;
int angulo = FECHADO, alvo = FECHADO;
bool borrifando = false;
unsigned long ultimaLeitura = 0, ultimoPasso = 0;

int rampa(int atual, int destino, int passo) {
  if (atual < destino) {
    return atual + passo;
  }
  return atual - passo;
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_RELE, OUTPUT);
  digitalWrite(PINO_RELE, RELE_LIGA);
  dht.setup(PINO_DHT, DHTesp::DHT22);
  toldo.attach(PINO_TOLDO, 500, 2400);
  toldo.write(FECHADO);
}

void loop() {
  if (millis() - ultimaLeitura >= 2000) {
    ultimaLeitura = millis();
    float temp = dht.getTempAndHumidity().temperature;
    bool calor = !(temp < 30);
    alvo = calor ? ABERTO : FECHADO;
    borrifando = calor;
    digitalWrite(PINO_RELE, borrifando ? RELE_LIGA : RELE_DESLIGA);
    Serial.printf("temp %.1f, toldo %d, borrifando %d\n", temp, angulo, borrifando);
  }
  if (millis() - ultimoPasso >= 20) {
    ultimoPasso = millis();
    angulo = rampa(angulo, alvo, 3);
    toldo.write(angulo);
  }
}
