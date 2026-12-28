// Capítulo EL7, Passos 2 e 3: o degrau do ADC e o erro da divisão inteira.
// Ligações: potenciômetro com as pontas em 3V3 e GND, o pino do meio no GPIO 32.

const int PINO_POT = 32;  // ADC1

void setup() {
  Serial.begin(115200);
}

void loop() {
  int bruto = analogRead(PINO_POT);       // 0 a 4095
  float errado = bruto / 4095 * 3.3;      // int / int: dá 0 (só o 4095 dá 3.3)
  float certo = bruto * 3.3 / 4095;       // 3.3 é float: a conta toda vira float
  Serial.print(bruto);
  Serial.print("  errado: ");
  Serial.print(errado, 3);
  Serial.print(" V  certo: ");
  Serial.print(certo, 3);
  Serial.println(" V");
  delay(500);
}
