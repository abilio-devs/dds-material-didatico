// O crachá: lê o número e procura na lista de técnicos. Complete as duas funções.
#include <SPI.h>
#include <MFRC522.h>

const int PINO_SS = 5, PINO_RST = 22;
MFRC522 leitor(PINO_SS, PINO_RST);

struct Cadastro { const char* uid; const char* codigo; };
const Cadastro TECNICOS[] = {{"11:22:33:44", "T01"}, {"55:66:77:88", "T02"}, {"04:11:22:33:44:55:66", "T03"}};

// Os bytes viram texto: {0x11, 0x02} vira "11:02". Cada byte ocupa duas casas, em maiúsculas.
void textoDoUid(const byte* uid, int quantos, char* destino) {
  strcpy(destino, "");
}

// O código do técnico, ou "ninguem"
const char* quem(const char* uid) {
  return "ninguem";
}

int certos = 0, total = 0;

void conferir(const char* caso, const char* esperado, const char* veio) {
  total++;
  bool ok = strcmp(esperado, veio) == 0;
  if (ok) certos++;
  Serial.printf("%s  %s: esperava %s, veio %s\n", ok ? "certo " : "ERRADO", caso, esperado, veio);
}

void setup() {
  Serial.begin(115200);
  SPI.begin();
  leitor.PCD_Init();
  char texto[24];
  const byte verde[] = {0x11, 0x22, 0x33, 0x44}, comZero[] = {0x04, 0x0A, 0x00};
  textoDoUid(verde, 4, texto);
  conferir("quatro bytes", "11:22:33:44", texto);
  textoDoUid(comZero, 3, texto);
  conferir("com zeros", "04:0A:00", texto);
  conferir("verde", "T01", quem("11:22:33:44"));
  conferir("etiqueta", "T03", quem("04:11:22:33:44:55:66"));
  conferir("desconhecido", "ninguem", quem("AA:BB:CC:DD"));
  conferir("so o comeco", "ninguem", quem("11:22"));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
  if (leitor.PICC_IsNewCardPresent() && leitor.PICC_ReadCardSerial()) {
    char texto[24];
    textoDoUid(leitor.uid.uidByte, leitor.uid.size, texto);
    Serial.printf("cracha %s: %s\n", texto, quem(texto));
    leitor.PICC_HaltA();
  }
  delay(100);
}
