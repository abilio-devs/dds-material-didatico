// Pisca e conta quantas vezes o botão foi apertado. Conta mesmo?
const int PINO_LED = 19;
const int PINO_BOTAO = 18;   // ligado ao GND: apertado é LOW

int apertos = 0;
unsigned long voltas = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_LED, OUTPUT);
  pinMode(PINO_BOTAO, INPUT_PULLUP);
}

void loop() {
  if (digitalRead(PINO_BOTAO) == LOW) {
    apertos = apertos + 1;
  }
  digitalWrite(PINO_LED, HIGH);
  delay(1000);
  digitalWrite(PINO_LED, LOW);
  delay(1000);
  voltas = voltas + 1;
  Serial.printf("%lu s: %d apertos, %lu voltas\n", millis() / 1000, apertos, voltas);
}
