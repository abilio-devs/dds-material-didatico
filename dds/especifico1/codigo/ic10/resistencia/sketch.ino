// Confere o seu resistencia.h, sem rede e sem sensor. Pronto: só mude o resistencia.h.
#include "resistencia.h"

Fila fila;
int certos = 0, total = 0;

void caso(const char* nome, bool certo) {
  total = total + 1;
  certos = certos + certo;
  Serial.printf("%s %s\n", certo ? "certo " : "ERRADO", nome);
}

bool espera(int falhas, int sorteio, unsigned long esperado) {
  Espera e(2000, 60000);
  for (int i = 0; i < falhas; i++) {
    e.falhou(1000, sorteio);
  }
  return e.espera == esperado;
}

bool primeiraE(const char* texto) {
  Mensagem* m = fila.primeira();
  return m != nullptr && strcmp(m->texto, texto) == 0;
}

void encher(int de, int ate) {
  char texto[12];
  for (int i = de; i <= ate; i++) {
    snprintf(texto, sizeof(texto), "%d", i);
    fila.guardar("t", texto);
  }
}

void setup() {
  Serial.begin(115200);
  caso("a primeira espera e a base", espera(1, 100, 2000));
  caso("a terceira e quatro vezes maior", espera(3, 100, 8000));
  caso("nunca passa do maximo", espera(40, 100, 60000));
  caso("o sorteio 0 da a metade", espera(3, 0, 4000));
  Espera e(2000, 60000);
  e.falhou(4294967000UL, 100);
  caso("espera tambem na volta do millis", !e.pode(500) && e.pode(1800));
  e.falhou(0, 100);
  e.deuCerto();
  e.falhou(0, 100);
  caso("depois de dar certo, recomeca da base", e.espera == 2000);

  caso("vazia nao tem primeira", fila.primeira() == nullptr);
  encher(1, 3);
  caso("a primeira que entrou e a primeira", primeiraE("1"));
  caso("olhar nao tira", primeiraE("1") && fila.quantas == 3);
  fila.tirar();
  caso("tirar passa para a segunda", primeiraE("2"));
  encher(4, 64);
  caso("cheia, perde as mais velhas e conta", primeiraE("5") && fila.quantas == LUGARES && fila.perdidas == 3);
  int tiradas = 0;
  while (fila.primeira() != nullptr && tiradas < 100) {
    fila.tirar();
    tiradas = tiradas + 1;
  }
  fila.tirar();
  caso("esvazia, e tirar da vazia nao estraga", tiradas == LUGARES && fila.quantas == 0);

  Parado p(3);
  caso("tres iguais seguidas: parado", !p.olhar(25) && !p.olhar(25) && p.olhar(25));
  caso("uma diferente recomeca", !p.olhar(25.1) && !p.olhar(25.1));
  Serial.printf("%d de %d certos\n", certos, total);
}

void loop() {
}
