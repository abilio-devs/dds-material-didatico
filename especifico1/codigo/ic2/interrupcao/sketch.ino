// O botão interrompe o programa. Mesmo com um delay longo, nenhum aperto se perde.
const int PINO_BOTAO = 18;

volatile int apertos = 0;
volatile unsigned long ultimoSinal = 0;

void IRAM_ATTR aoApertar() {
  unsigned long agora = millis();
  if (agora - ultimoSinal > 200) {   // sinais colados são o mesmo aperto
    apertos = apertos + 1;
  }
  ultimoSinal = agora;
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_BOTAO, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(PINO_BOTAO), aoApertar, FALLING);
}

void loop() {
  delay(5000);
  Serial.printf("%lu s: %d apertos\n", millis() / 1000, apertos);
}
