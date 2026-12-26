// Exercício 6: o irrigador do campo de golfe. Já passou o intervalo desde a última vez?
// Complete o que falta. O resto confere e não precisa mudar.
bool passou(uint32_t agora, uint32_t ultima, uint32_t intervalo) {
  return false;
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
  conferir("ainda nao", 0, passou(1500, 1000, 600));
  conferir("em ponto", 1, passou(1600, 1000, 600));
  conferir("depois", 1, passou(9000, 1000, 600));
  conferir("o relogio virou, e ja passou", 1, passou(400, 4294967000, 600));
  conferir("o relogio virou, e ainda nao", 0, passou(100, 4294967000, 600));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
