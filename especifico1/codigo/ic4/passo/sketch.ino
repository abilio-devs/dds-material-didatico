// O motor de passo. Cada pulso anda 1,8 grau: 200 passos por volta.
// Complete o que falta. O resto confere e não precisa mudar.
const int PINO_STEP = 25, PINO_DIR = 26;
const int PASSOS_POR_VOLTA = 200;

// Quantos passos para girar tantos graus? Arredonde para o mais perto.
long passos(float graus) {
  return 0;
}

void girar(long quantos) {
  digitalWrite(PINO_DIR, quantos >= 0 ? HIGH : LOW);
  for (long i = 0; i < labs(quantos); i++) {
    digitalWrite(PINO_STEP, HIGH);
    delayMicroseconds(500);
    digitalWrite(PINO_STEP, LOW);
    delayMicroseconds(4500);
  }
}

int certos = 0, total = 0;

void conferir(const char* caso, long esperado, long veio) {
  total++;
  bool ok = esperado == veio;
  if (ok) certos++;
  Serial.printf("%s  %s: esperava %ld, veio %ld\n", ok ? "certo " : "ERRADO", caso, esperado, veio);
}

void setup() {
  Serial.begin(115200);
  conferir("uma volta", 200, passos(360));
  conferir("um quarto", 50, passos(90));
  conferir("um passo", 1, passos(1.8));
  conferir("arredonda", 6, passos(10));
  conferir("para tras", -50, passos(-90));
  Serial.printf("%d de %d certos\n", certos, total);
  pinMode(PINO_STEP, OUTPUT);
  pinMode(PINO_DIR, OUTPUT);
}

void loop() {
  girar(passos(90));
  delay(1000);
}
