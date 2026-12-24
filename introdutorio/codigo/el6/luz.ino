// Capítulo EL6 - Passo 4: ler o LDR no GPIO 34 (ADC1)
const int PINO_LDR = 34;

void setup() {
  Serial.begin(115200);
  // GPIO 34 é só de entrada: analogRead não precisa de pinMode
}

void loop() {
  int luz = analogRead(PINO_LDR);  // de 0 (escuro) a 4095 (muita luz)
  Serial.print("Luz: ");
  Serial.println(luz);
  delay(1000);
}
