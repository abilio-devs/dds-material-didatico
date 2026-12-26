// Exercício 7: a persiana. Quanto mais sol, mais fechada. 90 graus é aberta, 0 é fechada.
// Complete o que falta. O resto confere e não precisa mudar.
int angulo(int luz) {
  // luz de 0 a 100. Até 30, aberta. De 80 em diante, fechada. No meio, proporcional.
  return luz;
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
  conferir("noite", 90, angulo(0));
  conferir("limite de baixo", 90, angulo(30));
  conferir("no meio", 45, angulo(55));
  conferir("sol forte", 0, angulo(80));
  conferir("sol no sensor", 0, angulo(100));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
