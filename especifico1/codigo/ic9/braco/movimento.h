// Complete as três funções. O sketch.ino chama todas a cada 20 ms.
#pragma once

// Um passo de "atual" na direção de "alvo", de no máximo "maximo" graus, sem passar do ponto
float passo(float atual, float alvo, float maximo) {
  return alvo;
}

struct Trava {
  bool parado = true;                // liga parado
  const char* motivo = "ligou";

  // O tempo todo: se algo não está bem, para e guarda o primeiro motivo ("emergencia" ou "area")
  void olhar(bool emergenciaOk, bool areaLivre) {
  }

  // Alguém apertou o rearme: solta só se tudo está bem. Devolve se soltou.
  bool rearmar(bool emergenciaOk, bool areaLivre) {
    parado = false;
    return true;
  }
};
