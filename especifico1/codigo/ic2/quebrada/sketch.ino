// O toca-sinos da capela: um LED acende por 1 s a cada 4 s, e o botão pausa e retoma.
// Tem 5 defeitos. O programa compila.
const int PINO_LED = 19;
const int PINO_BOTAO = 18;

bool apertou = false;
bool pausado = false;
uint8_t ultimoToque = 0;
bool tocando = false;

void IRAM_ATTR aoApertar() {
  delay(200);
  apertou = true;
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_LED, OUTPUT);
  pinMode(PINO_BOTAO, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(PINO_BOTAO), aoApertar, FALLING);
}

void loop() {
  if (apertou) {
    pausado = !pausado;
    Serial.println(pausado ? "pausado" : "de volta");
  }
  if (!pausado && !tocando && millis() - ultimoToque >= 4000) {
    ultimoToque = millis();
    tocando = true;
    digitalWrite(PINO_LED, HIGH);
    Serial.printf("%lu s: toca\n", millis() / 1000);
  }
  if (tocando && millis() - ultimoToque >= 1000) {
    tocando = false;
    digitalWrite(PINO_LED, HIGH);
  }
}
