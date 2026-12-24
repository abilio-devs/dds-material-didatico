// Capítulo EL8, Passos 3 e 4: a estação lê temperatura e umidade (DHT22).
// Biblioteca: "DHT sensor library", da Adafruit (o Cirkit já traz).
#include <DHT.h>

const int PINO_DHT = 4;  // fio de dados (DATA) do DHT22
DHT dht(PINO_DHT, DHT22);

void setup() {
  Serial.begin(115200);
  dht.begin();
  Serial.println("temp_c,umid_pct");  // cabeçalho, como num CSV
}

void loop() {
  delay(2000);  // o DHT22 só tem leitura nova a cada 2 segundos

  float temp = dht.readTemperature();  // em °C
  float umid = dht.readHumidity();     // em % de umidade relativa

  if (isnan(temp) || isnan(umid)) {
    Serial.println("Falha na leitura do DHT22. Confira o fio de dados.");
    return;  // volta para o começo do loop()
  }

  Serial.print(temp, 1);  // 1 casa decimal, a resolução do sensor
  Serial.print(",");
  Serial.println(umid, 1);
}
