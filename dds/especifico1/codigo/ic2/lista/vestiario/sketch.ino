// Exercício 16: o vestiário. Cada bit é um armário. Quantos estão ocupados?
// Complete o que falta. O resto confere e não precisa mudar.
int ocupados(uint16_t armarios) {
  return -1;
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
  conferir("nenhum", 0, ocupados(0));
  conferir("so o primeiro", 1, ocupados(1));
  conferir("so o ultimo", 1, ocupados(0b1000000000000000));
  conferir("alternados", 8, ocupados(0b0101010101010101));
  conferir("todos", 16, ocupados(0xFFFF));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
