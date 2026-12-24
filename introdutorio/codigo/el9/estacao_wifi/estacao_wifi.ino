// Capítulo EL9, Passo 6: a mesma leitura vai pela serial E por Wi-Fi (HTTP POST).
// No Cirkit Designer, a rede simulada se chama CirkitWifi e não tem senha.
#include <WiFi.h>
#include <HTTPClient.h>
#include <DHT.h>

const char* REDE = "CirkitWifi";
const char* SENHA = "";
const char* URL = "http://httpbin.org/post";  // serviço público de teste

const int PINO_DHT = 4;
const int PINO_LDR = 34;   // ADC1: o ADC2 não funciona com o Wi-Fi ligado
const unsigned long INTERVALO_MS = 10000;  // sem pressa: o serviço é de todos

DHT dht(PINO_DHT, DHT22);
unsigned long numero = 0;

String leituraJson() {
  float temp = dht.readTemperature();
  float umid = dht.readHumidity();
  int luz = analogRead(PINO_LDR) * 100 / 4095;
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

  WiFi.begin(REDE, SENHA);
  Serial.print("Conectando");
  while (WiFi.status() != WL_CONNECTED) {
    delay(250);
    Serial.print(".");
  }
  Serial.println();
  Serial.print("Conectado. IP da placa: ");
  Serial.println(WiFi.localIP());
  Serial.print("Sinal (RSSI): ");
  Serial.print(WiFi.RSSI());
  Serial.println(" dBm");
}

void loop() {
  String json = leituraJson();
  Serial.println(json);  // a serial continua valendo

  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;
    http.begin(URL);
    http.addHeader("Content-Type", "application/json");
    int codigo = http.POST(json);
    Serial.print("HTTP ");
    Serial.println(codigo);
    if (codigo > 0) {
      Serial.println(http.getString());
    }
    http.end();
  } else {
    Serial.println("Sem Wi-Fi: a leitura ficou so na serial");
  }
  delay(INTERVALO_MS);
}
