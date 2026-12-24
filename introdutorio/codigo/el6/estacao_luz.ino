// Capítulo EL6 - Passo 6: LDR e botão lidos no mesmo loop
const int PINO_LDR = 34;    // ADC1, só entrada
const int PINO_BOTAO = 25;  // botão "Chamado" até o GND
const unsigned long INTERVALO_LUZ = 1000;  // ms entre leituras de luz
const unsigned long DEBOUNCE = 50;         // ms para o contato assentar

int estadoBotao = HIGH;   // último estado aceito (solto)
int ultimaLeitura = HIGH; // última leitura crua do pino
unsigned long momentoMudanca = 0;
unsigned long ultimaLuz = 0;
int toques = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_BOTAO, INPUT_PULLUP);
  Serial.println("Estacao: luz e botao");
}

void loop() {
  unsigned long agora = millis();

  // 1) Botão, com debounce
  int leitura = digitalRead(PINO_BOTAO);
  if (leitura != ultimaLeitura) {
    momentoMudanca = agora;  // mexeu: recomeça a contar o tempo
    ultimaLeitura = leitura;
  }
  if (agora - momentoMudanca > DEBOUNCE && leitura != estadoBotao) {
    estadoBotao = leitura;   // ficou parado mais de 50 ms: vale
    if (estadoBotao == LOW) {
      toques++;
      Serial.print("Chamado na bancada: toque ");
      Serial.println(toques);
    }
  }

  // 2) Luz, uma vez por segundo
  if (agora - ultimaLuz >= INTERVALO_LUZ) {
    ultimaLuz = agora;
    int luz = analogRead(PINO_LDR);
    Serial.print("Luz: ");
    Serial.println(luz);
  }
}
