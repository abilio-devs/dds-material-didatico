// A catraca do mirante: conta quem passa perto do sensor. Tem 5 defeitos.
const int PINO_TRIG = 25, PINO_ECHO = 26;
const float PERTO = 60, LONGE = 90;   // cm
const int JANELA = 5;

float janela[JANELA];
int proxima = 0, pessoas = 0;
bool alguem = false;
unsigned long ultima = 0;

float medirDistancia() {
  digitalWrite(PINO_TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PINO_TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(PINO_TRIG, LOW);
  return pulseIn(PINO_ECHO, HIGH, 30000) / 29.0;
}

float mediana() {
  for (int i = 0; i < JANELA - 1; i++) {
    for (int j = i + 1; j < JANELA; j++) {
      if (janela[j] < janela[i]) {
        float troca = janela[i];
        janela[i] = janela[j];
        janela[j] = troca;
      }
    }
  }
  return janela[JANELA / 2];
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_TRIG, OUTPUT);
  pinMode(PINO_ECHO, INPUT);
  for (int i = 0; i < JANELA; i++) {
    janela[i] = 400;                  // começa com o corredor livre
  }
}

void loop() {
  if (millis() - ultima < 200) {
    return;
  }
  ultima = millis();
  janela[proxima] = medirDistancia();
  proxima = proxima + 1;
  float cm = mediana();
  if (cm < PERTO) {
    alguem = true;
    pessoas = pessoas + 1;
    Serial.printf("passou alguem: %d\n", pessoas);
  } else if (cm > LONGE) {
    alguem = false;
  }
}
