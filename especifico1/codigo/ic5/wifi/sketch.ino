// Wi-Fi: conecta sem travar e mede a força do sinal. Complete as duas funções.
#include <WiFi.h>

const char* REDE = "Wokwi-GUEST";   // a rede do simulador: sem senha, canal 6
const int CANAL = 6;

// De 0 a 4 barras: -55 dBm ou mais são 4; -67, 3; -75, 2; -85, 1; menos que isso, 0
int barras(int rssi) {
  return 4;
}

// Quantas vezes mais fraco? Cada 10 dB dividem a potência por 10.
long vezesMaisFraco(int db) {
  return db;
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
  conferir("ao lado do roteador", 4, barras(-40));
  conferir("no limite", 4, barras(-55));
  conferir("na outra sala", 3, barras(-60));
  conferir("no patio", 1, barras(-80));
  conferir("no portao", 0, barras(-90));
  conferir("10 dB", 10, vezesMaisFraco(10));
  conferir("30 dB", 1000, vezesMaisFraco(30));
  Serial.printf("%d de %d certos\n", certos, total);
  WiFi.begin(REDE, "", CANAL);       // pede e segue em frente: não espera aqui
}

void loop() {
  static unsigned long ultima = 0, voltas = 0;
  voltas = voltas + 1;
  if (millis() - ultima >= 1000) {
    ultima = ultima + 1000;
    if (WiFi.status() == WL_CONNECTED) {
      Serial.printf("ligada, %d dBm, %d barras, %lu voltas\n", (int)WiFi.RSSI(), barras(WiFi.RSSI()), voltas);
    } else {
      Serial.printf("procurando a rede, %lu voltas\n", voltas);
    }
    voltas = 0;
  }
}
