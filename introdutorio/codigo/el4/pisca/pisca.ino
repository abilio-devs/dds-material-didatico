// Capítulo EL4, Passo 1: o primeiro código da placa.
// LED no GPIO 23 (com resistor de 220 ohms até o GND), piscando a cada 1 s.
// O ESP32 DevKitC não tem LED programável na placa: por isso o LED externo.

const int PINO_LED = 23;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_LED, OUTPUT);
  Serial.println("Placa ligada!");
}

void loop() {
  digitalWrite(PINO_LED, HIGH);
  Serial.println("LED aceso");
  delay(1000);
  digitalWrite(PINO_LED, LOW);
  Serial.println("LED apagado");
  delay(1000);
}
