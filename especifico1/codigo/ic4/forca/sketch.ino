// A força do motor. O LED azul faz o papel dele: quanto mais brilho, mais força.
// Complete o que falta. O resto confere e não precisa mudar.
const int PINO_MOTOR = 23;

// De 1 a 100%, o motor recebe de 100 a 255. Abaixo de 100, este motor zumbe e não gira.
int forca(int porcento) {
  return porcento * 255 / 100;
}

// Um passo do valor atual em direção ao alvo, sem passar dele.
int rampa(int atual, int alvo, int passo) {
  return alvo;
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
  conferir("parado", 0, forca(0));
  conferir("minimo que gira", 101, forca(1));
  conferir("metade", 177, forca(50));
  conferir("tudo", 255, forca(100));
  conferir("pedido absurdo", 255, forca(180));
  conferir("pedido negativo", 0, forca(-5));
  conferir("subir", 110, rampa(100, 200, 10));
  conferir("descer", 190, rampa(200, 100, 10));
  conferir("chegar sem passar", 200, rampa(195, 200, 10));
  conferir("ja chegou", 200, rampa(200, 200, 10));
  Serial.printf("%d de %d certos\n", certos, total);
  pinMode(PINO_MOTOR, OUTPUT);
}

void loop() {
  static int atual = 0, alvo = 100;
  atual = rampa(atual, alvo, 2);
  analogWrite(PINO_MOTOR, forca(atual));
  if (atual == alvo) {
    alvo = 100 - alvo;               // chegou: agora vai para o outro lado
  }
  delay(30);
}
