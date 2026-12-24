// Capítulo EL5 - Passo 6: o alarme do laboratório
// O buzzer toca quando o alarme está armado E
// (a porta está aberta OU o sensor de presença detecta alguém).

const int PINO_PORTA = 25;
const int PINO_PRESENCA = 26;
const int PINO_ARMADO = 27;
const int PINO_BUZZER = 18;
const int PINO_LED = 19;  // LED vermelho: mostra o alarme tocando

void setup() {
  Serial.begin(115200);
  pinMode(PINO_PORTA, INPUT_PULLUP);
  pinMode(PINO_PRESENCA, INPUT_PULLUP);
  pinMode(PINO_ARMADO, INPUT_PULLUP);
  pinMode(PINO_BUZZER, OUTPUT);
  pinMode(PINO_LED, OUTPUT);
}

void loop() {
  // Com pull-up, apertado = LOW. A comparação "== LOW" faz o papel da porta NOT.
  bool portaAberta = digitalRead(PINO_PORTA) == LOW;
  bool presenca = digitalRead(PINO_PRESENCA) == LOW;
  bool armado = digitalRead(PINO_ARMADO) == LOW;

  bool tocar = armado && (portaAberta || presenca);

  if (tocar) {
    tone(PINO_BUZZER, 2000);  // 2000 Hz
    digitalWrite(PINO_LED, HIGH);
  } else {
    noTone(PINO_BUZZER);
    digitalWrite(PINO_LED, LOW);
  }

  Serial.print(armado);
  Serial.print(" ");
  Serial.print(portaAberta);
  Serial.print(" ");
  Serial.print(presenca);
  Serial.print(" -> ");
  Serial.println(tocar);
  delay(200);
}
