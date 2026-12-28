// Capítulo EL9, Passo 1: a estação manda cada leitura como uma linha JSON
// pela serial (UART0 -> chip USB-serial -> computador).
#include <DHT.h>

const int PINO_DHT = 4;    // DHT22 (capítulo EL8)
const int PINO_LDR = 34;   // LDR no ADC1, que funciona com Wi-Fi ligado
const unsigned long INTERVALO_MS = 5000;

DHT dht(PINO_DHT, DHT22);
unsigned long numero = 0;  // contador de leituras

// Monta uma linha JSON com a leitura atual.
String leituraJson() {
  float temp = dht.readTemperature();
  float umid = dht.readHumidity();
  int luz = analogRead(PINO_LDR) * 100 / 4095;  // 0 a 100 %
  numero++;

  if (isnan(temp) || isnan(umid)) {
    return "{\"n\":" + String(numero) + ",\"erro\":\"DHT22\"}";
  }
  char json[100];
  snprintf(json, sizeof(json),
           "{\"n\":%lu,\"temp_c\":%.1f,\"umid_pct\":%.1f,\"luz_pct\":%d}",
           numero, temp, umid, luz);
  return String(json);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  Serial.println("Estacao pronta");
}

void loop() {
  Serial.println(leituraJson());
  delay(INTERVALO_MS);
}
