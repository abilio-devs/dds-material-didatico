// O mesmo LED por dois caminhos: a função do Arduino e o registrador do chip.
#include "soc/gpio_reg.h"

const int PINO = 19;
const uint32_t BIT_DO_PINO = 1UL << PINO;

void setup() {
  Serial.begin(115200);
  pinMode(PINO, OUTPUT);

  unsigned long inicio = micros();
  for (int i = 0; i < 1000; i++) {
    digitalWrite(PINO, HIGH);
    digitalWrite(PINO, LOW);
  }
  unsigned long comFuncao = micros() - inicio;

  inicio = micros();
  for (int i = 0; i < 1000; i++) {
    REG_WRITE(GPIO_OUT_W1TS_REG, BIT_DO_PINO);   // escreve 1 para ligar
    REG_WRITE(GPIO_OUT_W1TC_REG, BIT_DO_PINO);   // escreve 1 para desligar
  }
  unsigned long comRegistrador = micros() - inicio;

  Serial.printf("com digitalWrite: %lu us, com o registrador: %lu us\n", comFuncao, comRegistrador);
}

void loop() {
  REG_WRITE(GPIO_OUT_W1TS_REG, BIT_DO_PINO);
  Serial.printf("registrador de saida: 0x%08lX\n", (unsigned long)REG_READ(GPIO_OUT_REG));
  delay(1000);
  REG_WRITE(GPIO_OUT_W1TC_REG, BIT_DO_PINO);
  Serial.printf("registrador de saida: 0x%08lX\n", (unsigned long)REG_READ(GPIO_OUT_REG));
  delay(1000);
}
