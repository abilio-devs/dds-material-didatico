// Capítulo EL5 - Passo 5: ler as três entradas do alarme
// ESP32 DevKitC no Cirkit Designer. Botões ligados entre o pino e o GND.

const int PINO_PORTA = 25;     // botão "porta"
const int PINO_PRESENCA = 26;  // botão "presença"
const int PINO_ARMADO = 27;    // chave deslizante "armado"

void setup() {
  Serial.begin(115200);
  // INPUT_PULLUP liga o resistor de pull-up que fica dentro do ESP32:
  // botão solto = HIGH (1); botão apertado = LOW (0)
  pinMode(PINO_PORTA, INPUT_PULLUP);
  pinMode(PINO_PRESENCA, INPUT_PULLUP);
  pinMode(PINO_ARMADO, INPUT_PULLUP);
}

void loop() {
  int porta = digitalRead(PINO_PORTA);
  int presenca = digitalRead(PINO_PRESENCA);
  int armado = digitalRead(PINO_ARMADO);

  Serial.print("porta: ");
  Serial.print(porta);
  Serial.print("  presenca: ");
  Serial.print(presenca);
  Serial.print("  armado: ");
  Serial.println(armado);
  delay(500);
}
