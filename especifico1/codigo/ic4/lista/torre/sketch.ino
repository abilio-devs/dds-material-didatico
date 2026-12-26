// Exercício 17: o relógio da torre. O ponteiro anda pelo lado mais curto.
// Complete o que falta. O resto confere e não precisa mudar.
// Posições de 0 a 199, um passo cada. Positivo é no sentido do relógio.
int caminho(int de, int para) {
  return para - de;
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
  conferir("perto", 20, caminho(10, 30));
  conferir("para tras", -20, caminho(30, 10));
  conferir("passando pelo zero", 20, caminho(190, 10));
  conferir("voltando pelo zero", -20, caminho(10, 190));
  conferir("ja esta la", 0, caminho(50, 50));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
