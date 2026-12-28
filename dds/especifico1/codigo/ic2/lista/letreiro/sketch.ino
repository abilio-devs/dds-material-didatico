// Exercício 7: o letreiro da sapataria. Uma cor em 24 bits: vermelho, verde e azul, 8 bits cada.
// Complete o que falta. O resto confere e não precisa mudar.
uint32_t juntar(uint8_t vermelho, uint8_t verde, uint8_t azul) {
  return 0;
}

uint8_t soVerde(uint32_t cor) {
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
  conferir("so azul", 0x0000FF, juntar(0, 0, 255));
  conferir("so vermelho", 0xFF0000, juntar(255, 0, 0));
  conferir("laranja", 0xE7490E, juntar(0xE7, 0x49, 0x0E));
  conferir("o verde do laranja", 0x49, soVerde(0xE7490E));
  conferir("o verde do branco", 255, soVerde(0xFFFFFF));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
