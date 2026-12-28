// Exercício 7: a caixa-d'água. Vazia, o sensor lê 600. Cheia, lê 3000. Devolva a porcentagem, de 0 a 100.
// Complete a função. O resto confere e não precisa mudar.
int nivel(int bruto) {
  return 0;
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
  conferir("vazia", 0, nivel(600));
  conferir("cheia", 100, nivel(3000));
  conferir("metade", 50, nivel(1800));
  conferir("um quarto", 25, nivel(1200));
  conferir("abaixo do vazio", 0, nivel(480));
  conferir("acima do cheio", 100, nivel(3400));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
