// Exercício 16: o sismógrafo. A diferença entre a maior e a menor leitura, sem contar as que falharam.
// Complete o que falta. O resto confere e não precisa mudar.
float amplitude(const float v[], int n) {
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
  float calmo[] = {5, 5, 5, 5};
  float tremor[] = {5, -12, 20, 3};
  float falhou[] = {NAN, 4, NAN, 9};
  float nada[] = {NAN, NAN, NAN, NAN};
  conferir("calmo", 0, amplitude(calmo, 4));
  conferir("tremor", 32, amplitude(tremor, 4));
  conferir("com falhas", 5, amplitude(falhou, 4));
  conferir("so falhas", NAN, amplitude(nada, 4));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
