// Exercício 6: o aquecedor do terrário. Liga com 26 °C ou menos, desliga com 30 °C ou mais.
// Complete a função. O resto confere e não precisa mudar.
bool aquecedor(float temp, bool estavaLigado) {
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
  conferir("25 graus, desligado", 1, aquecedor(25, false));
  conferir("26 graus, desligado", 1, aquecedor(26, false));
  conferir("28 graus, estava desligado", 0, aquecedor(28, false));
  conferir("28 graus, estava ligado", 1, aquecedor(28, true));
  conferir("30 graus, estava ligado", 0, aquecedor(30, true));
  conferir("31 graus, desligado", 0, aquecedor(31, false));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
