// Exercício 17: o silo de milho. Média das leituras, sem contar as que falharam, que chegam como NAN.
// Complete a função. O resto confere e não precisa mudar.
float media(const float leituras[], int quantas) {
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
  float todas[] = {18, 20, 22, 20, 20};
  float comFalha[] = {18, NAN, 22, NAN, 26};
  float negativas[] = {-4, 0, 4, NAN, NAN};
  float nenhuma[] = {NAN, NAN, NAN, NAN, NAN};
  conferir("todas boas", 20, media(todas, 5));
  conferir("duas falharam", 22, media(comFalha, 5));
  conferir("com zero e negativa", 0, media(negativas, 5));
  conferir("so tres leituras", 20, media(todas, 3));
  conferir("nenhuma boa devolve NAN", 1, isnan(media(nenhuma, 5)));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
