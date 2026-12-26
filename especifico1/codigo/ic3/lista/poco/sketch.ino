// Exercício 7: o poço. O sensor fica na tampa e olha para baixo. Quantos centímetros de água há?
// Complete o que falta. O resto confere e não precisa mudar.
float agua(float profundidade, float distancia) {
  return distancia;
}

int certos = 0, total = 0;

void conferir(const char* caso, float esperado, float veio) {
  total++;
  bool ok = isnan(esperado) ? isnan(veio) : fabs(esperado - veio) < 0.01;
  if (ok) certos++;
  Serial.printf("%s  %s: esperava %.2f, veio %.2f\n", ok ? "certo " : "ERRADO", caso, esperado, veio);
}

void setup() {
  Serial.begin(115200);
  conferir("poco de 300, agua a 100", 200, agua(300, 100));
  conferir("vazio", 0, agua(300, 300));
  conferir("sem eco", NAN, agua(300, NAN));
  conferir("eco mais longe que o fundo", NAN, agua(300, 340));
  conferir("eco colado na tampa", NAN, agua(300, 1));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
