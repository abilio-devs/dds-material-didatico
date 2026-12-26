// Estação do laboratório, versão 1.0. Mede temperatura, umidade e luz,
// liga o ventilador, acende o alerta e escreve uma linha JSON por leitura.
#include "DHTesp.h"

const int PINO_DHT = 4;          // dados do DHT22
const int PINO_LUZ = 34;         // saída AO do sensor de luz; só entrada
const int PINO_ALERTA = 19;      // LED vermelho
const int PINO_VENTILADOR = 23;  // LED azul, no lugar do ventilador

const float LIGA_EM = 28.0;      // °C
const float DESLIGA_EM = 26.0;   // °C
const float UMIDADE_MAXIMA = 70.0;             // %
const unsigned long INTERVALO_MS = 5000;

DHTesp dht;
bool ventiladorLigado = false;   // guarda o estado entre uma leitura e outra

void setup() {
  Serial.begin(115200);
  pinMode(PINO_ALERTA, OUTPUT);
  pinMode(PINO_VENTILADOR, OUTPUT);
  dht.setup(PINO_DHT, DHTesp::DHT22);
  Serial.println("{\"status\":\"pronta\",\"versao\":\"1.0\"}");
}

void loop() {
  delay(INTERVALO_MS);

  TempAndHumidity medida = dht.getTempAndHumidity();
  int luz = analogRead(PINO_LUZ) * 100 / 4095;   // de 0 a 100% da escala

  if (isnan(medida.temperature) || isnan(medida.humidity)) {
    Serial.println("{\"erro\":\"dht\"}");
    return;                      // pula esta leitura e tenta de novo
  }

  if (medida.temperature >= LIGA_EM) {
    ventiladorLigado = true;
  } else if (medida.temperature <= DESLIGA_EM) {
    ventiladorLigado = false;
  }                              // entre 26 e 28, fica como estava
  bool alerta = medida.temperature >= LIGA_EM || medida.humidity > UMIDADE_MAXIMA;

  digitalWrite(PINO_VENTILADOR, ventiladorLigado ? HIGH : LOW);
  digitalWrite(PINO_ALERTA, alerta ? HIGH : LOW);

  Serial.printf("{\"t_s\":%lu,\"temp_c\":%.1f,\"umid_pct\":%.1f,\"luz_pct\":%d,\"ventilador\":%d,\"alerta\":%d}\n",
                millis() / 1000, medida.temperature, medida.humidity, luz,
                ventiladorLigado ? 1 : 0, alerta ? 1 : 0);
}
