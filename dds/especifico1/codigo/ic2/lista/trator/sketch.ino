// Exercício 17: o trator. O contador de voltas da roda tem 16 bits e recomeça depois de 65535.
// Complete o que falta. O resto confere e não precisa mudar.
uint16_t voltasDadas(uint16_t antes, uint16_t agora) {
  return 0;
}

int certos = 0, total = 0;

void conferir(const char* caso, uint32_t esperado, uint32_t veio) {
  total++;
  if (esperado == veio) certos++;
  Serial.printf("%s  %s: esperava %lu, veio %lu\n", esperado == veio ? "certo " : "ERRADO", caso,
                (unsigned long)esperado, (unsigned long)veio);
}

void setup() {
  Serial.begin(115200);
  conferir("simples", 50, voltasDadas(100, 150));
  conferir("parado", 0, voltasDadas(100, 100));
  conferir("virou", 11, voltasDadas(65530, 5));
  conferir("virou em ponto", 1, voltasDadas(65535, 0));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
