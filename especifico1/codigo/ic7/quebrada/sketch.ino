// O moinho de vento do museu. Mede o vento, manda um laudo e obedece ao freio. Tem 5 defeitos.
#include <WiFi.h>
#include <PubSubClient.h>

const char* EQUIPE = "troque-por-um-nome-sorteado";
WiFiClient fio;
PubSubClient correio(fio);
char topicoVento[80], topicoLaudo[80], topicoFreio[80], topicoEvento[80], topicoEstado[80];

void aoReceber(char* topico, byte* dados, unsigned int tamanho) {
  if (strcmp((char*)dados, "soltar") == 0) {
    correio.publish(topicoEvento, "freio solto");
  } else {
    Serial.println("ordem desconhecida");
  }
}

void conectar() {
  if (correio.connect(EQUIPE, nullptr, nullptr, topicoEstado, 1, false, "offline")) {
    correio.publish(topicoEstado, "online", true);
    correio.subscribe(topicoFreio);
  }
}

void mandarLaudo() {
  char laudo[400];
  snprintf(laudo, sizeof(laudo),
           "{\"moinho\":1,\"pas\":4,\"altura_m\":12,\"ano\":1897,\"freio\":\"lona dupla\",\"ultima_revisao\":\"2026-11-03\","
           "\"revisor\":\"oficina do museu\",\"observacao\":\"Eixo limpo e engraxado. Uma tabua da pa norte foi trocada. "
           "O rangido na descida continua e sera visto na proxima parada geral.\",\"aprovado\":true}");
  correio.publish(topicoLaudo, laudo, true);
  Serial.println("laudo enviado");
}

void setup() {
  Serial.begin(115200);
  snprintf(topicoVento, sizeof(topicoVento), "museu/%s/Moinho/vento", EQUIPE);
  snprintf(topicoLaudo, sizeof(topicoLaudo), "museu/%s/moinho/laudo", EQUIPE);
  snprintf(topicoFreio, sizeof(topicoFreio), "museu/%s/moinho/freio", EQUIPE);
  snprintf(topicoEvento, sizeof(topicoEvento), "museu/%s/moinho/evento", EQUIPE);
  snprintf(topicoEstado, sizeof(topicoEstado), "museu/%s/moinho/estado", EQUIPE);
  WiFi.begin("Wokwi-GUEST", "", 6);
  while (WiFi.status() != WL_CONNECTED) {
    delay(100);
  }
  correio.setServer("broker.hivemq.com", 1883);
  correio.setCallback(aoReceber);
  conectar();
  mandarLaudo();
}

void loop() {
  if (!correio.connected()) {
    conectar();
  }
  correio.loop();
  char texto[12];
  snprintf(texto, sizeof(texto), "%d", 12 + (int)(millis() / 1000) % 7);
  correio.publish(topicoVento, texto);
  delay(30000);                              // mede de meio em meio minuto
}
