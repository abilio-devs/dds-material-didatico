// Dois filtros para a mesma janela de 5 leituras. Falta a mediana.
// Complete o que falta. O resto confere e não precisa mudar.
const int JANELA = 5;

float media(const float leituras[]) {
  float soma = 0;
  for (int i = 0; i < JANELA; i++) {
    soma = soma + leituras[i];
  }
  return soma / JANELA;
}

float mediana(const float leituras[]) {
  float ordem[JANELA];
  for (int i = 0; i < JANELA; i++) {
    ordem[i] = leituras[i];   // copia, para não bagunçar a janela original
  }
  // Ordene a copia, do menor para o maior, e devolva o do meio
  return ordem[0];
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
  float calma[] = {80, 81, 80, 79, 80};
  float comPico[] = {80, 81, 400, 79, 80};
  float doisPicos[] = {400, 80, 2, 79, 81};
  float mudou[] = {80, 80, 150, 150, 150};
  conferir("media, calma", 80, media(calma));
  conferir("media, com um pico", 144, media(comPico));
  conferir("mediana, calma", 80, mediana(calma));
  conferir("mediana, com um pico", 80, mediana(comPico));
  conferir("mediana, dois picos opostos", 80, mediana(doisPicos));
  conferir("mediana, a porta abriu mesmo", 150, mediana(mudou));
  conferir("a janela original nao mudou", 400, doisPicos[0]);
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
