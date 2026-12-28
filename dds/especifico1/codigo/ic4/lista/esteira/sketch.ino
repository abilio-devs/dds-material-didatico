// Exercício 6: a esteira de sushi. Uma volta do motor, 200 passos, anda 16 cm.
// Complete o que falta. O resto confere e não precisa mudar.
long passosPara(float cm) {
  return 0;
}

// Em quantos segundos inteiros o prato chega? Arredonde para cima.
int segundos(float cm, int passosPorSegundo) {
  return 0;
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
  conferir("uma volta", 200, passosPara(16));
  conferir("meio metro", 625, passosPara(50));
  conferir("chega em", 7, segundos(50, 100));
  conferir("conta exata", 2, segundos(16, 100));
  conferir("esteira parada", -1, segundos(50, 0));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
