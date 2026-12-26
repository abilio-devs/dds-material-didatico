// Um byte com oito chaves. A posição 0 é a da direita.
// Complete o que falta. O resto confere e não precisa mudar.
uint8_t ligar(uint8_t byte, int posicao) {
  return byte;
}

uint8_t desligar(uint8_t byte, int posicao) {
  return byte;
}

uint8_t inverter(uint8_t byte, int posicao) {
  return byte;
}

bool ligado(uint8_t byte, int posicao) {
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
  conferir("ligar a 0", 0b00000001, ligar(0b00000000, 0));
  conferir("ligar a 3", 0b00001001, ligar(0b00000001, 3));
  conferir("ligar a que ja estava", 0b00001001, ligar(0b00001001, 3));
  conferir("desligar a 3", 0b00000001, desligar(0b00001001, 3));
  conferir("desligar a que ja estava", 0b00000001, desligar(0b00000001, 3));
  conferir("inverter a 7", 0b10000001, inverter(0b00000001, 7));
  conferir("inverter duas vezes", 0b00000001, inverter(inverter(0b00000001, 7), 7));
  conferir("a 7 esta ligada", 1, ligado(0b10000001, 7));
  conferir("a 6 nao esta", 0, ligado(0b10000001, 6));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
