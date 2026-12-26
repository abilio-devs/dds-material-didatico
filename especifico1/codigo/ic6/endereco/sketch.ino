// Quem é esta placa na rede? Mostra os endereços e pergunta um nome ao DNS.
#include <WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.begin("Wokwi-GUEST", "", 6);
  while (WiFi.status() != WL_CONNECTED) {   // aqui pode esperar: o programa só faz isto
    delay(100);
  }
  Serial.print("MAC      ");
  Serial.println(WiFi.macAddress());
  Serial.print("IP       ");
  Serial.println(WiFi.localIP());
  Serial.print("mascara  ");
  Serial.println(WiFi.subnetMask());
  Serial.print("roteador ");
  Serial.println(WiFi.gatewayIP());
  IPAddress achado;
  if (WiFi.hostByName("example.com", achado)) {
    Serial.print("example.com fica em ");
    Serial.println(achado.toString());
  }
}

void loop() {
  delay(1000);
}
