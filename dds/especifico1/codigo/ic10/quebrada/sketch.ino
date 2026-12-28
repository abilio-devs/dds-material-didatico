// Estação de neblina na serra: mede a visibilidade e avisa a central. Tem 5 defeitos.
#include <WiFi.h>
#include <PubSubClient.h>
#include <Preferences.h>

const char* EQUIPE = "equipe-teste";       // troque pelo nome da sua equipe
const char* BROKER = "broker.hivemq.com";
const int PINO_LENTE = 32;                 // LOW enquanto a escova limpa a lente
const int PINO_LUZ = 34;
const unsigned long MEDIR_A_CADA = 5000;
const int LUGARES = 30;

WiFiClient fio;
PubSubClient correio(fio);
Preferences memoria;
char topico[60], nome[40];
struct Medida { unsigned long quando; int metros; bool boa; };
Medida fila[LUGARES];
int naFila = 0;
unsigned long ultimaMedida = 0, ultimaTentativa = 0;
unsigned int gravacoes = 0;
int ultimoValor = 0;

void entrar() {
  while (!correio.connected()) {
    if (WiFi.status() == WL_CONNECTED) {
      correio.connect(nome);
    }
    feedLoopWDT();
    delay(1000);
  }
}

void esperarLente() {
  while (digitalRead(PINO_LENTE) == LOW) {
    feedLoopWDT();
    delay(10);
  }
}

void medir() {
  int bruto = analogRead(PINO_LUZ);
  bool boa = bruto > 10 && bruto < 4085;   // encostado no fim da escala: fio solto ou em curto
  int metros = (4095 - bruto) / 4;
  if (!boa) {
    metros = ultimoValor;
    boa = true;
  }
  ultimoValor = metros;
  if (naFila == LUGARES) {
    memmove(fila, fila + 1, sizeof(Medida) * (LUGARES - 1));
    naFila = naFila - 1;
  }
  fila[naFila] = {millis() / 1000, metros, boa};
  naFila = naFila + 1;
  gravacoes = gravacoes + 1;
  memoria.putUInt("gravacoes", gravacoes);
  Serial.printf("medida %lu s: %d m, %s, %u gravacoes\n", millis() / 1000, metros, boa ? "boa" : "sem medida", gravacoes);
}

void enviar() {
  if (naFila == 0 || !correio.connected()) {
    return;
  }
  char texto[100], valor[8] = "null";
  if (fila[0].boa) {
    snprintf(valor, sizeof(valor), "%d", fila[0].metros);
  }
  snprintf(texto, sizeof(texto), "{\"t_s\":%lu,\"metros\":%s}", millis() / 1000, valor);
  if (correio.publish(topico, texto)) {
    Serial.printf("enviada %s\n", texto);
    memmove(fila, fila + 1, sizeof(Medida) * (LUGARES - 1));
    naFila = naFila - 1;
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_LENTE, INPUT_PULLUP);
  snprintf(topico, sizeof(topico), "serra/%s/neblina", EQUIPE);
  snprintf(nome, sizeof(nome), "neblina-%s", EQUIPE);
  memoria.begin("neblina");
  gravacoes = memoria.getUInt("gravacoes", 0) + 1;
  memoria.putUInt("gravacoes", gravacoes);
  WiFi.begin("Wokwi-GUEST", "", 6);
  correio.setServer(BROKER, 1883);
  correio.setSocketTimeout(2);
  Serial.printf("ligou, motivo %d\n", (int)esp_reset_reason());
  enableLoopWDT();
}

void loop() {
  int tecla = Serial.read();               // r: tira e devolve a rede
  if (tecla == 'r') {
    static bool semRede = false;
    semRede = !semRede;
    if (semRede) {
      WiFi.disconnect();
    } else {
      WiFi.begin("Wokwi-GUEST", "", 6);
    }
    Serial.printf("rede %s\n", semRede ? "desligada" : "ligada");
  }
  esperarLente();
  if (millis() - ultimaMedida >= MEDIR_A_CADA) {
    ultimaMedida = ultimaMedida + MEDIR_A_CADA;
    medir();
  }
  entrar();
  correio.loop();
  enviar();
}
