// Capítulo EL10: Estação 1.0 do laboratório (ESP32 DevKitC no Cirkit Designer).
// Lê temperatura, umidade e luz, controla o ventilador com histerese,
// acende o LED de alerta e manda uma linha JSON por leitura no Monitor Serial.
#include <DHT.h>  // biblioteca "DHT sensor library", da Adafruit

const int PINO_DHT = 4;     // DATA do DHT22
const int PINO_LDR = 34;    // divisor LDR + 10 kΩ (ADC1, só entrada)
const int PINO_ALERTA = 19; // LED vermelho com 220 Ω
const int PINO_RELE = 23;   // resistor de 1 kΩ até a base do NPN (capítulo EL4)

const float LIGA_EM = 28.0;     // °C: acima disso, liga o ventilador
const float DESLIGA_EM = 26.0;  // °C: abaixo disso, desliga (histerese)
const float UMID_MAX = 70.0;    // %: acima disso, acende o alerta
const unsigned long INTERVALO_MS = 5000;  // uma leitura a cada 5 s

DHT dht(PINO_DHT, DHT22);
bool ventiladorLigado = false;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_ALERTA, OUTPUT);
  pinMode(PINO_RELE, OUTPUT);
  digitalWrite(PINO_RELE, LOW);  // carga começa desligada
  digitalWrite(PINO_ALERTA, LOW);
  dht.begin();
  Serial.println("{\"estacao\":\"1.0.0\",\"status\":\"pronta\"}");
}

void loop() {
  float temp = dht.readTemperature();
  float umid = dht.readHumidity();
  int bruto = analogRead(PINO_LDR);   // 0 a 4095
  int luz = bruto * 100 / 4095;       // % da escala, não é lux

  if (isnan(temp) || isnan(umid)) {
    Serial.println("{\"erro\":\"dht\"}");
    delay(INTERVALO_MS);
    return;  // pula esta leitura; o loop recomeça
  }

  if (temp >= LIGA_EM) {
    ventiladorLigado = true;
  } else if (temp <= DESLIGA_EM) {
    ventiladorLigado = false;
  }  // entre 26 e 28 °C, fica como estava
  digitalWrite(PINO_RELE, ventiladorLigado ? HIGH : LOW);

  bool alerta = temp >= LIGA_EM || umid > UMID_MAX;
  digitalWrite(PINO_ALERTA, alerta ? HIGH : LOW);

  Serial.print("{\"t_s\":");
  Serial.print(millis() / 1000);
  Serial.print(",\"temp_c\":");
  Serial.print(temp, 1);
  Serial.print(",\"umid_pct\":");
  Serial.print(umid, 1);
  Serial.print(",\"luz_pct\":");
  Serial.print(luz);
  Serial.print(",\"ventilador\":");
  Serial.print(ventiladorLigado ? 1 : 0);
  Serial.print(",\"alerta\":");
  Serial.print(alerta ? 1 : 0);
  Serial.println("}");

  delay(INTERVALO_MS);
}
