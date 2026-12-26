// Quanto cabe em cada tipo, e o que acontece quando não cabe.
void setup() {
  Serial.begin(115200);
  Serial.printf("bool %d, uint8_t %d, int16_t %d, int %d, float %d (bytes)\n",
                (int)sizeof(bool), (int)sizeof(uint8_t), (int)sizeof(int16_t), (int)sizeof(int), (int)sizeof(float));

  uint8_t contador = 254;
  for (int i = 0; i < 3; i++) {
    contador = contador + 1;
    Serial.printf("contador: %d\n", contador);
  }

  int16_t segundos = 32767;
  segundos = segundos + 1;
  Serial.printf("segundos: %d\n", segundos);

  float soma = 0;
  for (int i = 0; i < 10; i++) {
    soma = soma + 0.1f;
  }
  Serial.printf("soma: %.8f, igual a 1? %s\n", soma, soma == 1.0f ? "sim" : "nao");
}

void loop() {
  delay(1000);
}
