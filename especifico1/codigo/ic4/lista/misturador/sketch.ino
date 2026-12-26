// Exercício 16: o misturador de tintas. Depois de parar, o motor descansa 30 segundos.
// Complete o que falta. O resto confere e não precisa mudar.
// agora e parouEm em segundos. Devolve quanto falta esperar; 0 se já pode ligar.
unsigned long falta(unsigned long agora, unsigned long parouEm) {
  return 30;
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
  conferir("acabou de parar", 30, falta(100, 100));
  conferir("no meio do descanso", 18, falta(112, 100));
  conferir("em cima da hora", 0, falta(130, 100));
  conferir("parado ha muito", 0, falta(900, 100));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
