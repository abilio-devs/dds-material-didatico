// Capítulo EL8, Passo 6: leituras corrigidas pelo offset e alerta de calor.
#include <DHT.h>

const int PINO_DHT = 4;
const int PINO_RELE = 23;  // o ventilador do capítulo EL4

// Correções calculadas pelo calibracao.py (troque pelas da sua comparação)
const float OFFSET_T = -0.83;  // °C
const float OFFSET_U = 2.95;   // %

const float LIMITE_T = 27.0;  // °C: topo da faixa recomendada (ASHRAE)

DHT dht(PINO_DHT, DHT22);

void setup() {
  Serial.begin(115200);
  dht.begin();
  pinMode(PINO_RELE, OUTPUT);
  digitalWrite(PINO_RELE, LOW);  // ventilador começa desligado
  Serial.println("temp_c,umid_pct,ventilador");
}

void loop() {
  delay(2000);

  float bruta_t = dht.readTemperature();
  float bruta_u = dht.readHumidity();
  if (isnan(bruta_t) || isnan(bruta_u)) {
    Serial.println("Falha na leitura do DHT22. Confira o fio de dados.");
    return;
  }

  float temp = bruta_t + OFFSET_T;
  float umid = bruta_u + OFFSET_U;
  if (umid > 100.0) {
    umid = 100.0;  // umidade relativa nunca passa de 100 %
  }

  Serial.print(temp, 1);
  Serial.print(",");
  Serial.print(umid, 1);

  if (temp > LIMITE_T) {
    digitalWrite(PINO_RELE, HIGH);
    Serial.println(",ligado");
  } else {
    digitalWrite(PINO_RELE, LOW);
    Serial.println(",desligado");
  }
}
