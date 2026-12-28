// A leitura inteira em 8 bytes, para um rádio lento. Complete empacotar.
//   0 versao (1)   1 sala   2 e 3 temperatura x 10, com sinal, byte alto primeiro
//   4 umidade      5 luz    6 estado   7 soma dos sete primeiros, so o ultimo byte
const int TAMANHO = 8;
const int16_t SEM_MEDIDA = -32768;

void empacotar(byte sala, float temp, byte umidade, byte luz, byte estado, byte* p) {
  p[0] = 1;
  p[1] = sala;
  // Complete do 2 ao 7. Com temp = NAN, mande SEM_MEDIDA.
  for (int i = 2; i < TAMANHO; i++) {
    p[i] = 0;
  }
}

void emTexto(const byte* p, char* destino) {
  for (int i = 0; i < TAMANHO; i++) {
    sprintf(destino + i * 2, "%02X", p[i]);
  }
}

int certos = 0, total = 0;

void conferir(const char* caso, const char* esperado, const char* veio) {
  total++;
  bool ok = strcmp(esperado, veio) == 0;
  if (ok) certos++;
  Serial.printf("%s  %s: esperava %s, veio %s\n", ok ? "certo " : "ERRADO", caso, esperado, veio);
}

void testar(const char* caso, const char* esperado, byte sala, float temp, byte umidade, byte luz, byte estado) {
  byte p[TAMANHO];
  char texto[TAMANHO * 2 + 1];
  empacotar(sala, temp, umidade, luz, estado, p);
  emTexto(p, texto);
  conferir(caso, esperado, texto);
}

void setup() {
  Serial.begin(115200);
  testar("leitura comum", "010201243A4C03B1", 2, 29.2, 58, 76, 3);
  testar("frio de verdade", "0105FFCE4632004B", 5, -5.0, 70, 50, 0);
  testar("sala gelada", "01070000280A0842", 7, 0, 40, 10, 8);
  testar("sem medida", "01028000006400E7", 2, NAN, 0, 100, 0);
  testar("soma que passa de 255", "01C8013B5A637F41", 200, 31.5, 90, 99, 127);
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  delay(1000);
}
