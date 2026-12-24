// Capítulo EL6 - Passo 5: contar toques, sem debounce
const int PINO_BOTAO = 25;
int anterior = HIGH;  // com pull-up, solto = HIGH
int toques = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_BOTAO, INPUT_PULLUP);
}

void loop() {
  int atual = digitalRead(PINO_BOTAO);
  if (anterior == HIGH && atual == LOW) {  // acabou de apertar
    toques++;  // o mesmo que toques = toques + 1
    Serial.print("Toque ");
    Serial.println(toques);
  }
  anterior = atual;
}
