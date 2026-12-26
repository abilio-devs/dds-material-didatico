// Exercício 16: a represa. Avisa se o nível subiu 30 cm por hora ou mais. Medidas em cm; tempo em minutos.
// Complete a função. O resto confere e não precisa mudar.
bool subiuRapido(float antes, float agora, int minutos) {
  return false;
}

int certos = 0, total = 0;

void conferir(const char* caso, float esperado, float veio) {
  total++;
  bool ok = fabs(esperado - veio) < 0.01;
  if (ok) certos++;
  Serial.printf("%s  %s: esperava %.1f, veio %.1f\n", ok ? "certo " : "ERRADO", caso, esperado, veio);
}

void setup() {
  Serial.begin(115200);
  conferir("30 cm em 60 min", 1, subiuRapido(200, 230, 60));
  conferir("29 cm em 60 min", 0, subiuRapido(200, 229, 60));
  conferir("10 cm em 10 min", 1, subiuRapido(200, 210, 10));
  conferir("30 cm em 120 min", 0, subiuRapido(200, 230, 120));
  conferir("desceu 50 cm", 0, subiuRapido(250, 200, 60));
  conferir("tempo zero", 0, subiuRapido(200, 230, 0));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
