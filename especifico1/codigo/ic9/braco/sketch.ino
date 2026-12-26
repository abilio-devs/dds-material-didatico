// Um braço de dois servos, que para quando deve e só volta quando alguém manda. Complete o movimento.h.
#include "ESP32Servo.h"
#include "movimento.h"

const int PINO_BASE = 13, PINO_COTOVELO = 25;
const int PINO_REARME = 18;          // botão: LOW quando apertado
const int PINO_AREA = 27;            // presença: HIGH com alguém na área
const int PINO_EMERGENCIA = 32;      // chave fechada (LOW): tudo bem. Aberta, ou com o fio solto (HIGH): parar
const int PINO_VERDE = 19, PINO_VERMELHO = 23;
const unsigned long A_CADA = 20, CONTAR_A_CADA = 200;   // ms
const float GRAUS_POR_S = 60;

struct Pose { float base, cotovelo; };
const Pose ROTINA[] = {{30, 90}, {30, 140}, {30, 90}, {150, 90}, {150, 140}, {150, 90}};
const int POSES = 6;

Servo base, cotovelo;
Trava trava;
float grausBase = 90, grausCotovelo = 90;
int pose = 0;
bool antesParado = true, antesBotao = false;
unsigned long ultimoPasso = 0, ultimaConta = 0;

void contar(const char* evento) {
  Serial.printf("{\"evento\":\"%s\",\"motivo\":\"%s\",\"t_ms\":%lu}\n", evento, trava.motivo, millis());
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_REARME, INPUT_PULLUP);
  pinMode(PINO_EMERGENCIA, INPUT_PULLUP);
  pinMode(PINO_AREA, INPUT);
  pinMode(PINO_VERDE, OUTPUT);
  pinMode(PINO_VERMELHO, OUTPUT);
  base.attach(PINO_BASE, 500, 2400);
  cotovelo.attach(PINO_COTOVELO, 500, 2400);
  base.write(grausBase);
  cotovelo.write(grausCotovelo);
  contar("pronto");
}

void loop() {
  if (millis() - ultimoPasso < A_CADA) {
    return;
  }
  ultimoPasso += A_CADA;
  bool emergenciaOk = digitalRead(PINO_EMERGENCIA) == LOW;
  bool areaLivre = digitalRead(PINO_AREA) == LOW;

  trava.olhar(emergenciaOk, areaLivre);
  if (trava.parado && !antesParado) {
    contar("parou");
  }
  bool botao = digitalRead(PINO_REARME) == LOW;
  if (botao && !antesBotao && trava.parado) {          // vale o momento de apertar, e não ficar segurando
    contar(trava.rearmar(emergenciaOk, areaLivre) ? "rearmou" : "rearme_recusado");
  }
  antesBotao = botao;
  antesParado = trava.parado;

  if (!trava.parado) {
    float maximo = GRAUS_POR_S * A_CADA / 1000;
    grausBase = passo(grausBase, ROTINA[pose].base, maximo);
    grausCotovelo = passo(grausCotovelo, ROTINA[pose].cotovelo, maximo);
    if (grausBase == ROTINA[pose].base && grausCotovelo == ROTINA[pose].cotovelo) {
      pose = (pose + 1) % POSES;
    }
    base.write(grausBase);
    cotovelo.write(grausCotovelo);
  }
  digitalWrite(PINO_VERDE, !trava.parado);
  digitalWrite(PINO_VERMELHO, trava.parado);
  if (millis() - ultimaConta >= CONTAR_A_CADA) {
    ultimaConta = millis();
    Serial.printf("{\"base\":%.1f,\"cotovelo\":%.1f,\"parado\":%d,\"emergencia_ok\":%d,\"area_livre\":%d,\"t_ms\":%lu}\n",
                  grausBase, grausCotovelo, trava.parado, emergenciaOk, areaLivre, millis());
  }
}
