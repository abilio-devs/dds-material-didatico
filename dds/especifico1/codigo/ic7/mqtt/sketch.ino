// Primeira conversa por MQTT: publica um número a cada 5 s e obedece a "piscar".
#include <WiFi.h>
#include <PubSubClient.h>

const char* EQUIPE = "troque-por-um-nome-sorteado";   // python conexao.py sorteia um
const char* BROKER = "broker.hivemq.com";
const int LED = 19;

WiFiClient fio;
PubSubClient correio(fio);
char topicoContador[80], topicoOrdem[80];
unsigned long ultima = 0, contador = 0;

void aoReceber(char* topico, byte* dados, unsigned int tamanho) {
  Serial.printf("chegou em %s: %.*s\n", topico, (int)tamanho, (char*)dados);   // só os bytes que vieram
  digitalWrite(LED, !digitalRead(LED));
}

void setup() {
  Serial.begin(115200);
  pinMode(LED, OUTPUT);
  snprintf(topicoContador, sizeof(topicoContador), "escola/%s/teste/contador", EQUIPE);
  snprintf(topicoOrdem, sizeof(topicoOrdem), "escola/%s/teste/ordem", EQUIPE);
  WiFi.begin("Wokwi-GUEST", "", 6);
  while (WiFi.status() != WL_CONNECTED) {   // só neste teste: a estação não pode esperar assim
    delay(100);
  }
  correio.setServer(BROKER, 1883);
  correio.setCallback(aoReceber);
}

void loop() {
  if (!correio.connected()) {
    bool entrou = correio.connect(EQUIPE);
    Serial.printf("broker: %s, codigo %d\n", entrou ? "entrou" : "falhou", correio.state());
    correio.subscribe(topicoOrdem);
    delay(1000);
  }
  correio.loop();
  if (millis() - ultima >= 5000) {
    ultima = millis();
    contador = contador + 1;
    char texto[12];
    snprintf(texto, sizeof(texto), "%lu", contador);
    Serial.printf("publicando %s: %s\n", texto, correio.publish(topicoContador, texto) ? "foi" : "nao foi");
  }
}
