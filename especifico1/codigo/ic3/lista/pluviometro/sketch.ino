// Exercício 6: o pluviômetro. Cada balançada da caçamba são 0,2 mm de chuva.
// Complete o que falta. O resto confere e não precisa mudar.
float chuvaMm(int balancadas) {
  return 0;
}

float mmPorHora(int balancadas, int minutos) {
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
  conferir("seco", 0, chuvaMm(0));
  conferir("50 balancadas", 10, chuvaMm(50));
  conferir("uma so", 0.2, chuvaMm(1));
  conferir("50 em meia hora", 20, mmPorHora(50, 30));
  conferir("5 em 10 minutos", 6, mmPorHora(5, 10));
  conferir("tempo zero", NAN, mmPorHora(5, 0));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
