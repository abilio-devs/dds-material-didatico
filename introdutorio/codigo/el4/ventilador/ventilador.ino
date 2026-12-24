// Capítulo EL4: ventilador do laboratório por comando no Monitor Serial.
// L liga, D desliga. Monitor Serial em 115200.
// GPIO 23 -> resistor de 1 kohm -> base do transistor NPN -> bobina do relé.

const int PINO_RELE = 23;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_RELE, OUTPUT);
  digitalWrite(PINO_RELE, LOW);  // começa desligado
  Serial.println("Ventilador pronto. Digite L para ligar ou D para desligar.");
}

void loop() {
  if (Serial.available() > 0) {
    char comando = Serial.read();

    if (comando == 'L' || comando == 'l') {
      digitalWrite(PINO_RELE, HIGH);
      Serial.println("Ventilador LIGADO");
    } else if (comando == 'D' || comando == 'd') {
      digitalWrite(PINO_RELE, LOW);
      Serial.println("Ventilador DESLIGADO");
    } else if (comando != '\n' && comando != '\r') {
      Serial.print("Comando desconhecido: ");
      Serial.println(comando);
    }
  }
}
