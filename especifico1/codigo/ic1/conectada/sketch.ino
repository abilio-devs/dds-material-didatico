// A estação entra na rede e pergunta a hora. Os cuidados com a rede vêm no IC6.
#include <WiFi.h>
#include "DHTesp.h"

const char* REDE = "Wokwi-GUEST";   // rede aberta do simulador, sem senha
const int CANAL = 6;
const char* SERVIDOR_DE_HORA = "br.pool.ntp.org";
const long FUSO_S = -3 * 3600;      // Brasília: três horas a menos que o UTC

DHTesp dht;

bool conectar() {
  WiFi.begin(REDE, "", CANAL);
  for (int i = 0; i < 40 && WiFi.status() != WL_CONNECTED; i++) {
    delay(250);                     // tenta por até 10 segundos
  }
  return WiFi.status() == WL_CONNECTED;
}

void setup() {
  Serial.begin(115200);
  dht.setup(4, DHTesp::DHT22);
  if (conectar()) {
    Serial.print("Na rede, com o endereco ");
    Serial.println(WiFi.localIP());
    configTime(FUSO_S, 0, SERVIDOR_DE_HORA);
  } else {
    Serial.println("Sem rede. Continuo medindo.");
  }
}

void loop() {
  delay(5000);
  TempAndHumidity medida = dht.getTempAndHumidity();
  if (isnan(medida.temperature)) {
    Serial.println("{\"erro\":\"dht\"}");
    return;
  }
  struct tm agora;
  if (WiFi.status() == WL_CONNECTED && getLocalTime(&agora, 1000)) {
    char hora[30];
    strftime(hora, sizeof(hora), "%Y-%m-%dT%H:%M:%S-03:00", &agora);
    Serial.printf("{\"medido_em\":\"%s\",\"temp_c\":%.1f}\n", hora, medida.temperature);
  } else {
    Serial.printf("{\"medido_em\":null,\"temp_c\":%.1f}\n", medida.temperature);
  }
}
