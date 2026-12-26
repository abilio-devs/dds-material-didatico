// Exercício 17: a kombucha. O sensor de pH deu 1500 no liquido de pH 4 e 1050 no de pH 7.
// Complete o que falta. O resto confere e não precisa mudar.
float ph(int bruto) {
  return 0;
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
  conferir("primeiro ponto", 4, ph(1500));
  conferir("segundo ponto", 7, ph(1050));
  conferir("no meio", 5.5, ph(1275));
  conferir("a bebida pronta", 3, ph(1650));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
